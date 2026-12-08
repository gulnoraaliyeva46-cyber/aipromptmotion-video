import numpy as np, wave
SR=44100;D=23.5;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(2)
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR);n=min(len(sig),N-i)
    if n<=0 or i<0:return
    L[i:i+n]+=sig[:n]*g*(1-max(pan,0));R[i:i+n]+=sig[:n]*g*(1+min(pan,0))
tt=lambda d:np.arange(int(d*SR))/SR
def lp(x,a):
    if np.isscalar(a):
        from scipy.signal import lfilter
        return lfilter([a],[1,a-1],x)
    y=np.zeros_like(x);s=0.0
    for i in range(len(x)):s+=a[i]*(x[i]-s);y[i]=s
    return y
def kick(g=1):
    t=tt(.45);f=45+120*np.exp(-t*28);ph=2*np.pi*np.cumsum(f)/SR;return (np.sin(ph)*np.exp(-t*7)+np.tanh(np.sin(ph)*3)*np.exp(-t*30)*0.3)*g
def hat(d=0.035):
    n=int(.1*SR);x=np.diff(np.concatenate([[0],rng.standard_normal(n)]));return x*np.exp(-np.arange(n)/SR/d)*0.3
def clap():
    n=int(.25*SR);x=rng.standard_normal(n);e=np.zeros(n)
    for o in (0,.011,.022):i=int(o*SR);e[i:]+=np.exp(-np.arange(n-i)/SR/0.06)
    return lp(x,0.5)*e*0.25
def click(f=2600,g=0.3):
    t=tt(.035);return (np.sin(2*np.pi*f*t)+rng.standard_normal(len(t))*0.4)*np.exp(-t*260)*g
def blip(f,d=0.12,g=0.12):
    t=tt(d);return np.sin(2*np.pi*f*t)*np.exp(-t*28)*g
def swoosh(d=0.3):
    n=int(d*SR);x=rng.standard_normal(n);s=np.linspace(0,1,n);return lp(x,0.03+0.3*s)*(np.sin(np.pi*s)**2)*0.9
def pluck(f,d=0.35,g=0.1):
    t=tt(d);x=(2*((t*f)%1)-1)+(2*((t*f*1.005)%1)-1);return lp(x,0.12)*np.exp(-t*9)*g
# groove 2.0 -> 20.25 @120bpm
bassline=[55,55,65.4,49]
for b in range(int((20.25-2.0)/0.5)):
    t=2.0+b*0.5
    add(kick(0.9),t);add(hat(),t+0.25,0.55,0.25)
    if b%2==1:add(clap(),t,0.65)
    bn=bassline[(b//4)%4];add(pluck(bn*2,0.4,0.16),t+0.25);add(pluck(bn*2,0.2,0.1),t)
    if 12<=t<16:add(hat(0.02),t+0.125,0.3,-0.3);add(hat(0.02),t+0.375,0.3,0.3)
# chords pad
for k,ch in enumerate([(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(220,277.2,329.6)]):
    for rep in range(3):
        t0=2.0+(k+4*rep)*2.0
        if t0>=20.25:break
        t=tt(2.0);p=sum(np.sin(2*np.pi*f*t) for f in ch)*np.minimum(1,t/0.2)*np.minimum(1,(2-t)/0.4)*0.025;add(p,t0,1,0.1)
# hook
for i in range(5):add(click(1800,0.2),0.05+i*0.05)
add(swoosh(0.25),0.35,0.8);add(kick(1.2),0.62);add(blip(660,0.3,0.2),0.62)
add(swoosh(0.4),1.65,0.7)
# state morphs
for i,t in enumerate([2.0,3.0,4.0,4.75,5.75,8.0,9.75,11.0,12.5,14.25,15.75,16.75,19.0]):add(blip(523.25*2**((i%5)/12*2),0.14,0.1),t,1,(i%3-1)*0.3);add(swoosh(0.22),t-0.2,0.35)
for c in (2.8,6.0,11.0,11.5,12.0):add(click(),c,1.4)
add(click(1500,0.5),10.25);add(blip(1046,0.2,0.15),10.27)
add(blip(1318,0.3,0.12),4.05);add(blip(1760,0.3,0.1),4.15)
# scrub & volume drags: rising tone
for a,b,f0,f1 in ((6.6,7.6,300,700),(8.45,9.4,200,900)):
    t=tt(b-a);f=f0+(f1-f0)*t/(b-a);add(np.sin(2*np.pi*np.cumsum(f)/SR)*0.03*np.minimum(1,t/0.1),a)
# typing
q=len('montaj: subtitr + musiqa qöş')
for i in range(q):add(click(3000+rng.integers(-400,400),0.12),14.5+i*0.032,1,rng.uniform(-.3,.3))
add(click(900,0.5),15.5);add(kick(0.6),15.5)
for i,f in enumerate((1046.5,1318.5,1568)):add(blip(f,0.4,0.1),15.8+i*0.07)
# CTA impact
add(kick(1.3),16.75);add(lp(rng.standard_normal(int(1.2*SR)),0.12)*np.exp(-tt(1.2)*3)*0.4,16.75)
add(kick(1.1),19.0);add(clap(),19.0,0.9)
# logo
t=tt(3.2);boom=np.sin(2*np.pi*(38+30*np.exp(-t*8))*t)*np.exp(-t*1.4)*0.6;add(boom,20.25);add(kick(1.5),20.25)
p=sum(np.sin(2*np.pi*f*t)*g for f,g in ((110,.5),(220,.35),(261.6,.25),(329.6,.25),(493.9,.12)))*0.11*np.minimum(1,t/0.3)*np.minimum(1,(3.2-t)/1.0)
add(p,20.25,1,0.1);add(p,20.27,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.4,0.07),20.9+i*0.1)
st=np.stack([L,R],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.1*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
