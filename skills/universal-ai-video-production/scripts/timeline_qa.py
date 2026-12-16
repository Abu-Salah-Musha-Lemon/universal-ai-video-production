#!/usr/bin/env python3
"""Validate a frame-accurate production timeline and optional SRT captions.

Uses only Python's standard library. A pass is structural, not a visual/audio review.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import unicodedata

TIMECODE = re.compile(r"^(\d{2,}):(\d{2}):(\d{2})[,.](\d{3})$")
MOTION_TYPES = {"native_video", "generated_video", "screen_capture", "motion_graphic", "animated_still", "static_still"}
ASSET_TYPES = {"image", "video"}

def parse_timestamp(value):
    m = TIMECODE.fullmatch(value.strip())
    if not m:
        raise ValueError(f"Invalid timestamp: {value!r}")
    h, mm, s, ms = map(int, m.groups())
    if mm >= 60 or s >= 60:
        raise ValueError(f"Invalid timestamp: {value!r}")
    return ((h * 60 + mm) * 60 + s) * 1000 + ms

def read_srt(path):
    text = Path(path).read_text(encoding="utf-8-sig").strip()
    if not text:
        return []
    cues = []
    for block in re.split(r"\n\s*\n", text, flags=re.M):
        lines = block.splitlines()
        if len(lines) < 3 or not lines[0].strip().isdigit() or "-->" not in lines[1]:
            raise ValueError(f"Invalid SRT block near {lines[0] if lines else 'empty'}")
        left, right = lines[1].split("-->", 1)
        right = right.strip().split()[0]
        cues.append({"id": int(lines[0]), "start_ms": parse_timestamp(left),
                     "end_ms": parse_timestamp(right), "text": "\n".join(lines[2:]).strip()})
    return cues

def reading_units(text):
    # Approximation only: count base characters, not combining marks, controls or spaces.
    # Conjunct clusters are not fully segmented; do not claim exact Bengali grapheme rate.
    return sum(not ch.isspace() and unicodedata.category(ch)[0] not in "MC"
               for ch in re.sub(r"<[^>]+>", "", text))

def check_captions(cues, duration_ms=None, max_units_per_second=18):
    errors, warnings = [], []
    prev_end, prev_start, seen = 0, -1, set()
    for cue in cues:
        label = f"caption {cue['id']}"
        start, end = cue["start_ms"], cue["end_ms"]
        if cue["id"] in seen:
            errors.append(f"{label}: duplicate id")
        seen.add(cue["id"])
        if start < 0 or end <= start:
            errors.append(f"{label}: non-positive or negative interval")
        if start < prev_start:
            errors.append(f"{label}: out of chronological order")
        if start < prev_end:
            errors.append(f"{label}: overlaps previous caption")
        if duration_ms is not None and end > duration_ms + 1:
            errors.append(f"{label}: ends beyond video duration")
        if not cue["text"]:
            errors.append(f"{label}: empty text")
        if len(cue["text"].splitlines()) > 2:
            warnings.append(f"{label}: more than 2 lines; inspect layout")
        if end > start:
            speed = reading_units(cue["text"])*1000/(end-start)
            if speed > max_units_per_second:
                warnings.append(f"{label}: approximate reading speed {speed:.1f} units/s; inspect manually")
            if end-start < 700:
                warnings.append(f"{label}: very short hold ({end-start} ms)")
        prev_end = max(prev_end, end)
        prev_start = start
    return {"errors": errors, "warnings": warnings, "cues": len(cues),
            "last_end_ms": max((x["end_ms"] for x in cues), default=0)}

def exact_int(v):
    return isinstance(v, int) and not isinstance(v, bool)

def validate(timeline, captions=None):
    errors, warnings = [], []
    report = {"errors": errors, "warnings": warnings, "scene_count": 0,
              "motion_counts": {}, "motion_frames": {}, "timing_verified": False}
    if not isinstance(timeline, dict):
        errors.append("Timeline must be a JSON object")
        return report
    try:
        fps = Fraction(str(timeline["fps"]))
        if not 1 <= fps <= 120:
            raise ValueError()
    except (KeyError, ValueError, ZeroDivisionError):
        errors.append("fps must be a valid frame rate between 1 and 120")
        return report
    duration = timeline.get("duration_frames")
    if not exact_int(duration) or duration <= 0:
        errors.append("duration_frames must be a positive integer")
        return report
    duration_ms = float(Fraction(duration*1000,1)/fps)
    report.update({"fps": str(fps), "duration_frames": duration, "duration_ms": round(duration_ms,3)})
    for key in ("width", "height"):
        v = timeline.get(key)
        if not exact_int(v) or v < 2 or v % 2:
            errors.append(f"{key} must be a positive even pixel dimension")
    timing = timeline.get("timing_source")
    if timing not in {"measured_audio", "measured_source", "estimated"}:
        errors.append("timing_source must be measured_audio, measured_source, or estimated")
    if timing == "estimated":
        warnings.append("Timing is provisional; no actual audio alignment is proven")
    voice = timeline.get("voiceover")
    if voice is not None:
        if not isinstance(voice, dict) or not isinstance(voice.get("path"),str) or not voice["path"].strip():
            errors.append("voiceover must have a nonempty local path")
        else:
            ms = voice.get("duration_ms")
            if not isinstance(ms,(int,float)) or isinstance(ms,bool) or not math.isfinite(ms) or ms<=0:
                errors.append("voiceover.duration_ms must be a finite positive number")
            else:
                gap = duration_ms - ms
                report["declared_voiceover_tail_ms"] = round(gap, 3)
                if gap < -1:
                    errors.append("Timeline ends before declared voiceover")
                if gap > float(1000/fps)+1 and not str(voice.get("tail_reason","")).strip():
                    errors.append("Unexplained end padding beyond one frame; add tail_reason or shorten timeline")
    elif timing == "measured_audio":
        errors.append("measured_audio requires a voiceover object")
    scenes = timeline.get("scenes")
    if not isinstance(scenes,list) or not scenes:
        errors.append("scenes must be a nonempty list")
        return report
    report["scene_count"] = len(scenes)
    seen, previous = set(), 0
    for i, scene in enumerate(scenes):
        if not isinstance(scene,dict):
            errors.append(f"scene {i+1}: must be an object")
            continue
        sid = scene.get("id")
        label = f"scene {sid or i+1}"
        if not isinstance(sid,str) or not sid.strip() or sid in seen:
            errors.append(f"{label}: missing or duplicate id")
        else:
            seen.add(sid)
        start,end = scene.get("start_frame"),scene.get("end_frame")
        if not exact_int(start) or not exact_int(end) or start < 0 or end <= start or end>duration:
            errors.append(f"{label}: invalid half-open frame interval")
            continue
        if start != previous:
            errors.append(f"{label}: {'overlap' if start < previous else 'gap'} at frame {previous}")
        previous=end
        if not isinstance(scene.get("visual_intent"),str) or not scene["visual_intent"].strip():
            errors.append(f"{label}: missing visual_intent")
        motion = scene.get("motion_type")
        if motion not in MOTION_TYPES:
            errors.append(f"{label}: invalid motion_type")
        else:
            report["motion_counts"][motion] = report["motion_counts"].get(motion,0)+1
            report["motion_frames"][motion] = report["motion_frames"].get(motion,0)+end-start
        asset = scene.get("asset")
        if not isinstance(asset,dict) or asset.get("type") not in ASSET_TYPES or not isinstance(asset.get("path"),str) or not asset["path"].strip():
            errors.append(f"{label}: invalid asset path/type")
        elif (motion in {"native_video","generated_video","screen_capture","motion_graphic"} and asset["type"]!="video") or (motion in {"animated_still","static_still"} and asset["type"]!="image"):
            errors.append(f"{label}: motion_type conflicts with asset type")
        if scene.get("fit","contain") not in {"contain","cover"}:
            errors.append(f"{label}: invalid fit")
        if scene.get("transition","cut") != "cut":
            warnings.append(f"{label}: non-cut transition requires a renderer that supports it")
        events = scene.get("events",[])
        if not isinstance(events,list):
            errors.append(f"{label}: events must be a list")
            continue
        for event in events:
            if not isinstance(event,dict) or not exact_int(event.get("at_frame")) or not start<=event["at_frame"]<end:
                errors.append(f"{label}: event outside scene")
                continue
            if not isinstance(event.get("label"),str) or not event["label"].strip():
                errors.append(f"{label}: event missing label")
            anchor = event.get("anchor_ms")
            confidence = event.get("anchor_source")
            if confidence not in {None,"measured_phrase","measured_word","measured_event","estimated","not_applicable"}:
                errors.append(f"{label}: invalid anchor_source")
            if anchor is not None:
                if not isinstance(anchor,(int,float)) or isinstance(anchor,bool) or not math.isfinite(anchor) or not 0<=anchor<=duration_ms:
                    errors.append(f"{label}: invalid anchor_ms")
                else:
                    diff=abs(float(Fraction(event["at_frame"]*1000,1)/fps)-anchor)
                    if diff>250:
                        warnings.append(f"{label}: {event.get('label','event')} deviates {diff:.0f} ms from declared anchor; review intent")
                    if confidence not in {"measured_phrase","measured_word","measured_event"}:
                        warnings.append(f"{label}: declared anchor is not measured")
            elif confidence in {"measured_phrase","measured_word","measured_event"}:
                errors.append(f"{label}: measured event lacks anchor_ms")
    if previous != duration:
        errors.append(f"Scenes end at {previous}, expected {duration}")
    still_frames = sum(report["motion_frames"].get(k,0) for k in ("animated_still","static_still"))
    report["still_fraction"] = round(still_frames/duration,4)
    if timeline.get("requires_native_motion") is True and still_frames:
        warnings.append("Native motion requested but timeline contains stills; review whether each use is intentional")
    if captions is not None:
        cap = check_captions(captions,duration_ms)
        report["captions"]=cap
        errors.extend(cap["errors"])
        warnings.extend(cap["warnings"])
    return report

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("timeline",type=Path,nargs="?")
    ap.add_argument("--srt",type=Path)
    ap.add_argument("--duration-ms",type=float,help="Video duration for standalone SRT validation")
    ap.add_argument("--out",type=Path)
    a=ap.parse_args()
    try:
        cues=read_srt(a.srt) if a.srt else None
        if a.timeline:
            report=validate(json.loads(a.timeline.read_text(encoding="utf-8")),cues)
        elif cues is not None:
            report=check_captions(cues,a.duration_ms)
        else:
            ap.error("Supply a timeline or --srt")
    except (OSError,ValueError,TypeError,IndexError,KeyError) as e:
        report={"errors":[str(e)],"warnings":[]}
    report["status"]="FAIL" if report["errors"] else "PASS_WITH_WARNINGS" if report["warnings"] else "PASS"
    report["scope"]="Structural timing checks only; not spoken-word alignment, visual inspection, or playback."
    data=json.dumps(report,ensure_ascii=False,indent=2)+"\n"
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(data,encoding="utf-8")
    print(data,end="")
    raise SystemExit(bool(report["errors"]))

if __name__=="__main__":
    main()
