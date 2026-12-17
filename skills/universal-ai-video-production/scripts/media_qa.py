#!/usr/bin/env python3
"""Technical media QA with explicit failure states and time-coded review candidates.

Requires FFmpeg + ffprobe. Contact sheets are samples, not a subjective visual
or listening review. Existing CLI options and output filenames are retained.
"""
from __future__ import annotations
import argparse
import csv
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
from timeline_qa import validate, read_srt, check_captions

def run(cmd):
    return subprocess.run(cmd,capture_output=True,text=True,check=False)

def parse_loudness(text):
    out={}
    patterns={
        "integrated_lufs": r"Integrated loudness:\s*I:\s*(-?(?:[0-9.]+|inf)) LUFS",
        "lra_lu": r"Loudness range:\s*LRA:\s*([0-9.]+) LU",
        "true_peak_dbfs": r"True peak:\s*Peak:\s*(-?(?:[0-9.]+|inf)) dBFS"
    }
    for k,p in patterns.items():
        m=re.findall(p,text,re.S)
        if m:
            value=float(m[-1])
            out[k]=value if math.isfinite(value) else None
    return out

def parse_candidates(log):
    # FFmpeg emits starts/ends; final open-ended intervals are explicitly marked.
    patterns={
        "black": (r"black_start:([0-9.eE+-]+)",r"black_end:([0-9.eE+-]+)"),
        "freeze": (r"freeze_start:\s*([0-9.eE+-]+)",r"freeze_end:\s*([0-9.eE+-]+)"),
        "silence": (r"silence_start:\s*([0-9.eE+-]+)",r"silence_end:\s*([0-9.eE+-]+)")
    }
    events={}
    for kind,(start,end) in patterns.items():
        spans=[]; active=None
        for line in log.splitlines():
            m=re.search(start,line)
            if m:
                if active is not None: spans.append({"start_s":active,"end_s":None})
                active=float(m.group(1))
            m=re.search(end,line)
            if m:
                if active is not None:
                    spans.append({"start_s":active,"end_s":float(m.group(1))})
                    active=None
        if active is not None: spans.append({"start_s":active,"end_s":None})
        events[kind]=spans
    return events

def number(value):
    try:
        x=float(value)
        return x if math.isfinite(x) else None
    except (TypeError,ValueError): return None

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("video",type=Path)
    p.add_argument("--out",type=Path)
    p.add_argument("--sample-fps",type=float,default=2.0)
    p.add_argument("--tile",default="4x4")
    p.add_argument("--max-samples",type=int,default=240)
    p.add_argument("--timeline",type=Path)
    p.add_argument("--srt",type=Path)
    p.add_argument("--require-audio",action="store_true")
    p.add_argument("--exact-duplicates",action="store_true",help="Optional slower decoded-pixel framehash scan")
    args=p.parse_args()
    if not 0<args.sample_fps<=30 or not 1<=args.max_samples<=3000 or not re.fullmatch(r"[1-8]x[1-8]",args.tile):
        p.error("sample-fps must be (0,30], max-samples 1–3000, tile 1x1–8x8")
    if not args.video.is_file(): p.error("Video does not exist")
    if not all(shutil.which(x) for x in ("ffmpeg","ffprobe")): p.error("FFmpeg and ffprobe required")
    video=args.video.resolve()
    out=(args.out or video.parent/(video.stem+"_qa")).resolve()
    out.mkdir(parents=True,exist_ok=True)
    # Existing review folders may contain stale sheets from a different export.
    # Refuse reuse rather than silently removing a user's QA files.
    if any((out/n).exists() for n in ("media-qa.json","ffprobe.json","contact-index.csv","decode.log","contact-sheets.log","boundary-index.csv","boundary-sheets.log")) or any(out.glob("contact-*.jpg")) or any(out.glob("boundary-*.jpg")):
        p.error("Choose a new empty output directory for QA")
    q=run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(video)])
    if q.returncode: p.exit(1, q.stderr or "ffprobe failed")
    meta=json.loads(q.stdout)
    (out/"ffprobe.json").write_text(json.dumps(meta,indent=2),encoding="utf-8")
    v=next((s for s in meta.get("streams",[]) if s.get("codec_type")=="video"),None)
    a=next((s for s in meta.get("streams",[]) if s.get("codec_type")=="audio"),None)
    if not v: p.exit(1,"No video stream")
    errors=[]; warnings=[]; checks={}
    dur=number(meta.get("format",{}).get("duration"))
    vdur=number(v.get("duration")); adur=number(a.get("duration")) if a else None
    if args.require_audio and not a: errors.append("Required audio stream is missing")
    fps=None
    try: fps=float(Fraction(v["avg_frame_rate"]))
    except (ValueError,KeyError,ZeroDivisionError): pass
    if fps and fps>0 and vdur is not None and adur is not None:
        gap=abs(vdur-adur)
        checks["stream_duration_delta_ms"]=round(gap*1000,3)
        if gap>max(1/fps,0.05): warnings.append(f"Audio/video stream duration delta {gap*1000:.1f} ms; inspect end and sync")
    # One strict decode pass; no OpenCV dependency. Full-frame filters produce
    # review candidates. FFmpeg progress supplies count of decoded output frames.
    cmd=["ffmpeg","-hide_banner","-nostdin","-nostats","-progress","pipe:1","-xerror",
         "-filter_threads","1","-i",str(video),"-map","0:v:0","-vf","blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-50dB:d=1"]
    if a: cmd += ["-map","0:a:0","-af","silencedetect=noise=-45dB:d=0.35,ebur128=peak=true"]
    else: cmd += ["-an"]
    cmd+=["-fps_mode","passthrough","-f","null","-"]
    decode=run(cmd)
    (out/"decode.log").write_text(decode.stderr,encoding="utf-8")
    counts=re.findall(r"^frame=\s*(\d+)",decode.stdout,re.M)
    decoded=int(counts[-1]) if counts else None
    checks["decode"]={"status":"pass" if decode.returncode==0 and decoded else "failed",
                      "frames":decoded,"exit_code":decode.returncode}
    if checks["decode"]["status"]!="pass": errors.append("Full decode scan failed or did not report frames")
    checks["detectors"]={"status":"measured" if decode.returncode==0 else "failed",
                         "candidates":parse_candidates(decode.stderr) if decode.returncode==0 else None}
    cand=checks["detectors"]["candidates"]
    checks["black_frame_log_has_detections"]=bool(cand["black"]) if cand else None
    checks["freeze_candidates_log_has_detections"]=bool(cand["freeze"]) if cand else None
    checks["silence_log_has_detections"]=bool(cand["silence"]) if cand and a else None
    loud=parse_loudness(decode.stderr) if a and decode.returncode==0 else {}
    checks["audio_loudness"]=loud
    checks["audio_measurement"]={"status":"skipped_no_audio" if not a else "measured" if set(loud)=={"integrated_lufs","lra_lu","true_peak_dbfs"} else "failed_or_incomplete"}
    if a and checks["audio_measurement"]["status"]!="measured":
        warnings.append("Audio measurement incomplete")
    if loud.get("true_peak_dbfs") is not None and loud["true_peak_dbfs"]>0:
        warnings.append("True peak exceeds 0 dBTP; inspect clipping and revise mix")
    if cand:
        for kind,spans in cand.items():
            if spans: warnings.append(f"{kind}: {len(spans)} review candidate interval(s)")
    timeline=None
    if args.timeline:
        try:
            timeline=json.loads(args.timeline.read_text(encoding="utf-8"))
            cues=read_srt(args.srt) if args.srt else None
            tr=validate(timeline,cues); checks["timeline"]=tr
            errors.extend(tr["errors"]); warnings.extend(tr["warnings"])
            if (v.get("width"),v.get("height"))!=(timeline.get("width"),timeline.get("height")):
                errors.append("Rendered dimensions differ from timeline")
            if decoded is not None and decoded!=timeline.get("duration_frames"):
                errors.append("Decoded frame count differs from timeline")
            if fps is None or abs(fps-float(Fraction(str(timeline["fps"]))))>0.001:
                errors.append("Rendered frame rate differs from timeline")
        except (OSError,ValueError,KeyError,TypeError,ZeroDivisionError) as e:
            errors.append(f"Timeline/SRT validation failed: {e}")
    elif args.srt:
        try:
            tr=check_captions(read_srt(args.srt),dur*1000 if dur is not None else None)
            checks["captions"]=tr; errors.extend(tr["errors"]); warnings.extend(tr["warnings"])
        except (OSError,ValueError,IndexError) as e: errors.append(f"SRT validation failed: {e}")
    # Timestamped samples from original decoded frames; select avoids falsely
    # implying resampled/fps-generated timestamps are original frame times.
    step=max(1/args.sample_fps,(dur or 0)/args.max_samples)
    cols,rows=map(int,args.tile.split("x"))
    def sheets(name, select):
        log=run(["ffmpeg","-hide_banner","-nostdin","-y","-filter_threads","1","-i",str(video),"-an",
                 "-vf",f"select='{select}',scale=270:-2,showinfo,tile={args.tile}",
                 "-fps_mode","vfr","-q:v","3",str(out/f"{name}-%03d.jpg")])
        (out/f"{'contact' if name=='contact' else 'boundary'}-sheets.log").write_text(log.stderr,encoding="utf-8")
        ts=[float(x) for x in re.findall(r"pts_time:([0-9.eE+-]+)",log.stderr)]
        filenames=sorted(out.glob(f"{name}-*.jpg"))
        with (out/f"{name}-index.csv").open("w",encoding="utf-8",newline="") as f:
            wr=csv.writer(f); wr.writerow(["sheet","tile_1_based","source_pts_seconds"])
            for i,t in enumerate(ts):
                wr.writerow([f"{name}-{i//(cols*rows)+1:03d}.jpg",i%(cols*rows)+1,t])
        return {"status":"pass" if log.returncode==0 and filenames and ts else "failed","samples":len(ts),"sheets":len(filenames)}
    contact=sheets("contact",f"isnan(prev_selected_t)+gte(t-prev_selected_t,{step:.9f})")
    checks["contact_sheets"]=contact
    if contact["status"]!="pass": errors.append("Contact sheets failed")
    # Include first/last and planned cut-adjacent frames, when a valid
    # frame-based map exists and was verified against decode count.
    if timeline and isinstance(timeline,dict) and decoded and all(isinstance(s,dict) and isinstance(s.get("start_frame"),int) for s in timeline.get("scenes",[])) and decoded==timeline.get("duration_frames"):
        indices={0,decoded-1}
        for scene in timeline["scenes"]:
            cut=scene["start_frame"]
            indices.update(n for n in (cut-1,cut,cut+1) if 0<=n<decoded)
        if len(indices)>1000:
            warnings.append("Too many boundary frames for one pass; review in smaller chunks")
        else:
            checks["boundary_sheets"]=sheets("boundary","+".join(f"eq(n,{n})" for n in sorted(indices)))
            if checks["boundary_sheets"]["status"]!="pass": errors.append("Boundary sheets failed")
    checks["contact_sheet_sample_fps"]=1/step
    checks["contact_sheet_grid"]=args.tile
    checks["exact_adjacent_duplicates"]={"status":"not_requested"}
    if args.exact_duplicates:
        hashes=run(["ffmpeg","-hide_banner","-loglevel","error","-xerror","-i",str(video),
                    "-map","0:v:0","-an","-fps_mode","passthrough",
                    "-c:v","rawvideo","-pix_fmt","rgb24","-threads","1","-f","framehash","-hash","sha256","-"])
        (out/"framehash.log").write_text(hashes.stderr,encoding="utf-8")
        rows_hash=[line.split(",") for line in hashes.stdout.splitlines() if line and not line.startswith("#")]
        rows_hash=[r for r in rows_hash if len(r)>=6]
        duplicates=[i for i in range(1,len(rows_hash)) if rows_hash[i][-1].strip()==rows_hash[i-1][-1].strip()]
        if hashes.returncode or not rows_hash or (decoded is not None and len(rows_hash)!=decoded):
            checks["exact_adjacent_duplicates"]={"status":"failed","frames_hashed":len(rows_hash)}
            warnings.append("Optional exact-frame hash scan failed or incomplete")
        else:
            checks["exact_adjacent_duplicates"]={"status":"measured","frames_hashed":len(rows_hash),
                                                  "count":len(duplicates),"first_100_frame_indices":duplicates[:100]}
            if duplicates: warnings.append(f"Exact duplicate adjacent frames: {len(duplicates)} candidate(s)")
    checks["opencv_scan"]="not required; FFmpeg used for decode and optional exact frame hashing"
    report={"video":str(video),"metadata":meta,"checks":checks,"errors":errors,"warnings":warnings,
            "status":"DRAFT_BLOCKED" if errors else "TECHNICAL_REVIEW_REQUIRED" if warnings else "TECHNICAL_PASS",
            "limitations":["Technical pass is not a subjective visual or listening approval.",
                           "Freeze, black and silence candidates require contextual review.",
                           "Duration and timestamps do not prove word-level or lip sync.",
                           "Contact sheets are selected source frames, not every frame visually inspected."]}
    (out/"media-qa.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    lines=[f"# Media QA — {video.name}","",f"Status: {report['status']}","",f"Full decode frames: {decoded}","",
           "## Errors",*(f"- {x}" for x in errors),"","## Warnings",*(f"- {x}" for x in warnings),"",
           "## Checks",*(f"- **{k}:** {json.dumps(val,ensure_ascii=False)}" for k,val in checks.items()),"",
           "## Limitations",*(f"- {x}" for x in report["limitations"])]
    (out/"media-qa.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"{report['status']}: {out / 'media-qa.md'}")
    raise SystemExit(bool(errors))

if __name__=="__main__": main()
