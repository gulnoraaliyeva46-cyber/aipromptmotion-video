import numpy as np, wave
SR=44100;D=23.0;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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
# ---- m04 product sting: 124 BPM, 18 s ----
D2=18.0
BT=lambda k:0.048+0.4838*k
CHs=[(220,277.2,329.6),(185,233.1,277.2),(196,246.9,293.7),(164.8,207.7,246.9)]
add(boom(1.5,0.35),0.0);add(kick(0.9),0.0);add(blip(659,0.4,0.12),0.03)
for k in range(5):add(pad(CHs[0],0.5,0.02),BT(k));add(hat(0.02),BT(k)+0.24,0.25,0.2)
add(riser(1.6,200,1400,0.05),0.8)
add(swoosh(0.35),0.9,0.35,0.4)
add(click(2600,0.35),2.0);add(click(2300,0.35),2.33)
# drop at 2.4
add(kick(1.5),2.4);add(boom(2.0,0.6),2.4)
bass=[55,46.25,49,41.2]
for b in range(int((12.7-2.4)/0.4838)):
    t=2.4+b*0.4838
    if t>12.6:break
    add(kick(1.0),t);add(hat(),t+0.242,0.5,0.25);add(hat(0.02),t+0.121,0.22,-0.3);add(hat(0.02),t+0.363,0.22,0.3)
    if b%2==1:add(clap(),t,0.6)
    bn=bass[(b//4)%4];add(pluck(bn*2,0.4,0.16),t+0.242);add(pluck(bn*2,0.22,0.1),t)
for k in range(6):add(pad(CHs[k%4],1.95,0.024),2.4+k*1.935)
for c in (3.367,5.3,6.233,7.167,8.167,10.033):add(swoosh(0.4),c-0.25,0.7,0.0)
add(click(),3.83,1.3)
for i in range(30):add(click(2400+(i%6)*120,0.1),4.04+i*0.032,1,((i%6)/5-0.5)*0.7)
add(blip(1318.5,0.3,0.12),5.05)
add(boom(1.0,0.4),6.24);add(blip(988,0.25,0.12),6.24)
add(boom(1.0,0.4),8.175);add(blip(1568,0.5,0.1),8.175)
for i in range(3):add(blip(880*2**(i*4/12),0.2,0.1),8.7+i*0.08)
# sell section on black (10.03-12.7)
for t0 in (10.13,10.33,10.53):add(kick(1.1),t0);add(clap(),t0,0.4)
add(pad((110,220,261.6,329.6),2.6,0.03),10.1)
add(riser(0.9,250,1800,0.06),11.8)
# end card
add(swoosh(0.5),12.45,0.8);add(boom(3.0,0.7),12.7);add(kick(1.5),12.7)
p=pad((110,220,277.2,329.6,493.9),5.3,0.03);add(p,12.7,1,0.1);add(p,12.72,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),12.95+i*0.1)
add(blip(1046,0.6,0.08),13.1)
for b in range(8):add(kick(0.45),13.8+b*0.4838);add(hat(),14.04+b*0.4838,0.3)
add(blip(1760,0.6,0.06),13.5);add(swoosh(0.4),17.55,0.5)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.06*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
