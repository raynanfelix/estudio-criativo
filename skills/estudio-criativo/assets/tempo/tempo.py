from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import moderngl as gl,math,subprocess,sys,wave,imageio_ffmpeg
from math import pi,sin,cos
root=Path(__file__).resolve().parent
c=gl.create_standalone_context();W=720;H=1280;fps=60;D=8
def texture(img):
 t=c.texture(img.size,4,img.convert('RGBA').tobytes());t.build_mipmaps();return t
def lettering(im,pos,s,sz,col,face='b'):
 d=ImageDraw.Draw(im);d.text(pos,s,font=ImageFont.truetype(str(root/(face+'.ttf')),sz),anchor='mm',fill=col)
dial=Image.new('RGB',(1600,1600),'#140e10');d=ImageDraw.Draw(dial)
for i in range(360):
 a=i*pi/180
 def point(r):return (800+r*sin(a),800-r*cos(a))
 d.line((point(745),point(675 if i%30==0 else 700 if i%6==0 else 729)),fill='#ffe0ac' if i%6==0 else '#8f612f',width=8 if i%30==0 else 3)
 if i%30==0:lettering(dial,point(595),['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][i//30],82,'#fbe0b2','r')
for i in [752,758,688,532,510,494]:d.ellipse((800-i,800-i,800+i,800+i),outline='#d7a565',width=3)
for i in range(80):
 a=i*pi/40
 d.line([(800+460*sin(a+x*.003),800+460*cos(a+x*.003)) for x in range(25)],fill='#976635',width=4)
texture(dial).use(0);texture(Image.open(root/'nota.jpg')).use(1)
def title(s,sub):
 im=Image.new('RGBA',(W,H));lettering(im,(360,169),sub,39,'#f6e6d1','r');lettering(im,(360,245),s,79,'#fff6e6');return texture(im)
titles=[title('seu tempo?','Quanto vale'),title('seu dinheiro?','E pra onde vai'),title('cada minuto.','Faça valer')]
pr=c.program(vertex_shader="""#version 330
in vec2 p;out vec2 uv;
void main(){gl_Position=vec4(p,0,1);uv=p;}
""",fragment_shader="""#version 330
in vec2 uv;out vec4 frag;uniform sampler2D dial;uniform sampler2D note;uniform sampler2D caption;uniform float t;
#define PI 3.14159265
mat2 rot(float a){float s=sin(a),c=cos(a);return mat2(c,-s,s,c);}
float hash(vec2 p){return fract(sin(dot(p,vec2(36.43,83.17)))*45711.841);}
float noise(vec2 p){vec2 f=fract(p);p=floor(p);f=f*f*(3.-2.*f);return mix(mix(hash(p),hash(p+vec2(1,0)),f.x),mix(hash(p+vec2(0,1)),hash(p+vec2(1)),f.x),f.y);}
vec3 ruby=vec3(1.,.033,.012),gold=vec3(1.,.58,.23);
float line(float x,float w){return 1.-smoothstep(w,w+.003,abs(x));}
float sq(float x){return x*x;}
float peak(float x){return exp(-x*x);}
float ring(vec3 p,float r,float b){return length(vec2(length(p.xy)-r,p.z))-b;}
float sd(vec3 p){
 float r=length(p.xy);
 return min(min(ring(p,1.,.066),ring(p+vec3(0,0,.02),1.108,.031)),min(ring(p,.535,.026),ring(p,.628,.018)));
}
vec3 env(vec3 r){
 float f=pow(abs(sin(4.*atan(r.x,r.z)+t*1.2)),16.);
 return (gold*(.24+f*1.5)+ruby*2.*peak((r.y-.35)*5.)+vec3(1.8,1.6,1.3)*peak((r.x+.4)*12.))*(.25+.8*abs(r.y));
}
void main(){
 float k=mod(t,2.);float b=mod(t,.5);
 vec2 q=uv*vec2(1,1.77778);q.y+=.16;
 float l=length(q);float glow=exp(-b*10.);
 vec3 col=vec3(.011,.009,.016)+ruby*.095*peak((l-1.)*1.75);
 for(int i=0;i<4;i++){
  float id=float(i);vec2 g=rot(.025*t*(id+1.))*q*(22.+id*19.)+vec2(id*7.,t*(.8+id*.45));
  float n=hash(floor(g));float z=length(fract(g)-.5);
  col+=gold*step(.91,n)*peak(z*(9.+5.*id))*(.12+n*n*n)*(.3+.7*sq(sin(n*55.+t)));
 }
 float zoom=1.+.04*glow;
 if(t<2. || t>=6.){
  float phase=t<2.?k:2.-k;
  float distance=2.68-.96*exp(-4.*phase)-1.77*pow(smoothstep(1.38,2.,phase),3.);
  vec3 ro=vec3(0,0,distance);
  vec3 ray=normalize(vec3(q*.54/zoom,-1.));
  float a=.64*cos(phase*1.53)+.18;
  ro.xz=rot(a)*ro.xz;ray.xz=rot(a)*ray.xz;
  ro.yz=rot(.4*sin(t*2.))*ro.yz;ray.yz=rot(.4*sin(t*2.))*ray.yz;
  vec3 p=ro-ray*ro.z/ray.z;float r=length(p.xy);float theta=atan(p.y,p.x);
  vec2 v=rot(.17*sin(t*2.))*p.xy;
  if(r<1.12 && r>.535){
   vec3 face=texture(dial,v*vec2(.49,-.49)+.5).rgb;
   col=face*(.48+.75*sq(cos(theta+t)))+gold*.15*peak((p.x-sin(t*3.))*8.);
   if(r>1.035)col=gold*(.22+.5*pow(abs(sin(theta*110.)),6.));
  }
  if(r<.536){
   float blades=pow(.5+.5*cos(theta*24.+sin(r*5.)*8.-t*6.),8.);
   col=gold*(.16+.5*blades)*smoothstep(.36,.52,r)+ruby*peak((r-.34)*16.)*(1.+glow);
   col+=vec3(1,.6,.44)*line(r-.345,.003);
  }
  for(int j=0;j<2;j++){
   vec2 h=rot(j==0?t*2.3:t*.28+2.)*p.xy;
   if(h.y>.12&&h.y<(j==0?.92:.72)&&abs(h.x)<(j==0?.009:.024))col=j==0?ruby*3.:gold*1.6;
  }
  float dist=0.;
  for(int i=0;i<32;i++){
   vec3 x=ro+ray*dist;float h=sd(x);
   if(h<.0015){
    vec2 e=vec2(.001,0);vec3 n=normalize(vec3(sd(x+e.xyy),sd(x+e.yxy),sd(x+e.yyx))-h);
    col=env(reflect(ray,n))+.18*gold;break;
   }
   dist+=h;if(dist>5.)break;
  }
  col+=ruby*.17*peak((r-1.04)*9.);
 }else if(t<4.){
  float r=l/(.72+.64*exp(-k*4.)+.24*smoothstep(1.55,2.,k));float a=atan(q.y,q.x);
  vec2 disk=rot(1.28*sin(k*2.7))*q;
  float rad=length(disk*vec2(1.,3.4));
  float dust=noise(vec2(r*32.,a*1.8-t*4.))+.35*noise(q*74.);
  col*=smoothstep(.61,.68,r);
  col+=ruby*(dust+.1)*1.12*peak((r-.8)*4.)+vec3(2.1,.9,.6)*peak((r-.68)*88.);
  col+=(ruby*.82+vec3(.65,.31,.15)*dust)*peak((rad-.86)*7.)*(.45+noise(vec2(rad*100.,a*4.+t*8.)))*smoothstep(-.05,.08,disk.y+.04);
  col+=gold*.38*peak((rad-.94)*96.);
  col+=ruby*.35*peak(disk.y*29.)*peak((abs(disk.x)-.8)*5.);
 }else{
  for(int j=0;j<3;j++){
   float id=float(j);float z=(j==2?2.1:3.4);
   vec3 ro=vec3(0,0,z),ray=normalize(vec3(q*.55,-1));
   ro.y+=j==2?.09*cos(k*3.):(j==0?-1.:1.)*2.1;
   float speed=k-.9;
   ro.x+=j==2?-.25*speed:sin(t+id)*.6;
   float a=j==2?.39+speed*.55:-.57+id;
   ro.xy=rot(a)*ro.xy;ray.xy=rot(a)*ray.xy;
   ro.xz=rot(.55*sin(k*3.+id))*ro.xz;ray.xz=rot(.55*sin(k*3.+id))*ray.xz;
   ro.yz=rot(.48*cos(k*3.+id))*ro.yz;ray.yz=rot(.48*cos(k*3.+id))*ray.yz;
   float u=-ro.z/ray.z;
   for(int i=0;i<6;i++){
    vec3 p=ro+ray*u;
    float phase=p.x*4.+t*5.+p.y;
    u-=(p.z-.11*sin(phase))/(ray.z-.11*cos(phase)*(4.*ray.x+ray.y));
   }
   vec3 p=ro+ray*u;
   vec2 xy=p.xy/vec2(1.,-.427)*.5+.5;
   if(u>0.&&all(greaterThan(xy,vec2(0)))&&all(lessThan(xy,vec2(1)))){
    vec3 n=normalize(vec3(-.44*cos(p.x*4.+t*5.+p.y),0,1));
    float ink=texture(note,xy).g;
    col=vec3(ink)*(.4+max(0.,dot(n,normalize(vec3(.8,.3,1.))))*.76);
    col*=j==2?vec3(1.,.98,.92):ruby*.61;
   }
  }
  col+=vec3(.4,.32,.27)*line(length(q-vec2(.75,1.1))-2.,.0003);
 }
 col*=1.-.29*smoothstep(.64,2.1,l);
 col+=vec3(.048)*(hash(gl_FragCoord.xy+floor(t*30.))-.5);
 float alpha=smoothstep(.16,.40,k)*(1.-smoothstep(1.62,1.94,k));
 if(t<2.||t>4.){
  vec4 txt=texture(caption,(uv*vec2(1,-1)+1.)*.5+vec2(0,-.04*(1.-alpha)));
  col=mix(col,txt.rgb,txt.a*alpha);
 }
 col+=vec3(1.,.7,.55)*.85*peak(k*28.);
 frag=vec4(col,1);
}
""")
pr['dial']=0;pr['note']=1;pr['caption']=2
buf=c.buffer(np.float32([[-1,-1],[3,-1],[-1,3]]).tobytes())
vao=c.simple_vertex_array(pr,buf,'p')
fb=c.simple_framebuffer((W,H));fb.use()
def frame(t):
 titles[0 if t<4 else 1 if t<6 else 2].use(2)
 pr['t'].value=t;vao.render();return Image.frombytes('RGB',(W,H),fb.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
if '--check' in sys.argv:
 im=Image.new('RGB',(900,640))
 for i,t in enumerate([.2,.7,1.25,2.3,3.4,4.3,4.97,5.6,6.45,7.5]):im.paste(frame(t).resize((180,320)),(i%5*180,i//5*320))
 im.save(root/'estudo.jpg',quality=95);sys.exit()
sr=48000;x=np.arange(sr*D)/sr;s=np.zeros_like(x);rng=np.random.default_rng(12)
for i in range(16):
 a=i*.5;z=np.maximum(x-a,0);f=[55,41.203,49,36.708][i//4]
 env=np.minimum(1,z*140)*np.exp(-z*4)
 s+=env*(.22*np.sin(2*pi*f*z)+.08*np.sin(2*pi*f*2*z))
 s+=.27*np.sin(2*pi*(52*z+2.6*(1-np.exp(-z*42))))*np.exp(-z*18)
 s+=.035*(z>0)*rng.normal(size=x.size)*np.exp(-z*55)
 if i%2==0:
  s+=.058*np.sin(2*pi*z*f*[8,12,16,12][i//4])*np.exp(-z*3.4)
 if i%4==0:s+=.12*rng.normal(size=x.size)*np.exp(-abs(x-a)*12)
s*=np.minimum(1,(D-x)*8)
with wave.open(str(root/'pulso.wav'),'wb') as w:w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(s)*31500).astype('<i2').tobytes())
p=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','60','-i','-','-i',str(root/'pulso.wav'),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-movflags','+faststart',str(root/'tempo.mp4')],stdin=subprocess.PIPE)
for i in range(D*fps):p.stdin.write(frame(i/fps).tobytes())
p.stdin.close();sys.exit(p.wait())

