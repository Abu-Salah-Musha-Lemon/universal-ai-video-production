#!/usr/bin/env python3
"""Local fallback renderer: cut-based image/video assembly with original narration.

No generative-video capability, native character animation, captions burning,
or complex transitions. Precompose text/graphics with a shaping-capable renderer.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
from timeline_qa import validate

def run(command):
    p=subprocess.run(command,capture_output=True,text=True)
    if p.returncode:
        raise ValueError(f"{command[0]} failed ({p.returncode}): {p.stderr[-3500:]}")
    return p.stdout

def probe(path):
    return json.loads(run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)]))

def duration(meta,kind):
    for s in meta.get("streams",[]):
        if s.get("codec_type")==kind:
            d=s.get("duration") or meta.get("format",{}).get("duration")
            try:
                d=float(d)
                if math.isfinite(d) and d>0: return d
            except (ValueError,TypeError): pass
    raise ValueError(f"No measurable {kind} duration")

def asset_path(base,value):
    p=(base/Path(value)).resolve()
    # This portable renderer accepts local files only. Copy requested media into
    # the project directory first; do not allow URLs or traversal outside it.
    if not p.is_relative_to(base) or not p.is_file():
        raise ValueError(f"Asset must be an existing file inside the project directory: {value}")
    return p

def render(timeline_path,out):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise ValueError("FFmpeg and ffprobe required")
    timeline_path=timeline_path.resolve()
    base=timeline_path.parent
    tl=json.loads(timeline_path.read_text(encoding="utf-8"))
    report=validate(tl)
    if report["errors"]:
        raise ValueError("Timeline validation failed: "+"; ".join(report["errors"]))
    fps=Fraction(str(tl["fps"])); rate=str(fps); frames=tl["duration_frames"]
    total=float(Fraction(frames,1)/fps); w,h=tl["width"],tl["height"]
    # Re-encoding CPU and RAM guardrail; custom renderers can support larger exports.
    if w*h>3840*2160 or fps>60:
        raise ValueError("Fallback renderer limited to 4K pixel count and 60 fps")
    out=out.resolve()
    if out.suffix.lower()!=".mp4":
        raise ValueError("Output must be an MP4")
    if out.exists():
        raise ValueError("Output exists; choose a new filename")
    scenes=tl["scenes"]
    assets=[asset_path(base,s["asset"]["path"]) for s in scenes]
    voice=tl.get("voiceover")
    audio=asset_path(base,voice["path"]) if voice else None
    if audio:
        actual=duration(probe(audio),"audio")
        if abs(actual*1000-voice["duration_ms"])>float(1000/fps)+1:
            raise ValueError("Measured narration duration disagrees with timeline; reconcile first")
        if actual>total+0.001:
            raise ValueError("Timeline would truncate narration")
        if total-actual>float(1/fps)+0.001 and not voice.get("tail_reason"):
            raise ValueError("Unexplained trailing padding")
    for s,p in zip(scenes,assets):
        if s.get("transition","cut")!="cut":
            raise ValueError("Fallback supports cuts only; use another renderer for transitions")
        if s.get("events"):
            # Events are editorial intent, not implicitly rendered effects.
            print(f"NOTICE: {s['id']} event metadata is not rendered; precompose graphics/text")
        if s["asset"]["type"]=="image" and s["motion_type"] not in {"animated_still","static_still"}:
            raise ValueError(f"{s['id']}: image cannot create native motion")
        if s["asset"]["type"]=="video":
            if s["motion_type"] in {"animated_still","static_still"}:
                raise ValueError(f"{s['id']}: inconsistent media type")
            start=s["asset"].get("source_start_ms",0)
            if not isinstance(start,(int,float)) or not math.isfinite(start) or start<0:
                raise ValueError(f"{s['id']}: invalid source_start_ms")
            length=(s["end_frame"]-s["start_frame"])/fps
            if duration(probe(p),"video") + 1e-3 < start/1000+float(length):
                raise ValueError(f"{s['id']}: clip is too short; supply additional footage")
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="video-assembly-",dir=out.parent) as temp:
        d=Path(temp)
        for i,(scene,p) in enumerate(zip(scenes,assets)):
            n=scene["end_frame"]-scene["start_frame"]
            kind=scene["asset"]["type"]
            fit=scene.get("fit","contain")
            if fit=="cover":
                vf=f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
            else:
                vf=f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black"
            vf+=",setsar=1"
            cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-filter_threads","1"]
            if kind=="image":
                cmd+=["-loop","1","-framerate",rate,"-i",str(p)]
                if scene["motion_type"]=="animated_still":
                    # Centered restrained ease-in/ease-out push; use only after
                    # checking that the full composition has room for a crop.
                    denom=max(n-1,1)
                    vf+=f",scale={2*w}:{2*h},zoompan=z='1+0.06*(1-cos(PI*on/{denom}))/2':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={w}x{h}:fps={rate}"
            else:
                cmd+=["-ss",f"{scene['asset'].get('source_start_ms',0)/1000:.6f}","-i",str(p)]
                vf+=f",fps={rate}"
            clip=d/f"clip-{i:04d}.mp4"
            cmd+=["-map","0:v:0","-an","-vf",vf+",format=yuv420p","-frames:v",str(n),
                  "-c:v","libx264","-preset","fast","-crf","18","-threads","2","-r",rate,str(clip)]
            run(cmd)
            actual=probe(clip)["streams"][0].get("nb_frames")
            if actual is None or int(actual)!=n:
                raise ValueError(f"{scene['id']}: rendered {actual} frames, expected {n}")
        sequence=d/"concat.txt"
        sequence.write_text("".join(f"file 'clip-{i:04d}.mp4'\n" for i in range(len(scenes))),encoding="utf-8")
        tmp=d/"assembled.mp4"
        cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(sequence)]
        if audio:
            cmd+=["-i",str(audio),"-map","0:v:0","-map","1:a:0","-af","apad","-c:a","aac","-b:a","192k","-ar","48000"]
        else:
            cmd+=["-map","0:v:0","-an"]
        cmd+=["-c:v","copy","-t",f"{total:.9f}","-movflags","+faststart",str(tmp)]
        run(cmd)
        meta=probe(tmp)
        stream=next(s for s in meta["streams"] if s["codec_type"]=="video")
        if int(stream.get("nb_frames",0))!=frames:
            raise ValueError(f"Final video frame count {stream.get('nb_frames')} != planned {frames}")
        if audio and not any(s["codec_type"]=="audio" for s in meta["streams"]):
            raise ValueError("Final video lost the audio stream")
        tmp.replace(out)
    print(f"Rendered {frames} frames ({total:.3f}s) to {out}. Captions/events/complex motion must be precomposed. Run final media QA and watch/listen.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("timeline",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    try: render(a.timeline,a.output)
    except (OSError,ValueError,KeyError,TypeError,StopIteration) as e: p.exit(1,f"ERROR: {e}\n")

if __name__=="__main__": main()
