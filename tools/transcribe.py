#!/usr/bin/env python3
"""Transcribe lessons to Hebrew text (to be summarized later).
Setup once:  pip install faster-whisper
Run:         python3 tools/transcribe.py            (all NN.m4a in this folder)
             python3 tools/transcribe.py 20.m4a     (only some files)
Output:      transcripts/NN.txt   (upload that folder and ask Claude to write the summaries)"""
import sys,glob,os
from faster_whisper import WhisperModel
m=WhisperModel("large-v3",compute_type="int8")
os.makedirs("transcripts",exist_ok=True)
for f in (sys.argv[1:] or sorted(glob.glob("[0-9][0-9].m4a"))):
    out="transcripts/"+os.path.basename(f).split('.')[0]+".txt"
    if os.path.exists(out):continue
    segs,_=m.transcribe(f,language="he",vad_filter=True,beam_size=5)
    open(out,"w",encoding="utf-8").write("\n".join(s.text.strip() for s in segs))
    print("done",f,flush=True)
