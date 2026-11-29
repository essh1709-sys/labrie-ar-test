#!/usr/bin/env python3
"""Warm Christmas border for LABRIE's existing vertical 9:16 AR movie.
Keeps the entire original story band y=274..693 untouched."""
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
import math,random,sys
OUT=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/festive-frames')
OUT.mkdir(parents=True,exist_ok=True)
W,H,S=540,960,2
r=random.Random(137)
def xy(x,y):return round(x*S),round(y*S)
def line(d,pts,fill,width=1):d.line([xy(x,y) for x,y in pts],fill=fill,width=max(1,int(width*S)),joint='curve')
def ellipse(d,rect,fill,outline=None,width=1):d.ellipse(tuple(int(c*S) for c in rect),fill=fill,outline=outline,width=max(1,int(width*S)))
def bezier(a,b,c,steps=32):
 return [((1-t)**2*a[0]+2*(1-t)*t*b[0]+t*t*c[0],(1-t)**2*a[1]+2*(1-t)*t*b[1]+t*t*c[1]) for t in (i/steps for i in range(steps+1))]
needles=['#183523','#20432c','#285239','#315740','#3d5d42','#566c46','#647652','#173526']
def sprig(d,x1,y1,x2,y2,spread=18,needle_count=24):
 dx=x2-x1;dy=y2-y1;length=math.hypot(dx,dy)
 if length<1:return
 nx,ny=-dy/length,dx/length
 line(d,[(x1,y1),(x2,y2)],r.choice(['#485a34','#55512f','#2b4332']),1.7)
 for i in range(1,needle_count):
  t=i/needle_count;x=x1+dx*t;y=y1+dy*t
  reach=spread*(math.sin(math.pi*t)**.65)*(.65+r.random()*.50)
  for side in (-1,1):
   off=.11+.12*r.random()
   x2n=x+dx/length*reach*off+nx*side*reach
   y2n=y+dy/length*reach*off+ny*side*reach
   line(d,[(x,y),(x2n,y2n)],r.choice(needles),r.choice([.6,.8,1.05,1.25]))
 for k in range(3):
  t=.18+k*.27;x=x1+dx*t;y=y1+dy*t
  line(d,[(x,y),(x+nx*5,y+ny*5)],'#768052',.75)
static=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(static)
for top in True,False:
 for i in range(95):
  y=i if top else H-i-1;a=round(34*(1-i/95)**1.8)
  line(d,[(0,y),(W,y)],(35,21,17,a),1)
for j in range(98):
 x=j*6.6-38+r.uniform(-4,4);y=4+14*math.sin((x+44)/W*math.pi)+r.uniform(-14,12)
 sprig(d,x,y,x+r.uniform(-39,39),y+r.uniform(24,62),r.uniform(11,25),r.randrange(15,27))
for side in ('left','right'):
 for j in range(42):
  x=(-15 if side=='left' else W+15)+r.uniform(-14,22)*(-1 if side=='right' else 1)
  y=5+j*4.8+r.uniform(-10,6)
  xend=(35+r.uniform(-8,72)) if side=='left' else (W-35-r.uniform(-8,72))
  sprig(d,x,y,xend,y+r.uniform(6,42),r.uniform(9,18),r.randrange(13,23))
wire=bezier((20,81),(275,153),(522,81),steps=90)
line(d,wire,(132,96,55,180),1.2)
light_positions=[]
for j in range(18):
 ix=round(j*89/17);x,y=wire[ix]
 ellipse(d,(x-1.6,y-1.8,x+1.6,y+1.5),fill='#91744f')
 light_positions.append((x,y+3,r.uniform(0,6.28),r.choice(['gold','cream'])))
def bauble(cx,cy,rad,base,shade):
 line(d,[(cx,73),(cx,cy-rad-4)],(193,153,95,205),1)
 ellipse(d,(cx-4,cy-rad-8,cx+4,cy-rad-1),fill='#a27b4f')
 ellipse(d,(cx-rad,cy-rad,cx+rad,cy+rad),fill=shade)
 for k in range(9,0,-1):
  rr=rad*(k/11)
  ellipse(d,(cx-rr-3,cy-rr-1,cx+rr-3,cy+rr-1),fill=base if k>5 else shade)
 ellipse(d,(cx-rad*.56,cy-rad*.60,cx-rad*.29,cy-rad*.23),fill=(255,238,200,170))
 ellipse(d,(cx+rad*.18,cy+rad*.25,cx+rad*.37,cy+rad*.43),fill=(255,224,172,80))
bauble(86,168,18,(115,23,29,245),(152,44,48,245))
bauble(455,165,14,(188,133,67,255),(152,104,51,255))
line(d,[(486,196),(486,202)],(166,124,75,210),1)
ellipse(d,(481.5,201,490.5,212.5),fill='#c39a5a')
ellipse(d,(480,209,492,211),fill='#e8ca85')
ellipse(d,(484,212,488,215),fill='#d5a55f')
for side in ('left','right'):
 for j in range(98):
  x=(-30 if side=='left' else W+30)+r.uniform(-18,145)*(1 if side=='left' else -1)
  y=H+20-r.uniform(0,98)
  ex=x+r.uniform(-40,63)*(1 if side=='left' else -1)
  ey=max(747,y-r.uniform(23,125))
  sprig(d,x,y,ex,ey,r.uniform(12,29),r.randrange(15,28))
for j in range(70):
 x=j*9-35+r.uniform(-5,5)
 y=H+15+r.uniform(-8,12)
 sprig(d,x,y,x+r.uniform(-40,40),H-r.uniform(14,86),r.uniform(10,22),r.randrange(13,25))
for side in ('left','right'):
 for j in range(9):
  x=(55+r.random()*140) if side=='left' else (W-55-r.random()*140)
  y=H-22-r.random()*103
  if x<200 or x>W-200:
   ellipse(d,(x-3,y-3,x+3,y+3),fill=r.choice([(137,35,43,245),(175,52,48,230),(199,98,57,230)]))
   ellipse(d,(x-1.4,y-2.2,x-.2,y-1.0),fill=(252,212,162,210))
def star(x,y,R,col=(234,194,128,220)):
 line(d,[(x-R,y),(x+R,y)],col,.8)
 line(d,[(x,y-R),(x,y+R)],col,.8)
 line(d,[(x-R*.45,y-R*.45),(x+R*.45,y+R*.45)],col,.5)
 line(d,[(x-R*.45,y+R*.45),(x+R*.45,y-R*.45)],col,.5)
 ellipse(d,(x-1.8,y-1.8,x+1.8,y+1.8),fill=(255,248,207,230))
for x,y,k in [(261,111,8),(323,184,3.8),(212,186,3.6),(77,757,4.4),(452,768,5.4),(268,873,4),(326,925,3.4)]:star(x,y,k)
fixed=[(x,y,p,t,3.2) for x,y,p,t in light_positions]
for i in range(38):
 y=r.uniform(125,261) if i<20 else r.uniform(718,888)
 fixed.append((r.uniform(26,W-26),y,r.uniform(0,2*math.pi),r.choice(['gold','cream','amber']),r.uniform(1,2.4)))
drift=[]
for i in range(80):
 region='top' if i<43 else 'bottom'
 drift.append((r.random()*W,r.random()*(245 if region=='top' else 236)+(0 if region=='top' else 707),r.uniform(.4,1.75),r.uniform(0,2*math.pi),region))
static=static.resize((W,H),Image.Resampling.LANCZOS)
NUM=72
for fi in range(NUM):
 t=fi/12
 im=static.copy()
 glow=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(glow)
 dots=Image.new('RGBA',(W,H),(0,0,0,0));dd=ImageDraw.Draw(dots)
 for x,y,ph,col,sz in fixed:
  u=.56+.44*math.sin(2*math.pi*(t/3)+ph);r0=8+u*5
  c=(255,176,77,round(38+57*u)) if col!='cream' else (255,237,192,round(46+59*u))
  gd.ellipse((x-r0,y-r0,x+r0,y+r0),fill=c)
  d0=sz*(.7+.3*u)
  center=(255,236,190,round(160+95*u)) if col!='amber' else (255,193,111,round(150+90*u))
  dd.ellipse((x-d0,y-d0,x+d0,y+d0),fill=center)
 for x,y,speed,ph,region in drift:
  yp=y+(t*speed*1.6)%13
  if region=='top' and yp>268:yp-=245
  if region=='bottom' and yp>955:yp-=245
  alpha=round(55+40*(.5+.5*math.sin(t*1.5+ph)));size=.6+speed*.45
  dd.ellipse((x-size,yp-size,x+size,yp+size),fill=(255,249,230,alpha))
 im=Image.alpha_composite(im,glow.filter(ImageFilter.GaussianBlur(radius=9)))
 im=Image.alpha_composite(im,dots)
 ImageDraw.Draw(im).rectangle((0,274,W,693),fill=(0,0,0,0))
 im.save(OUT/f'festive_{fi:03d}.png',optimize=True)
print('Rendered',NUM,'animated frames to',OUT)
