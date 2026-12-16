"""Production contract and real FFmpeg synthetic smoke tests (no user media)."""
from pathlib import Path
from fractions import Fraction
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/"skills/universal-ai-video-production/scripts"
sys.path.insert(0,str(SCRIPTS))
from timeline_qa import validate,read_srt,check_captions,parse_timestamp
from media_qa import parse_candidates,parse_loudness
from render_assembly import render

def plan():
    return {
        "fps":30,"width":320,"height":240,"duration_frames":120,
        "timing_source":"measured_audio","voiceover":{"path":"tone.wav","duration_ms":4000},
        "scenes":[
            {"id":"first","start_frame":0,"end_frame":60,"visual_intent":"Establish",
             "motion_type":"animated_still","fit":"contain","asset":{"type":"image","path":"card.ppm"}},
            {"id":"second","start_frame":60,"end_frame":120,"visual_intent":"Action",
             "motion_type":"native_video","fit":"contain","asset":{"type":"video","path":"clip.mp4","source_start_ms":0}}
        ]
    }

class TimelineTests(unittest.TestCase):
    def test_valid_plan_and_motion_coverage(self):
        r=validate(plan()); self.assertFalse(r["errors"])
        self.assertEqual(r["still_fraction"],0.5); self.assertFalse(r["timing_verified"])

    def test_rational_fps(self):
        t=plan(); t["fps"]="30000/1001"; t["voiceover"]["duration_ms"]=4004
        self.assertFalse(validate(t)["errors"])

    def test_gap_and_overlap(self):
        for bad in (59,61):
            t=plan(); t["scenes"][1]["start_frame"]=bad
            self.assertTrue(validate(t)["errors"])

    def test_narration_truncation_and_unexplained_tail(self):
        for ms in (4100,3700):
            t=plan(); t["voiceover"]["duration_ms"]=ms
            self.assertTrue(validate(t)["errors"])
        t["voiceover"]["tail_reason"]="intentional closing hold"
        self.assertFalse(validate(t)["errors"])

    def test_native_motion_mislabel(self):
        t=plan(); t["scenes"][0]["motion_type"]="native_video"
        self.assertTrue(validate(t)["errors"])

    def test_motion_graphic_requires_precomposed_video(self):
        t=plan(); t["scenes"][0]["motion_type"]="motion_graphic"
        self.assertTrue(validate(t)["errors"])

    def test_native_motion_requested_still_warning(self):
        t=plan(); t["requires_native_motion"]=True
        self.assertTrue(any("Native motion requested" in w for w in validate(t)["warnings"]))

    def test_out_of_scene_event(self):
        t=plan(); t["scenes"][0]["events"]=[{"at_frame":60,"label":"reveal"}]
        self.assertTrue(validate(t)["errors"])

    def test_event_anchor_and_estimate_warning(self):
        t=plan(); t["scenes"][0]["events"]=[{"at_frame":30,"label":"reveal","anchor_ms":50,"anchor_source":"estimated"}]
        r=validate(t)
        self.assertFalse(r["errors"]); self.assertEqual(len(r["warnings"]),2)

    def test_measured_event_requires_anchor(self):
        t=plan(); t["scenes"][0]["events"]=[{"at_frame":30,"label":"reveal","anchor_source":"measured_word"}]
        self.assertTrue(validate(t)["errors"])

    def test_measured_nonverbal_event(self):
        t=plan(); t["scenes"][0]["events"]=[{"at_frame":30,"label":"Measured impact cue","anchor_ms":1000,"anchor_source":"measured_event"}]
        r=validate(t); self.assertFalse(r["errors"]); self.assertFalse(r["warnings"])

    def test_invalid_fps_or_canvas(self):
        t=plan(); t["fps"]="0/0"; self.assertTrue(validate(t)["errors"])
        t=plan(); t["width"]=319; self.assertTrue(validate(t)["errors"])

    def test_srt_overlap_and_past_end(self):
        cues=[{"id":1,"start_ms":0,"end_ms":1500,"text":"স্বাগতম"},
              {"id":2,"start_ms":1400,"end_ms":4100,"text":"শেষ"}]
        r=check_captions(cues,4000)
        self.assertEqual(len(r["errors"]),2)

    def test_srt_parse_utf8_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"captions.srt"
            p.write_text("1\n00:00:00,000 --> 00:00:02,000\nবাংলা পরীক্ষণ\n",encoding="utf-8-sig")
            cues=read_srt(p); self.assertEqual(cues[0]["end_ms"],2000)
            self.assertFalse(check_captions(cues)["errors"])
            with self.assertRaises(ValueError): parse_timestamp("00:00:99,000")

    def test_candidate_and_loudness_parsing(self):
        text="black_start:0 black_end:0.4 black_duration:0.4\nfreeze_start: 1.2\nsilence_start: 2.1\nsilence_end: 3.2\n"
        r=parse_candidates(text)
        self.assertEqual(r["black"][0],{"start_s":0.0,"end_s":0.4})
        self.assertIsNone(r["freeze"][0]["end_s"])
        self.assertEqual(r["silence"][0]["end_s"],3.2)
        self.assertEqual(parse_loudness("Integrated loudness:\n I: -14.3 LUFS\n Loudness range:\n LRA: 5.3 LU\n True peak:\n Peak: -1.3 dBFS")["integrated_lufs"],-14.3)

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe not installed")
class RenderSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        enc=subprocess.run(["ffmpeg","-hide_banner","-encoders"],capture_output=True,text=True)
        if "libx264" not in enc.stdout: raise unittest.SkipTest("FFmpeg build does not have libx264")
        cls.temp=tempfile.TemporaryDirectory(); cls.d=Path(cls.temp.name)
        # Original test card and synthetic motion/tone: no licensed assets or user data.
        w,h=320,240
        raster=bytes(c for y in range(h) for x in range(w) for c in ((36,114,190) if x<160 else (245,175,65)))
        (cls.d/"card.ppm").write_bytes(f"P6\n{w} {h}\n255\n".encode()+raster)
        def ff(*args):
            subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y",*args],check=True,capture_output=True)
        ff("-f","lavfi","-i","testsrc2=size=320x240:rate=30","-t","2","-c:v","libx264","-threads","2","-pix_fmt","yuv420p",str(cls.d/"clip.mp4"))
        ff("-f","lavfi","-i","sine=frequency=440:sample_rate=48000","-t","4","-c:a","pcm_s16le",str(cls.d/"tone.wav"))
        cls.timeline=cls.d/"timeline.json"; cls.timeline.write_text(json.dumps(plan()),encoding="utf-8")
        cls.srt=cls.d/"captions.srt"; cls.srt.write_text("1\n00:00:00,000 --> 00:00:02,000\nAn original test\n\n2\n00:00:02,000 --> 00:00:04,000\nSynthetic motion\n",encoding="utf-8")
        cls.final=cls.d/"render.mp4"
        render(cls.timeline,cls.final)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls,"temp"): cls.temp.cleanup()

    def test_render_and_decode_exact_frames(self):
        out=self.d/"qa"
        res=subprocess.run([sys.executable,str(SCRIPTS/"media_qa.py"),str(self.final),"--timeline",str(self.timeline),"--srt",str(self.srt),"--out",str(out),"--require-audio","--sample-fps","2","--exact-duplicates"],capture_output=True,text=True)
        self.assertEqual(res.returncode,0,res.stdout+res.stderr)
        r=json.loads((out/"media-qa.json").read_text())
        self.assertEqual(r["checks"]["decode"]["frames"],120)
        self.assertEqual(r["checks"]["exact_adjacent_duplicates"]["status"],"measured")
        self.assertEqual(r["checks"]["exact_adjacent_duplicates"]["frames_hashed"],120)
        self.assertEqual(r["checks"]["audio_measurement"]["status"],"measured")
        self.assertEqual(r["checks"]["boundary_sheets"]["status"],"pass")
        self.assertTrue((out/"boundary-index.csv").exists())
        self.assertTrue(r["checks"]["contact_sheets"]["samples"]>0)

    def test_refuses_existing_output(self):
        with self.assertRaisesRegex(ValueError,"Output exists"): render(self.timeline,self.final)

    def test_refuses_too_short_source_clip(self):
        t=plan(); t["scenes"][1]["asset"]["source_start_ms"]=500
        p=self.d/"short.json"; p.write_text(json.dumps(t))
        with self.assertRaisesRegex(ValueError,"clip is too short"): render(p,self.d/"short.mp4")

    def test_requires_real_audio_if_requested(self):
        out=self.d/"silent-qa"
        res=subprocess.run([sys.executable,str(SCRIPTS/"media_qa.py"),str(self.d/"clip.mp4"),"--out",str(out),"--require-audio"],capture_output=True,text=True)
        self.assertEqual(res.returncode,1,res.stdout+res.stderr)
        r=json.loads((out/"media-qa.json").read_text())
        self.assertIn("Required audio stream is missing",r["errors"])
        self.assertEqual(r["checks"]["audio_measurement"]["status"],"skipped_no_audio")

if __name__=="__main__": unittest.main()
