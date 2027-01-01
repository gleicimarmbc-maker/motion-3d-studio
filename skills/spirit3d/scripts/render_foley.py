#!/usr/bin/env python3
"""Render original, synthetic, non-musical foley from timed cues. Requires NumPy and SciPy; FFmpeg is optional for voice ducking."""
import argparse
import numpy as np, scipy.signal as s, scipy.io.wavfile as wav, scipy.ndimage as ndi, pathlib, json, subprocess
SR=48000
N=0; rng=None; mix=None; cue=[]
def norm(x):return x/(np.max(np.abs(x))+1e-9)
def noise(n,lo,hi):
 return norm(s.sosfilt(s.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),rng.normal(size=n)))
def envelope(t,a,r):
 return np.minimum(1,t/max(a,1e-5))*np.minimum(1,(t[-1]-t)/max(r,1e-5))
def modal(t,fs,decays,weights):
 return sum(w*np.sin(2*np.pi*f*t+rng.uniform(0,1))*np.exp(-t/d) for f,d,w in zip(fs,decays,weights))
def sound(k,d):
 n=int(d*SR);t=np.arange(n)/SR
 if k=='wood':
  x=.62*modal(t,[125,267,503,854],[.055,.09,.04,.021],[1,.55,.26,.25]) +.8*noise(n,400,3900)*np.exp(-t/.021)
 elif k=='concrete':
  x=.72*modal(t,[57,93,171,314],[.13,.065,.033,.035],[1,.8,.5,.3])+.62*noise(n,140,2100)*np.exp(-t/.06)+.35*noise(n,1600,6200)*np.exp(-t/.019)
 elif k=='brickrise':
  mod=(.55+.45*np.sin(2*np.pi*9*t+np.linspace(0,3,n))**2)
  x=.65*noise(n,120,1200)*mod+.32*noise(n,1250,4800)*mod
  x*=envelope(t,.08,.17)
 elif k=='metal':
  x=.65*modal(t,[600,1045,1674,2571],[.075,.07,.055,.035],[1,.6,.33,.2])+.55*noise(n,1800,7200)*np.exp(-t/.014)
 elif k=='glass':
  x=.45*modal(t,[930,1720,3130,4671],[.10,.10,.073,.025],[.8,.7,.3,.2])+.45*noise(n,1700,6500)*np.exp(-t/.018)
 elif k=='soft':
  x=.65*modal(t,[73,144,260],[.038,.045,.025],[1,.7,.33])+.50*noise(n,160,1500)*np.exp(-t/.052)
 elif k=='switch':
  x=.5*noise(n,1100,6500)*np.exp(-t/.015)+.55*modal(t,[300,1200,1890],[.022,.018,.012],[1,.4,.25])
 elif k=='draw':
  x=noise(n,1700,6200)*envelope(t,.04,.08)*(.55+.45*np.sin(2*np.pi*13*t)**2)
 elif k=='swish':
  x=(.7*noise(n,300,4600)+.25*noise(n,100,650))*np.sin(np.pi*t/d)**1.6
 elif k=='wheel':
  x=(.56*noise(n,65,720)+.44*noise(n,750,2100)) * np.sin(np.pi*t/d)**.8
  x+=.12*np.sin(2*np.pi*(36*t+20*t*t))*np.sin(np.pi*t/d)**2
 elif k=='water':
  x=(.8*noise(n,700,4000)+.45*noise(n,260,900))*envelope(t,.09,.4)
  x*=.48+.52*(np.sin(2*np.pi*4.7*t)*np.sin(2*np.pi*7.2*t+1))**2
  for z in np.arange(.12,d-.08,.12):
   z+=rng.uniform(-.055,.055)
   i=int(z*SR);m=min(n-i,int(.11*SR));tt=np.arange(m)/SR
   bubble=np.sin(2*np.pi*(rng.uniform(280,650)*tt+2200*tt*tt))*np.exp(-tt/.024)*envelope(tt,.003,.01)
   x[i:i+m]+=rng.uniform(.04,.16)*bubble
 elif k=='leaf':
  x=(noise(n,700,5800)*(.3+.7*np.sin(2*np.pi*7*t)**2))*np.sin(np.pi*t/d)**.8
 else:raise ValueError(k)
 if k not in ('water','brickrise','draw','swish','wheel','leaf'):x*=envelope(t,.001,.025)
 x=norm(x);return x.astype(np.float32)
def add(t,k,d,db,pan,label):
 x=sound(k,d); amp=10**(db/20);i=int(t*SR);m=min(len(x),N-i);x=x[:m]*amp
 g=np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)],dtype=np.float32)
 mix[i:i+m]+=x[:,None]*g
 # tiny stereo room reflection, not a music effect
 for delay,gain in [(0.028,.10),(0.057,.045)]:
  j=i+int(delay*SR);q=min(m,N-j)
  if q>0:mix[j:j+q]+=x[:q,None]*g[::-1]*gain
 cue.append({'s':round(t,3),'fx':k,'detail':label,'duration':d,'peak_db':db})

def main():
 global N,rng,mix,cue
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('cue_sheet',type=pathlib.Path);p.add_argument('output',type=pathlib.Path)
 p.add_argument('--voice',type=pathlib.Path,help='Optional authorized narration, read-only; only used to attenuate FX around speech.')
 p.add_argument('--gain-db',type=float,default=0,help='Global FX gain (dB), safe range -12 to 6.')
 a=p.parse_args()
 if a.output.exists():p.error('choose a fresh output path; existing audio is never overwritten')
 try:
  spec=json.loads(a.cue_sheet.read_text(encoding='utf-8'));duration=float(spec['duration'])
  if not np.isfinite(duration) or not 0<duration<=360:raise ValueError('duration must be 0–360 seconds')
  if not -12<=a.gain_db<=6:raise ValueError('gain-db must be between -12 and 6')
  if not isinstance(spec['cues'],list) or not 1<=len(spec['cues'])<=1800:raise ValueError('1–1800 cues required')
  N=round(duration*SR);rng=np.random.default_rng(int(spec.get('seed',17)));mix=np.zeros((N,2),dtype=np.float32);cue=[]
  allowed={'wood','concrete','brickrise','metal','glass','soft','switch','draw','swish','wheel','water','leaf'}
  validated=[]
  for e in spec['cues']:
   t,k,d,db,pan=float(e['time']),e['type'],float(e['duration']),float(e['level_db']),float(e.get('pan',0))
   if k not in allowed or not all(np.isfinite(x) for x in [t,d,db,pan]):raise ValueError('invalid type or nonfinite cue')
   if not (0<=t<duration and .03<=d<=min(15,duration-t+.001) and -48<=db<=-6 and -1<=pan<=1):raise ValueError('cue falls outside supported ranges or timeline')
   validated.append((t,k,d,db,pan,str(e.get('detail',k))))
  for e in validated:add(*e)
  if a.voice:
   pcm=subprocess.check_output(['ffmpeg','-v','error','-i',str(a.voice),'-f','f32le','-ar',str(SR),'-ac','1','-'])
   v=np.frombuffer(pcm,dtype='<f4')[:N];v=np.pad(v,(0,max(0,N-len(v))))
   rms=np.sqrt(np.maximum(0,ndi.uniform_filter1d(v*v,size=int(.065*SR)))+1e-10)
   duck=ndi.uniform_filter1d(np.clip((rms-.025)/.12,0,1),size=int(.05*SR))
   mix*=10**((-3.0*duck)/20)[:,None]
  mix=np.tanh(mix*10**(a.gain_db/20)*1.15)/1.15
  a.output.parent.mkdir(parents=True,exist_ok=True);wav.write(a.output,SR,np.int16(np.clip(mix,-1,1)*32767))
  print(json.dumps({'events':len(cue),'duration_s':N/SR,'sample_rate':SR,'channels':2,'peak_dbfs':round(float(20*np.log10(max(1e-9,np.max(np.abs(mix))))),2),'output':a.output.name}))
 except (ValueError,KeyError,TypeError,OSError,subprocess.CalledProcessError) as e:p.error(str(e))
if __name__=='__main__':main()
