#!/usr/bin/env python3
"""Metadata and sampled-change QA. Not a substitute for viewing a render."""
import argparse, json, subprocess, sys
from fractions import Fraction
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('file',type=Path)
p.add_argument('--duration',type=float,required=True)
p.add_argument('--width',type=int,default=1080)
p.add_argument('--height',type=int,default=1920)
p.add_argument('--fps',type=float,default=30)
p.add_argument('--silent',action='store_true')
a=p.parse_args()
def run(cmd):
 return subprocess.run(cmd,check=True,capture_output=True).stdout
try:
 j=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(a.file)]))
 video=next(s for s in j['streams'] if s['codec_type']=='video')
 dur=float(j['format']['duration'])
 fps=float(Fraction(video['avg_frame_rate']))
 audio=sum(s['codec_type']=='audio' for s in j['streams'])
 errs=[]
 if (video['width'],video['height'])!=(a.width,a.height): errs.append('unexpected size')
 if abs(fps-a.fps)>.05: errs.append('unexpected FPS')
 if abs(dur-a.duration)>.25: errs.append('unexpected duration')
 if a.silent and audio: errs.append('audio stream present')
 if video.get('codec_name')!='h264': errs.append('not H.264')
 # Sample six times per second, scaled grayscale to keep memory low.
 sample=run(['ffmpeg','-hide_banner','-loglevel','error','-i',str(a.file),'-map','0:v:0','-vf','fps=6,scale=64:112,format=gray','-f','rawvideo','-pix_fmt','gray','pipe:1'])
 size=64*112; n=len(sample)//size
 diffs=[]
 for i in range(1,n):
  prev=sample[(i-1)*size:i*size]; cur=sample[i*size:(i+1)*size]
  diffs.append(sum(abs(x-y) for x,y in zip(prev,cur))/size)
 flat=0; longest=0
 for d in diffs:
  flat=flat+1 if d<0.3 else 0; longest=max(longest,flat)
 if n<2: errs.append('insufficient decoded frames')
 if diffs and max(diffs)<0.3: errs.append('sampled frames essentially static')
 report={'file':a.file.name,'width':video['width'],'height':video['height'],'fps':fps,'duration_s':dur,'declared_frame_count':video.get('nb_frames'),'audio_streams':audio,'samples':n,'longest_near_static_seconds':round(longest/6,2),'warnings':['review near-static sections visually'] if longest>=12 else [],'errors':errs,'note':'Visual inspection still required; metrics do not prove native 3D or natural motion.'}
 print(json.dumps(report,ensure_ascii=False,indent=2))
 sys.exit(bool(errs))
except (OSError,ValueError,StopIteration,subprocess.CalledProcessError) as e:
 print(json.dumps({'errors':[str(e)]}),file=sys.stderr);sys.exit(2)
