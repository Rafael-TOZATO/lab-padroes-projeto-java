#!/usr/bin/env python3
"""Generate lightweight animated banner and 10-second MP4 teaser."""
from __future__ import annotations
import math, os, shutil, subprocess, wave
from PIL import Image, ImageDraw, ImageFont

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ASSETS=os.path.join(ROOT,"assets")
os.makedirs(ASSETS,exist_ok=True); W,H,FPS=1200,400,12; BG=(10,14,23)
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(size,bold=False):
 p=BOLD if bold else REG
 return ImageFont.truetype(p,size) if os.path.exists(p) else ImageFont.load_default()
def make_frame(i):
 im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
 for x in range(0,W,48): d.line((x,0,x,H),fill=(15,30,47),width=1)
 for y in range(0,H,40): d.line((0,y,W,y),fill=(15,30,47),width=1)
 for k in range(24):
  x=int((k*59+i*(3+k%4))%W); y=int((k*37+i*(2+k%3))%H); r=2+k%3
  d.ellipse((x-r,y-r,x+r,y+r),fill=(0,190+(k%3)*18,245)); d.line((x-28,y,x-7,y),fill=(0,65,100),width=2)
 d.rounded_rectangle((58,128,260,268),radius=16,outline=(0,190,245),width=3,fill=(12,24,40))
 d.text((159,198),"</>",font=font(58,True),fill=(0,220,255),anchor="mm")
 d.text((310,72),"JAVA",font=font(36,True),fill=(220,240,255))
 d.text((310,124),"DESIGN PATTERN",font=font(42,True),fill=(235,244,255))
 d.text((310,178),"ARCHITECT",font=font(44,True),fill=(0,215,255))
 d.rounded_rectangle((310,244,690,290),radius=16,outline=(0,190,245),width=2)
 d.text((500,267),"DIAGNOSE  •  DESIGN  •  VALIDATE",font=font(16,True),fill=(225,245,255),anchor="mm")
 for x,label in [(330,"STRATEGY"),(460,"SINGLETON"),(600,"FACADE")]:
  d.rounded_rectangle((x,324,x+112,360),radius=10,outline=(0,170,225),width=2)
  d.text((x+56,342),label,font=font(12,True),fill=(210,240,255),anchor="mm")
 for x,y,label in [(780,220,"{ }"),(930,220,"FX"),(1080,220,"API")]:
  pulse=115+int(70*(.5+.5*math.sin(i*.35+x)))
  d.rounded_rectangle((x-48,y-34,x+48,y+34),radius=12,outline=(0,pulse,255),width=3,fill=(12,27,45))
  d.text((x,y),label,font=font(22,True),fill=(190,245,255),anchor="mm")
 d.line((780,220,1080,220),fill=(0,175,235),width=3); px=780+(i*18)%300
 d.ellipse((px-7,212,px+7,226),fill=(255,255,255),outline=(0,210,255),width=2)
 return im
def main():
 seq=[make_frame(i) for i in range(24)]; seq+=seq[-2:0:-1]
 gif=os.path.join(ASSETS,"banner-skill.gif")
 seq[0].save(gif,save_all=True,append_images=seq[1:],duration=1000//FPS,loop=0,optimize=True,disposal=2)
 wav=os.path.join(ASSETS,"teaser-audio.wav"); sr=48000; seconds=10
 with wave.open(wav,"wb") as out:
  out.setnchannels(2); out.setsampwidth(2); out.setframerate(sr); buf=bytearray()
  for n in range(sr*seconds):
   t=n/sr; v=.045*math.sin(2*math.pi*55*t)+.018*math.sin(2*math.pi*110*t)
   for start,freq in [(0.5,440),(2.2,660),(4,880),(6.1,554),(8,740),(9.2,990)]:
    dt=t-start
    if 0<=dt<.7: v+=.08*math.exp(-4*dt)*math.sin(math.pi*min(dt/.7,1))*math.sin(2*math.pi*freq*dt)
   v*=min(1,t/.35)*min(1,(seconds-t)/.5); s=int(max(-.8,min(.8,v))*32767)
   buf.extend(s.to_bytes(2,"little",signed=True)); buf.extend(int(s*.96).to_bytes(2,"little",signed=True))
  out.writeframes(buf)
 mp4=os.path.join(ASSETS,"teaser-skill.mp4")
 cmd=["ffmpeg","-y","-stream_loop","-1","-i",gif,"-i",wav,"-filter_complex","[0:v]scale=1280:426:flags=lanczos,setsar=1,split=2[v1][v2];[v2]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,gblur=sigma=28,eq=brightness=-0.25[bg];[bg][v1]overlay=0:147,format=yuv420p[v]","-map","[v]","-map","1:a","-t","10","-c:v","libx264","-preset","medium","-crf","25","-c:a","aac","-b:a","128k","-movflags","+faststart",mp4]
 if not shutil.which("ffmpeg"):
  import imageio_ffmpeg
  cmd[0]=imageio_ffmpeg.get_ffmpeg_exe()
 subprocess.run(cmd,check=True); os.remove(wav)
if __name__=="__main__": main()
