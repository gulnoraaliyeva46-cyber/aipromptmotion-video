import numpy as np, wave
SR=44100;D=21.0;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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

def boom(d=2.5,g=0.6):
    t=tt(d);return np.sin(2*np.pi*(38+30*np.exp(-t*8))*t)*np.exp(-t*1.5)*g
def pad(ch,d,g=0.03):
    t=tt(d);return sum(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*f*2.003*t) for f in ch)*np.minimum(1,t/0.25)*np.minimum(1,(d-t)/0.5)*g
def riser(d,f0=200,f1=1600,g=0.06):
    t=tt(d);f=f0+(f1-f0)*(t/d)**2;return np.sin(2*np.pi*np.cumsum(f)/SR)*g*(t/d)**1.5+lp(rng.standard_normal(len(t)),0.08)*(t/d)**2*0.5
CH=[(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,207.7,246.9)]

# ---- m08 minimal promo: 120 BPM, 20 s, restrained ----
D2=20.0;BP=0.5
for i,s in enumerate((0,0.5,1.0,1.5)):add(kick(0.9),s);add(blip([523,659,784,1046][i],0.25,0.07),s+0.02)
for i in range(22):add(click(2400+(i%3)*200,0.06),2.45+i*0.034)
add(click(1500,0.25),3.75);add(riser(0.8,120,900,0.035),3.1)
add(boom(1.8,0.55),4.0);add(kick(1.3),4.0)
nb=int((16.0-4.0)/BP)
for b in range(nb):
    t=4.0+b*BP
    add(kick(0.8 if b%2==0 else 0.5),t);add(hat(0.025),t+BP/2,0.35,0.2)
    if b%4==2:add(clap(),t,0.35)
    bn=[41.2,41.2,49,36.7][(b//4)%4];add(pluck(bn*2,0.45,0.12),t)
for k in range(int((16.0-4.0)/(4*BP))+1):add(pad(CH[k%4],4*BP,0.02),4.0+k*4*BP)
for i in range(12):add(blip(1200+i*40,0.05,0.03),4.0+i*0.025,1,(i%4)/3-0.5)
add(swoosh(0.9),4.35,0.25);add(blip(1568,0.3,0.08),5.3);add(blip(2093,0.3,0.06),5.38)
add(swoosh(0.45),9.2,0.7);add(blip(988,0.2,0.07),8.2)
add(blip(1318,0.2,0.06),11.15)
for i in range(3):add(kick(1.1),12.2+i*0.633)
add(swoosh(0.4),13.85,0.5)
add(boom(3.0,0.55),16.0);p=pad((98,196,246.9,293.7,440),4.0,0.03);add(p,16.0,1,0.1);add(p,16.02,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.07),16.6+i*0.1)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.3)/np.tanh(1.3);st/=np.abs(st).max()/0.89
fd=int(0.6*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
