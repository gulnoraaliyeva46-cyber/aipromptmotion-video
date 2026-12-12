import numpy as np, wave
SR=44100;D=22.0;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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

# ---- m13 ui morph v2: 120 BPM, 21 s ----
D2=21.0;BP=0.5
add(kick(1.4),0.0);add(boom(1.2,0.45),0.0);add(blip(988,0.2,0.08),0.15);add(blip(1318,0.25,0.07),0.3)
for b in range(int(15.0/BP)):
    t=b*BP
    if t<0.9: continue
    add(kick(0.85 if b%2==0 else 0.55),t);add(hat(0.03),t+BP/2,0.4,0.25);add(hat(0.012),t+BP*0.25,0.12,-0.3);add(hat(0.012),t+BP*0.75,0.12,0.3)
    if b%2==1:add(clap(),t,0.38)
    bn=[55,55,43.65,49][(b//8)%4];add(pluck(bn*2,0.32,0.14),t);add(pluck(bn*4,0.18,0.04),t+BP*0.5)
for k in range(8):add(pad(CH[k%4],2.0,0.012),1.0+k*2.0)
for a,b in [(0.88,1.0),(3.82,3.92),(4.62,5.35),(5.82,6.45),(6.92,7.02),(8.05,8.13),(8.55,8.63),(14.85,14.95)]:
    add(click(2400,0.28),a);add(click(1700,0.16),b)
for s in (1.05,2.5,3.5,5.5,6.75,7.75,9.25,11.0,13.25,14.5,15.15):add(swoosh(0.22),s-0.1,0.4,0.3)
for k in range(9):add(click(3200,0.05),1.15+k*0.1)          # loader ticks
for i,f in enumerate((1046.5,1318.5,1568)):add(blip(f,0.4,0.09),2.0+i*0.07)   # check chime
add(blip(784,0.3,0.08),2.55)
for k in range(14):add(click(2000+(k%3)*300,0.04),4.65+k*0.05)   # scrub
add(riser(0.65,300,1800,0.04),5.82)
add(boom(0.6,0.25),6.45);add(blip(1568,0.25,0.07),7.0);add(kick(1.0),7.0)
add(blip(1174,0.15,0.07),8.1);add(blip(1318,0.15,0.07),8.6)
add(riser(1.0,200,1500,0.04),9.35);add(blip(1975,0.35,0.07),10.3)
for k in range(11):add(click(2800+(k%4)*150,0.12),11.35+k*0.085,1,(k%3-1)*0.3)
add(click(1800,0.3),12.9);add(kick(0.8),12.9)
for i,f in enumerate((1318.5,1760,2093)):add(blip(f,0.45,0.08),13.3+i*0.09)
add(swoosh(0.5),15.1,0.6);for_=None
for i in range(4):add(kick(0.9),15.15+i*0.09)
add(riser(1.4,200,2000,0.05),15.5)
add(swoosh(0.5),16.6,0.8);add(boom(3.0,0.65),16.85);add(kick(1.5),16.85)
p=pad((98,196,246.9,293.7,440),4.1,0.03);add(p,16.85,1,0.1);add(p,16.87,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),17.55+i*0.1)
for b in range(6):add(kick(0.4),18.25+b*BP);add(hat(),18.5+b*BP,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.4*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
