import numpy as np, wave
SR=44100;D=15.0;N=int(SR*D);L=np.zeros(N);Rr=np.zeros(N)
rng=np.random.default_rng(1)
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR);n=min(len(sig),N-i)
    if n<=0:return
    L[i:i+n]+=sig[:n]*g*(1-max(pan,0));Rr[i:i+n]+=sig[:n]*g*(1+min(pan,0))
def env(n,a,d):
    t=np.arange(n)/SR;return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def kick(g=1):
    n=int(.45*SR);t=np.arange(n)/SR;f=45+120*np.exp(-t*28);ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)*g+np.tanh(np.sin(ph)*3)*np.exp(-t*30)*0.3
def hat(d=0.04):
    n=int(.12*SR);x=rng.standard_normal(n);x=np.diff(np.concatenate([[0],x]));return x*env(n,0.001,d)*0.35
def clap():
    n=int(.25*SR);x=rng.standard_normal(n);e=np.zeros(n)
    for o in (0,.011,.022):i=int(o*SR);e[i:]+=np.exp(-np.arange(n-i)/SR/0.06)
    return x*e*0.25
def lp(x,a):
    y=np.zeros_like(x);s=0.0;a=np.broadcast_to(np.asarray(a,float),x.shape)
    for i in range(len(x)):s+=a[i]*(x[i]-s);y[i]=s
    return y
def whoosh(dur=0.45,rev=False):
    n=int(dur*SR);x=rng.standard_normal(n);t=np.linspace(0,1,n)
    e=t**2.5 if not rev else (1-t)**2.5
    y=lp(x,0.02+0.25*(t if not rev else 1-t))*e;return y*1.2
def click():
    n=int(.03*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*2400*t)+rng.standard_normal(n)*0.5)*np.exp(-t*300)*0.25
def saw(f,dur):
    t=np.arange(int(dur*SR))/SR;return 2*((t*f)%1)-1
def note(f,dur,g=0.12,a=0.01,d=0.3):
    x=saw(f,dur)+saw(f*1.006,dur);x=lp(x,0.08);return x*env(len(x),a,d)*g
# --- intro: typing clicks + soft pad
for i in range(14):add(click(),0.12+i*0.045,0.8,pan=(i%3-1)*0.3)
pad=sum(np.sin(2*np.pi*f*np.arange(int(1.5*SR))/SR) for f in (220,261.6,329.6))*0.03
pad*=np.minimum(1,np.arange(len(pad))/SR/0.6);add(pad,0)
add(whoosh(0.4),1.1,0.6)
# --- groove 1.5 -> 11.5
bass_notes=[55,55,43.65,49]  # A1 A1 F1 G1 per 2s
for b in range(20):
    t=1.5+b*0.5
    add(kick(),t,0.95)
    add(hat(),t+0.25,0.6,pan=0.25)
    if b%2==1:add(clap(),t,0.7)
    bn=bass_notes[(b//4)%4];add(note(bn*2,0.45,0.16,0.005,0.18),t+0.25)
    add(note(bn*2,0.2,0.1,0.005,0.08),t)
# 16th hats in montage
for k in range(16):add(hat(0.02),9.5+k*0.125,0.35,pan=-0.3 if k%2 else 0.3)
# extra kicks on 1/4-beat cuts
for k in range(8):add(kick(0.6),9.5+k*0.25,0.55)
# scene transition whooshes (peak at cut)
for c in (3.5,5.5,7.5,9.5):add(whoosh(0.35),c-0.35,0.45)
# toggle click / ui
add(click(),6.45,1.2);add(click(),6.15,0.8)
# shape morph blips
for k in range(4):
    n=int(.12*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*(880+k*220)*tt)*np.exp(-tt*30)*0.12,3.5+k*0.5)
# particle explosion shimmer
n=int(.6*SR);tt=np.arange(n)/SR;add(rng.standard_normal(n)*np.exp(-tt*5)*0.15,9.2)
# riser 10.3 -> 11.5
n=int(1.2*SR);tt=np.arange(n)/SR;f=200+1400*(tt/1.2)**2;r=np.sin(2*np.pi*np.cumsum(f)/SR)*0.08*(tt/1.2)**1.5
r+=lp(rng.standard_normal(n),0.05+0.4*tt/1.2)*(tt/1.2)**2*0.6;add(r,10.3)
# impact 11.5
add(kick(1.6),11.5,1.0);n=int(2.5*SR);tt=np.arange(n)/SR
boom=np.sin(2*np.pi*(38+30*np.exp(-tt*8))*tt)*np.exp(-tt*1.5)*0.6;add(boom,11.5)
add(lp(rng.standard_normal(int(1.5*SR)),0.15)*np.exp(-np.arange(int(1.5*SR))/SR*3)*0.5,11.5)
# end pad A minor add9
n=int(3.5*SR);tt=np.arange(n)/SR;e=np.minimum(1,tt/0.3)*np.minimum(1,(3.5-tt)/1.0)
p=sum(np.sin(2*np.pi*f*tt)*g for f,g in ((110,.5),(220,.35),(261.6,.25),(329.6,.25),(493.9,.12),(659.3,.08)))*0.12*e
add(p,11.5,1,pan=0.1);add(p,11.52,0.7,pan=-0.1)
# logo blips
add(click(),11.55+0.75,1.0)
for i,f in enumerate((1318.5,1568,1975.5)):
    n=int(.4*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*f*tt)*np.exp(-tt*6)*0.06,12.2+i*0.12)
for i in range(19):add(click(),11.5+1.45+i*0.04,0.4)
# master
st=np.stack([L,Rr],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fade=int(0.08*SR);st[-fade:]*=np.linspace(1,0,fade)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
print('ok')
