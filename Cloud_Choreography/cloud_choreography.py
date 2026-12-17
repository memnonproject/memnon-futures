"""Cloud Choreography, study 02. Artistic model, not an engineering prediction."""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates
from multiprocessing import Pool
W,H=1280,720; FPS=20; DURATION=32; N=FPS*DURATION
R=.96; f=R/2; shaft_height=1.37; shutter_R=1.02; offset=1.43
def unit(a): return np.asarray(a)/np.linalg.norm(a)
# Fixed representative sun vector: altitude 53 degrees, azimuth 225°.
sun=unit([-.426,-.426,.799]); U=unit(np.cross([0,0,1],sun)); V=np.cross(sun,U)
rng=np.random.default_rng(1304)
sites=[]; ring=[]
for j,(r,n) in enumerate([(7,12),(13,18),(19,24),(25,30),(31,36)]):
 for k in range(n):
  a=2*math.pi*(k/n+j*.015)
  sites.append((r*math.cos(a),r*math.sin(a),0));ring.append(j)
sites=np.array(sites); ring=np.array(ring); count=len(sites)
# A directional moving cloud, with soft edge and spatially varying thickness.
wind_direction=unit([.91,.41]) # cloud advection, no mechanical wind force
across=sites[:,:2]@wind_direction; along=sites[:,:2]@np.array([-wind_direction[1],wind_direction[0]])
def cloud_field(x,y,t):
 center=-64+0.87*t
 a=(x-center-2.8*np.sin(y/12))/22
 b=y/68
 # irregular soft-edged shadow profile
 return .91*np.exp(-((a*a+b*b)**2.3))
# simulate at 0.10 real seconds, 5.6× playback compression
rate=5.6; step=rate/FPS/3
tau=15.0 + rng.uniform(-2,2,count)+ring*.6
high=.71+rng.uniform(-.014,.014,count); low=.32+rng.uniform(-.014,.014,count)
temp=rng.uniform(.30,.69,count); open_=rng.integers(0,2,count).astype(bool); shade=np.where(open_,np.pi/2,0)
def calc(t):
 global temp,open_,shade
 light=1-cloud_field(across,along,t)
 # First-order dimensionless thermal model; optical occlusion follows projected shade area.
 exposure=1-np.cos(shade)
 eq=.085+1.27*light*exposure
 temp+=(eq-temp)*step/tau
 open_=np.where(temp>=high,False,np.where(temp<=low,True,open_))
 target=np.where(open_,np.pi/2,0)
 shade+=(target-shade)*min(1,step/0.30)
 return shade.copy(),temp.copy(),light.copy()
for t in np.arange(-160,0,step):calc(t)
history=[]
for i in range(N):
 t=i/FPS*rate
 for k in range(max(1,round(rate/FPS/step))): result=calc(t)
 history.append((t,*result))
# texture: high-resolution deterministic multi-scale meadow
texN=1024
texture=np.zeros((texN,texN),dtype=float)
for sigma,amp in [(65,1.2),(23,.8),(6,.45),(1.5,.17),(.45,.09)]:
 q=gaussian_filter(rng.standard_normal((texN,texN)),sigma,mode='wrap');texture+=amp*q/(q.std()+1e-8)
texture=np.tanh(texture/2.6)
def circ(r,n=28):
 a=np.arange(n)*2*np.pi/n;return np.column_stack([r*np.cos(a),r*np.sin(a),np.zeros(n)])
def solar_local(v,o): return np.array(v)@np.array([U,V,sun])+o
def disk(o,a,b,r,n=30): 
 th=np.arange(n)*2*np.pi/n;return o+r*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b)
def shadow(pts):
 return pts - pts[...,2,None]*sun/sun[2]
def shape_poly(a,b,r,kind):
 th=np.linspace(0,2*np.pi,36,endpoint=False)
 if kind==0: rr=np.full(36,r)
 elif kind==1: rr=r/np.maximum(abs(np.cos(th)),abs(np.sin(th))) # square circumscribes dish
 else: rr=r*(1+.11*(1+np.cos(6*th)))
 return rr[:,None]*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b)
def rgb(c,l):return tuple(int(np.clip(j*l,0,255)) for j in c)
def XY(points):return [tuple(x) for x in points]
def F(size,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+('Bold' if b else 'Regular')+'.ttf',size)
def FS(size):return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',size)
# shot cameras are stationary so motion is caused only by sunlight and shade; use dissolves at cuts.
class Camera:
 def __init__(self,eye,target,focal,kind):
  self.eye=np.array(eye,float);self.forward=unit(np.array(target)-eye);self.right=unit(np.cross(self.forward,[0,0,1]));self.up=np.cross(self.right,self.forward);self.focal=focal;self.kind=kind
  X,Y=np.meshgrid((np.arange(W)-W/2)/focal,(H/2-np.arange(H))/focal)
  rays=self.forward+X[...,None]*self.right+Y[...,None]*self.up
  k=np.where(rays[...,2]<-.0001,-self.eye[2]/np.minimum(rays[...,2],-.0001),1e5)
  self.groundmask=(rays[...,2]<-.0001)&(k<1700)
  ground=self.eye+rays*k[...,None]; xx=ground[...,0];yy=ground[...,1]
  self.wx=(xx*wind_direction[0]+yy*wind_direction[1]).astype(np.float32);self.wy=(-xx*wind_direction[1]+yy*wind_direction[0]).astype(np.float32)
  tex=map_coordinates(texture,[((yy+220)*3.9)%texN,((xx+220)*3.9)%texN],order=1,mode='wrap')
  rr=np.sqrt(xx*xx+yy*yy)
  # gentle mown circular paths and untrampled outer meadow
  path=np.maximum.reduce([np.exp(-((rr-r)/.65)**6) for r in [3.6,10,16,22,28,34.5]])
  base=np.empty((H,W,3),np.float32)
  for c,(v,scale) in enumerate(zip([137,153,90],[23,21,20])):
   base[...,c]=v+scale*tex+9*path
  # aerial haze for distant surfaces
  haze=np.clip((k-90)/700,0,.85)
  base=base*(1-haze[...,None])+np.array([171,184,161])*haze[...,None]
  # sky and distant ridgelines, including diffuse clouds above horizon
  alt=np.clip(rays[...,2],0,1)
  sky=np.empty_like(base)
  for c,(lo,hi) in enumerate(zip([221,228,217],[90,149,181])):
   sky[...,c]=lo+(hi-lo)*np.sqrt(alt)
  base=np.where(self.groundmask[...,None],base,sky)
  self.base=np.clip(base,0,255)
  if self.kind!='aerial':
   # cloud plane at illustrative 42 m: projected onto ground using same sun vector
   ck=np.where(rays[...,2]>.002,(42-self.eye[2])/np.maximum(rays[...,2],.002),1e5)
   cpt=self.eye+rays*ck[...,None]-42*sun/sun[2]
   self.cx=(cpt[...,0]*wind_direction[0]+cpt[...,1]*wind_direction[1]).astype(np.float32)
   self.cy=(-cpt[...,0]*wind_direction[1]+cpt[...,1]*wind_direction[0]).astype(np.float32)
   self.cloudtex=map_coordinates(texture,[((cpt[...,1]+220)*6)%texN,((cpt[...,0]+220)*6)%texN],order=1,mode='wrap')
   self.skymask=(rays[...,2]>.002)
  self.devices=[]
  for j,site in enumerate(sites):
   o=site+np.array([0,0,shaft_height]);focus=o+f*sun;sc=focus+offset*sun
   # faceted parabolic dish exactly f from vertex; rim at f.
   n=24; az=np.arange(n)*2*np.pi/n; rings=[]
   for rad in [0,R*.36,R*.72,R]:
    rings.append(solar_local(np.column_stack([rad*np.cos(az),rad*np.sin(az),np.ones(n)*rad**2/(4*f)]),o))
   faces=[];reflect=[]
   for ri in range(3):
    for k in range(n):
     m=(k+1)%n; poly=np.array([rings[ri][k],rings[ri][m],rings[ri+1][m],rings[ri+1][k]])
     q,z=self.p(poly)
     # mirror appearance: normals vary with radius and azimuth; sky/earth gradients on polished aluminum.
     faceangle=az[k]+np.pi/n
     shimmer=.80+.13*np.cos(faceangle-.75)+.09*np.sin(2*faceangle+.8)+.08*ri
     reflect.append((z.mean(),q, rgb([175,195,202],shimmer)))
   rim,_=self.p(rings[-1]); shadowrim,_=self.p(shadow(rings[-1]))
   footing,_=self.p(site+circ(.26)+[0,0,.02])
   support=[]
   def line(a,b,width,c):
    q,z=self.p([a,b]); w=max(1,round(width*self.focal/max(z.mean(),.1)));support.append((q,w,c))
   line(site+[0,0,.05],o,.095,(67,76,71))
   line(site+[0,0,.05]+U*.035,o+U*.035,.035,(150,161,154))
   for sign in [-1,1]:
    a=focus+sign*R*U; b=sc+sign*(shutter_R+.10)*U
    line(a,b,.045,(85,92,84))
   line(focus-R*U,focus,.038,(92,57,35))
   line(sc-(shutter_R+.18)*U,sc+(shutter_R+.18)*U,.04,(91,94,84))
   foc,_=self.p([focus]);q0,z0=self.p([site])
   self.devices.append(dict(o=o,focus=focus,sc=sc,faces=reflect,rim=rim,shrim=shadowrim,foot=footing,lines=support,foc=foc[0],depth=z0[0]))
  self.order=sorted(range(count),key=lambda j:-self.devices[j]['depth'])
 def p(self,points):
  q=np.asarray(points)-self.eye;z=q@self.forward
  return np.stack([W/2+self.focal*(q@self.right)/np.maximum(z,.05),H/2-self.focal*(q@self.up)/np.maximum(z,.05)],axis=-1),z
 def hills(self,im):
  if self.kind=='aerial':return
  # atmospheric relief at horizon; coordinates set by projection of far terrain.
  d=ImageDraw.Draw(im)
  q,_=self.p([[0,1200,0],[0,1200,1]])
  # camera's horizon independent of world azimuth
  hor=H/2+self.focal*self.forward[2]/np.sqrt(1-self.forward[2]**2)
  horizon=int(hor)
  if horizon<0:return
  for j,(fill,dy,amp) in enumerate([((146,166,166),-18,18),((126,152,143),-7,23),((115,143,117),5,16)]):
   ridge=[(x,horizon+dy-amp*(.56+.27*math.sin(.009*x+j*1.6)+.17*math.sin(.021*x+j))) for x in range(-5,W+10,7)]
   d.polygon(ridge+[(W,horizon+13),(0,horizon+13)],fill=fill)
 def draw(self,i):
  t,theta,temp,light=history[i]
  cloud=cloud_field(self.wx,self.wy,t)
  # shade direct component, leaving diffuse skylight
  groundfac=1-.39*cloud
  v=np.where(self.groundmask[...,None],self.base*groundfac[...,None],self.base)
  if self.kind!='aerial':
   cs=cloud_field(self.cx,self.cy,t)
   alpha=np.clip((cs-.06)*1.6+self.cloudtex*.13,0,.95)*self.skymask
   cloudcol=np.array([226,229,220])-np.clip(cs[...,None]+self.cloudtex[...,None]*.12,0,1)*np.array([36,33,26])
   v=v*(1-alpha[...,None])+cloudcol*alpha[...,None]
  im=Image.fromarray(np.uint8(np.clip(v,0,255)));self.hills(im)
  d=ImageDraw.Draw(im)
  # shadow shapes: physically projected onto horizontal meadow along sun vector.
  mask=Image.new('L',(W,H));md=ImageDraw.Draw(mask)
  disks={}
  for j,data in enumerate(self.devices):
   if data['depth']<.6:continue
   sc=data['sc']; B=math.cos(theta[j])*V+math.sin(theta[j])*sun
   kind=0 if ring[j] in [0,2,4] else (1 if ring[j]==1 else 2)
   # different rings of subtly distinct shade silhouettes
   poly=sc+shape_poly(U,B,shutter_R,kind)
   q,z=self.p(poly);sh,_=self.p(shadow(poly));l=light[j]
   shadeval=int(82*l)
   md.polygon(XY(data['shrim']),fill=shadeval);md.polygon(XY(sh),fill=shadeval)
   # thin supports shadow
   p,_=self.p(shadow(np.array([sites[j],data['o'],sc])));md.line(XY(p),fill=shadeval,width=1)
   disks[j]=(q,z,poly)
  mask=mask.filter(ImageFilter.GaussianBlur(.75))
  im=Image.composite(Image.new('RGB',(W,H),(30,49,40)),im,mask);d=ImageDraw.Draw(im)
  for j in self.order:
   if j not in disks:continue
   data=self.devices[j]; l=light[j]; lum=.62+.38*l
   q,z,poly=disks[j]
   d.polygon(XY(data['foot']),fill=rgb((123,127,118),lum))
   for p,w,c in data['lines']:d.line(XY(p),fill=rgb(c,lum),width=w)
   # Rotating disc's two faces: warm ochre vs dark blue slate.
   B=math.cos(theta[j])*V+math.sin(theta[j])*sun
   normal=np.cross(U,B)
   front=np.dot(normal,self.eye-data['sc'])>0
   shade_c= (183,114,45) if front else (64,102,111)
   # near-optical alignment makes open disc narrow from overhead skyward viewpoint.
   shade_c=rgb(shade_c,lum*(.72+.28*abs(np.dot(normal,sun))))
   # combine faces by depth; dish kept behind shade when geometric projection overlaps.
   faces=list(data['faces'])
   faces.append((z.mean(),q,shade_c))
   for depth,p,c in sorted(faces,key=lambda b:-b[0]): 
    if p[:,0].max()>=0 and p[:,0].min()<W and p[:,1].max()>=0 and p[:,1].min()<H:
     d.polygon(XY(p),fill=(c if depth==z.mean() else rgb(c,lum)))
   # rim and shade rim fine metallic edges
   rim=data['rim'];w=max(1,round(.025*self.focal/max(data['depth'],1)))
   d.line(XY(np.vstack([rim,rim[0]])),fill=rgb((211,225,221),lum),width=w)
   d.line(XY(np.vstack([q,q[0]])),fill=rgb((76,67,53),lum),width=w)
   axis,_=self.p([data['sc']-U*(shutter_R+.09),data['sc']+U*(shutter_R+.09)])
   d.line(XY(axis),fill=rgb((119,125,118),lum),width=1)
   # focal receiver
   x,y=data['foc'];rr=max(1.0,.028*self.focal/max(data['depth'],1))
   d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=rgb((107,75,53),lum))
  # several people outside array establish scale
  for pos,body in [((-12,-36,0),(47,75,79)),((-10.4,-36.5,0),(142,96,53)),((13,-36.4,0),(56,66,62)),((15,-37,0),(103,109,92))]:
   self.person(d,pos,body)
  return im
 def person(self,d,pos,coat):
  p=np.array(pos)
  def pp(a):return self.p([p+a])[0][0]
  h=pp([0,0,1.7]);foot=pp([0,0,0]);s=np.linalg.norm(h-foot)/1.7
  if s<2 or s>160 or not 0<h[0]<W:return
  sh,_=self.p(shadow(np.array([p,p+[0,0,1.7]])));d.line(XY(sh),fill=(78,93,70),width=max(1,int(s*.13)))
  for side in [-1,1]:
   d.line([tuple(pp([side*.08,0,.85])),tuple(pp([side*.13,0,.04]))],fill=(49,53,51),width=max(1,int(.12*s)))
  d.line([tuple(pp([0,0,.86])),tuple(pp([0,0,1.45]))],fill=coat,width=max(2,int(.29*s)))
  for side in [-1,1]:
   d.line([tuple(pp([side*.14,0,1.4])),tuple(pp([side*.24,0,.93]))],fill=coat,width=max(1,int(.09*s)))
  d.ellipse((h[0]-.085*s,h[1]-.085*s,h[0]+.085*s,h[1]+.085*s),fill=(177,140,100))
# fixed cameras with coherent thermal simulation across all shots
cameras=[Camera([-56,-56,101],[0,0,0],1130,'aerial'),
         Camera([9,-62,8.0],[0,0,1.8],850,'hillside'),
         Camera([-30,-39,61],[0,0,0],650,'aerial')]
def addtitles(im,i):
 d=ImageDraw.Draw(im);t=i/FPS
 # sparse editorial overlay, letterbox bands, no telemetry or UI clutter.
 d.rectangle((0,0,W,54),fill=(19,29,29));d.rectangle((0,H-43,W,H),fill=(19,29,29))
 d.text((28,9),"CLOUD CHOREOGRAPHY",font=F(22,True),fill=(231,230,213))
 d.text((W-202,17),"MEMNON  /  STUDY 02",font=F(13),fill=(190,193,171))
 if t<3.3: caption="A landscape instrument for expressing the movement of sunlight across the Earth."
 elif t<11:caption="120 autonomous solar oscillators · five concentric rings"
 elif t<22:caption="Cloud cover interrupts heating; thermal inertia delays the response."
 else:caption="The sunlight returns. A collective pattern emerges, without a central conductor."
 d.text((29,H-31),caption,font=F(16),fill=(227,229,211))
 return im
def render(i):
 t=i/FPS
 if t<13:im=cameras[0].draw(i)
 elif t<23:im=cameras[1].draw(i)
 else:im=cameras[2].draw(i)
 im=addtitles(im,i)
 if i in [90,320,520]: im.save({90:'Cloud_Choreography_Aerial.png',320:'Cloud_Choreography_Hillside.png',520:'Cloud_Choreography_Return.png'}[i])
 im.save(f'cc_frames/{i:04d}.jpg',quality=91,subsampling=0)
 return i
if __name__=='__main__':
 os.makedirs('cc_frames',exist_ok=True)
 if os.environ.get('PREVIEW'):
  for i in [90,320,520]:render(i)
 else:
  with Pool(7) as pool:
   for n,i in enumerate(pool.imap_unordered(render,range(N),chunksize=3)):
    if n%50==0: print('Rendered',n+1,'of',N,flush=True)
