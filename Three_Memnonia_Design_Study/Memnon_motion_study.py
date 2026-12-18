"""Original SOTA design studies, 2026-12-18. Requires numpy, Pillow, ffmpeg.
Conceptual solar geometry and thermal response only; uncalibrated.
Run: python Memnon_motion_study.py
"""
import numpy as np, math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
OUT=Path(__file__).resolve().parent
W,H=1280,720; FPS=15
BG='#f4f0e5'; INK='#233d3d'; MUT='#536e6b'; GOLD='#d99a35'; LIGHT='#ffe2a1'; DARK='#293d42'; GREEN='#6c8972'; PALE='#e4e8d7'; SHADOW='#b2b9ad'; COLD='#829eaa'; RED='#b7553b'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; S='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def font(n,b=False,serif=False):return ImageFont.truetype(S if serif else B if b else F,n)
def tx(d,p,s,n=20,c=INK,b=False,serif=False,anchor=None):d.text(p,s,font=font(n,b,serif),fill=c,anchor=anchor)
def line(d,pts,c=INK,w=3):d.line([tuple(map(float,p)) for p in pts],fill=c,width=w,joint='curve')
def poly(d,pts,c,outline=None,w=2):d.polygon([tuple(map(float,p)) for p in pts],fill=c,outline=outline,width=w)
def circle(d,p,r,c,o=None,w=2):
 x,y=p;d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=o,width=w)
def arrow(d,a,b,c=GOLD,w=3):
 line(d,[a,b],c,w);a=np.array(a);b=np.array(b);v=b-a;v=v/(np.linalg.norm(v)+1e-9);p=np.array([-v[1],v[0]])
 poly(d,[b,b-12*v+5*p,b-12*v-5*p],c)
def box(d,xy,fill='#fffdf7',outline='#cdd5c8'):d.rounded_rectangle(xy,14,fill=fill,outline=outline,width=2)
def solar(lat,dec,hour):
 p,q,h=np.radians([lat,dec,(hour-12)*15]);return np.array([-np.cos(q)*np.sin(h),np.cos(p)*np.sin(q)-np.sin(p)*np.cos(q)*np.cos(h),np.sin(p)*np.sin(q)+np.cos(p)*np.cos(q)*np.cos(h)])
def azel(s):return (math.degrees(math.atan2(s[0],s[1]))%360,math.degrees(math.asin(np.clip(s[2],-1,1))))
def flux(s):return 850*np.clip(s[2]/.18,0,1) if s[2]>0 else 0
def shadow(p,s,height,width):
 if s[2]<=0:return False
 # slab intersection of ray p+lambda*s with square tower
 lo,hi=0,height/s[2]
 for j in range(2):
  if abs(s[j])<1e-9:
   if abs(p[j])>width/2:return False
  else:
   t=sorted([(-width/2-p[j])/s[j],(width/2-p[j])/s[j]])
   lo,hi=max(lo,t[0]),min(hi,t[1])
 return hi>=lo and hi>0
def throat(p,s):
 if s[2]<=0:return 0
 pos=np.array(p)+2.4*s[:2]/s[2]
 if not (-3<pos[0]<3 and -2<pos[1]<2):return 0
 # fin east at x=3.4, y +-2.5, height 2.2 above grade
 if s[0]>0:
  a=(3.4-p[0])/s[0];z=-2.4+a*s[2];y=p[1]+a*s[1]
  if 0<z<2.2 and abs(y)<2.5:return 0
 return 1
TP=np.array([[-2,1.2],[-.3,1.2],[1.4,1.2]])
ANG=np.radians(np.arange(0,360,60)); NOR=np.stack([np.sin(ANG)*.707,np.cos(ANG)*.707,np.ones(6)*.707],axis=1)
# radial field of separate instrument stations; all N sector, no modifications to monument.
ST=np.array([(x,5) for x in [-10,-5,0,5,10]]+[(x,8.5) for x in [-16,-10,-4,4,10,16]]+[(x,18) for x in [-20,-10,0,10,20]])
def simulate(kind):
 ts=np.arange(5,19.00001,10/3600); dt=10
 N=[3,6,len(ST)][kind];T=np.zeros((len(ts),N))+20;state=np.zeros((len(ts),N),bool);lit=np.zeros_like(T);angle=np.zeros_like(T)
 for i,t in enumerate(ts):
  s=solar(42.5 if kind<2 else 38.9,0,t); G=flux(s)
  if kind==0: L=np.array([throat(p,s) for p in TP]); EQ=20+65*G/850*L; tau=np.array([120,180,240])
  elif kind==1: L=np.maximum(0,NOR@s); EQ=20+60*G/850*L;tau=np.array([500,650,800,950,720,580])
  else: L=np.array([not shadow(p,s,12,1.2) and s[2]>0 for p in ST]); EQ=20+65*G/850*L;tau=np.linspace(75,180,N)
  lit[i]=L
  if i:
   T[i]=EQ+(T[i-1]-EQ)*np.exp(-dt/tau)
   high,low=(49,37) if kind==1 else (55,44)
   state[i]=(state[i-1] | (T[i]>=high)) & (T[i]>low)
   if kind==1: angle[i]=angle[i-1]+(state[i]*65+12-angle[i-1])*(1-np.exp(-dt/130))
 return ts,T,state,lit,angle
DATA=[simulate(k) for k in range(3)]
def base(k,t,subtitle):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 tx(d,(36,20),'SOTA  /  MEMNON FUTURES',15,MUT,True)
 names=['Throathole','Unfolding flower','Washington Monumemnonium']
 tx(d,(35,44),names[k],39,INK,serif=True)
 tx(d,(37,98),subtitle,19,MUT)
 s=solar(42.5 if k<2 else 38.9,0,t);az,el=azel(s); mins=round(t*60);clock=f'{mins//60:02d}:{mins%60:02d}'
 tx(d,(1240,29),clock+' SOLAR TIME',20,INK,True,anchor='ra')
 tx(d,(1240,58),f'Equinox  |  az {az:.0f}°  |  elev {el:.0f}°',17,MUT,anchor='ra')
 line(d,[(36,133),(1244,133)],'#a5b6a6',2)
 tx(d,(36,680),'CONCEPT SIMULATION • idealized equinox sun • illustrative thermal thresholds • not measured performance',15,MUT)
 x=36+1208*(t-5)/14;line(d,[(36,655),(1244,655)],'#c5cec0',4);circle(d,(x,655),7,GOLD)
 return im,d,s
def legend(d,x,y):
 circle(d,(x,y),7,GOLD);tx(d,(x+15,y-10),'warm / enabled',17)
 circle(d,(x+180,y),7,COLD);tx(d,(x+195,y-10),'cool / silent',17)
def strip(d,values,states,x,y,w=395):
 N=len(values)
 for i,(v,q) in enumerate(zip(values,states)):
  yy=y+i*29
  tx(d,(x,yy-2),f'{i+1:02d}',14,MUT,True)
  d.rounded_rectangle((x+34,yy,x+w-56,yy+15),6,fill='#dce3db')
  d.rounded_rectangle((x+34,yy,x+34+max(1,(w-90)*np.clip((v-20)/65,0,1)),yy+15),6,fill=GOLD if q else COLD)
  tx(d,(x+w-46,yy-3),f'{v:.0f}°',15,INK)
def proj(o,sc):
 def p(v):
  x,y,z=v
  return np.array([o[0]+sc*(.86*x-.60*y),o[1]+sc*(.32*x+.46*y-z)])
 return p
def ground(d,p,r=8):
 poly(d,[p((x,y,0)) for x,y in [(-r,-r),(r,-r),(r,r),(-r,r)]],PALE,'#b9c9b5')
def sunicon(d,s,o=(690,190)):
 x,y=o;circle(d,o,20,LIGHT,GOLD);v=np.array([s[0],-s[1]])*30;arrow(d,(x,y+30),(x-v[0],y+65-v[1]))
def section_throat(d,s,L,T,st):
 box(d,(36,153,785,633));box(d,(804,153,1244,633))
 tx(d,(56,168),'E–W section  /  looking north',19,INK,True)
 # pit from x= -3 to 3; z= -2.4, fin x=3.4. section projection ignores north incidence
 scale=72;ox=395; oy=355
 P=lambda x,z:(ox+scale*x,oy-scale*z)
 poly(d,[P(-3.8,0),P(-3,0),P(-3,-2.4),P(3,-2.4),P(3,0),P(3.8,0),P(3.8,-2.65),P(-3.8,-2.65)],'#c5b59b',INK)
 line(d,[P(-3,0),P(3,0)],'#b7c6c3',2)
 line(d,[P(3.4,0),P(3.4,2.2)],DARK,11)
 tx(d,P(3.4,2.2)+np.array([0,-7]),'FIN',13,MUT,True,anchor='ms')
 for i,p in enumerate(TP):
  x=p[0];col=GOLD if st[i] else COLD
  line(d,[P(x,-2.38),P(x,-1.93)],col,15);circle(d,P(x,-1.93),9,col,DARK)
  if L[i]>.5:
   a=P(x,-2.4);b=P(x+2.4*s[0]/s[2],0);arrow(d,b,a,GOLD,3)
  tx(d,P(x,-2.7),str(i+1),16,INK,True,anchor='ma')
 # acoustic mouth and formant vanes shown detached at top
 tx(d,(57,568),'Receivers below grade; fin and rim gate direct sun.',17,MUT)
 tx(d,(57,595),'Section rays only shown for 3D-visible receivers.',15,MUT)
 tx(d,(821,170),'Thermal memory',21,INK,True);tx(d,(821,203),'Absorber temperature (proxy)',16,MUT)
 strip(d,T,st,823,243)
 line(d,[(823,345),(1225,345)],'#cdd5c8',2)
 tx(d,(823,365),'Acoustic outlet concept',20,INK,True)
 # stylized cutaway of two variable cavities
 poly(d,[(835,430),(885,430),(915,402),(984,402),(1018,430),(1084,430),(1129,395),(1199,395),(1199,495),(1129,495),(1084,460),(1018,460),(984,488),(915,488),(885,460),(835,460)],'#e1d1b1',INK)
 line(d,[(955,404),(955,443 if st[0] else 420)],GREEN,7);line(d,[(1155,397),(1155,460 if st[1] else 420)],GREEN,7)
 arrow(d,(845,445),(892,445),GOLD)
 tx(d,(823,512),'Thermal vanes reshape two chambers.',17,MUT)
 tx(d,(823,538),'Source tubes supply the tone;',17,MUT)
 tx(d,(823,563),'cavities filter it (formants).',17,MUT)
 legend(d,823,605)
def petal(d,p,a,deg,hot):
 r=np.array([math.sin(a),math.cos(a),0.]);q=np.array([math.cos(a),-math.sin(a),0.])
 # elongated leaf with articulated hinge at radial .52 height 1.1
 base=np.array([0,0,1.1])+r*.52; beta=math.radians(deg);v=r*math.sin(beta)+np.array([0,0,math.cos(beta)])
 tip=base+v*3.3
 shape=[base,base+v*1.25+q*.53,base+v*2.45+q*.40,tip,base+v*2.45-q*.40,base+v*1.25-q*.53]
 poly(d,[p(a) for a in shape], '#b9ceaa' if hot else '#8ba796',INK,2)
 line(d,[p(base),p(tip)],'#52796a',2);circle(d,p(base),5,GOLD if hot else COLD,DARK)
def flower(d,s,L,T,st,ang):
 box(d,(36,153,785,633));box(d,(804,153,1244,633))
 tx(d,(56,168),'Articulated six-petal study',19,INK,True)
 p=proj((400,506),70);ground(d,p,2.25)
 base=[p((.85*math.cos(a),.85*math.sin(a),.1)) for a in np.linspace(0,2*math.pi,45)]
 top=[p((.85*math.cos(a),.85*math.sin(a),1.1)) for a in np.linspace(0,2*math.pi,45)]
 poly(d,base,'#78877c',INK);poly(d,[*top[:23],*base[:23][::-1]],'#759084',INK);poly(d,top,'#a6b6a0',INK)
 order=sorted(range(6),key=lambda i:p((math.sin(ANG[i]),math.cos(ANG[i]),0))[1])
 for j in order[:3]:petal(d,p,ANG[j],ang[j],st[j])
 for j,a in enumerate(ANG):
  v=(.32*math.sin(a),.32*math.cos(a));b=p((*v,1.1));top=p((*v,2.6+(j%3)*.32));line(d,[b,top], '#b68a42',10);circle(d,top,5,'#e9c379',INK)
 for j in order[3:]:petal(d,p,ANG[j],ang[j],st[j])
 tx(d,(56,592),'Counterbalanced petals; small receiver shutters in the hub.',16,MUT)
 tx(d,(823,170),'Petal actuator temperature',21,INK,True)
 tx(d,(823,204),'Six fixed absorbers, different azimuths',16,MUT)
 strip(d,T,st,823,239)
 line(d,[(823,430),(1225,430)],'#cdd5c8',2)
 tx(d,(823,447),'Opening is slow; flutter is local.',19,INK,True)
 tx(d,(823,484),'Petals are not tracking mirrors here.',17,MUT)
 tx(d,(823,513),'Tube hot ends use separate optics.',17,MUT)
 tx(d,(823,542),'Future: co-design articulated reflectors',17,MUT)
 tx(d,(823,567),'and focal receivers as matched pairs.',17,MUT)
 legend(d,823,606)
def mono(d,s,L,T,st):
 box(d,(36,153,785,633));box(d,(804,153,1244,633))
 tx(d,(56,168),'Plan  /  12 m pilot gnomon • 16 stations',19,INK,True)
 o=np.array([409,510]);sc=12.6
 P=lambda q:o+sc*np.array([q[0],-q[1]])
 for y in [5,8.5,18]:
  line(d,[P((-22,y)),P((22,y))],'#c7d1c5',2)
 # project square top shadow; clipped to diagram bounds via temporary mask crop
 if s[2]>0:
  a=-s[:2]*12/s[2]; a=a*min(1,80/max(1,np.linalg.norm(a)))
  shadowim=Image.new('RGB',(730,405),'#fffdf7');sd=ImageDraw.Draw(shadowim)
  # construct hull of projected base + top square
  from scipy.spatial import ConvexHull
  vertices=np.array([[-.6,-.6],[-.6,.6],[.6,-.6],[.6,.6]])
  pts=np.vstack([vertices,vertices+a]); hull=ConvexHull(pts)
  vv=[P(q) for q in pts[hull.vertices]]
  # clipping polygon to panel by layer mask
  mask=Image.new('L',(W,H));md=ImageDraw.Draw(mask);poly(md,vv,255);clip=Image.new('L',(W,H));ImageDraw.Draw(clip).rectangle((48,200,773,584),fill=255)
  from PIL import ImageChops
  d._image.paste(SHADOW,(0,0,W,H),ImageChops.multiply(mask,clip))
 for j,q in enumerate(ST):
  v=P(q);circle(d,v,9,GOLD if st[j] else COLD,INK)
  if not L[j]:circle(d,v,12,None,DARK,2)
  tx(d,v+np.array([0,17]),str(j+1),12,MUT,anchor='ma')
 poly(d,[P(q) for q in [[-.6,-.6],[-.6,.6],[.6,.6],[.6,-.6]]],DARK)
 arrow(d,(738,252),(738,210),INK,2);tx(d,(738,204),'N',14,INK,True,anchor='ms')
 tx(d,(56,592),'Dark rings mark geometrical shade; color lags with heat capacity.',16,MUT)
 tx(d,(823,171),'Shadow is the conductor',21,INK,True)
 tx(d,(823,210),f'{sum(~L.astype(bool)):02d}  receiving no direct sun',20,INK)
 tx(d,(823,246),f'{sum(st):02d}  thermally enabled',20,INK)
 for j in range(len(ST)):
  x=848+(j%8)*48;y=318+(j//8)*58
  circle(d,(x,y),15,GOLD if st[j] else COLD,INK);tx(d,(x,y),str(j+1),13,INK,True,anchor='mm')
 line(d,[(823,420),(1225,420)],'#cdd5c8',2)
 tx(d,(823,441),'Each station: independent solar',18,MUT)
 tx(d,(823,468),'collector, receiver and resonator.',18,MUT)
 tx(d,(823,507),'No electronic score or moving tower.',17,INK)
 tx(d,(823,536),'Season changes the shadow paths;',17,MUT)
 tx(d,(823,565),'clouds interrupt the composition.',17,MUT)
 legend(d,823,607)
def render(k,t):
 names=['Shadow and resonance in a sun-aligned architectural cavity','Diurnal unfolding with local thermokinetic modulation','A removable field of independent instruments']
 im,d,s=base(k,t,names[k]);ts,T,st,L,A=DATA[k];j=int(np.clip(round((t-5)*360),0,len(ts)-1))
 [section_throat,flower,mono][k](d,s,L[j],T[j],st[j],*([A[j]] if k==1 else []))
 return im
if __name__=='__main__':
 # Source output is reproducible, no external media.
 for k,t in enumerate([float(DATA[0][0][np.argmax(DATA[0][2].sum(axis=1))]),12.2,float(DATA[2][0][np.argmax(((~DATA[2][3].astype(bool))&(~DATA[2][2])).sum(axis=1)*(DATA[2][0]>7)*(DATA[2][0]<17))])]):
  render(k,t).save(OUT/f'concept_{k+1}.png')
 command=['ffmpeg','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'Memnon_Three_Motion_Studies.mp4')]
 proc=subprocess.Popen(command,stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
 for k in range(3):
  for t in np.linspace(5.8,18.2,FPS*14):
   proc.stdin.write(render(k,t).tobytes())
 proc.stdin.close();assert proc.wait()==0
