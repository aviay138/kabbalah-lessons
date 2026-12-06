#!/usr/bin/env python3
"""Normalize speech recordings to a clear, loud level (about -16 LUFS (target -17 before encoding)).
Usage: python3 tools/normalize-audio.py 34.m4a 35.m4a ...   (files are rewritten in place)
Chain: high-pass -> light denoise -> gentle compression -> two-pass loudness normalization -> AAC 56k mono."""
import json,subprocess,sys,tempfile,os,re
PRE="highpass=f=80,afftdn=nr=10:nf=-45,acompressor=threshold=-34dB:ratio=3:attack=15:release=300:makeup=4"
TARGET="I=-17:TP=-2:LRA=9"
def run(args):return subprocess.run(args,capture_output=True,text=True)
def norm(path):
    tmp=tempfile.mkdtemp();wav=os.path.join(tmp,'pre.wav');out=os.path.join(tmp,'out.m4a')
    r=run(['ffmpeg','-v','error','-y','-i',path,'-af',PRE,'-ac','1','-ar','44100',wav]);
    if r.returncode:return 'FAIL pre '+r.stderr[-200:]
    m=run(['ffmpeg','-nostats','-hide_banner','-i',wav,'-af',f'loudnorm={TARGET}:print_format=json','-f','null','-']).stderr
    j=json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}',m,re.S).group(0))
    af=(f"loudnorm={TARGET}:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
        f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.8")
    r=run(['ffmpeg','-v','error','-y','-i',wav,'-af',af,'-c:a','aac','-b:a',"56k",'-ac','1','-ar','44100','-movflags','+faststart',out])
    if r.returncode:return 'FAIL enc '+r.stderr[-200:]
    os.replace(out,path)
    return f"{os.path.basename(path)}: {float(j['input_i']):.1f} LUFS -> -17"
if __name__=='__main__':
    for p in sys.argv[1:]:print(norm(p),flush=True)
