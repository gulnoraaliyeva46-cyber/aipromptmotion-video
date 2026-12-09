import numpy as np, wave
SR=44100;D=31.0;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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
# ---- m05 cocktail: lounge 96 BPM, 30 s ----
D2=30.0;BP=0.625
def pour(d,g=0.25):
    t=tt(d);x=rng.standard_normal(len(t));am=0.6+0.4*np.sin(2*np.pi*(9+3*np.sin(t*3))*t)
    env=np.minimum(1,t/0.08)*np.minimum(1,(d-t)/0.15);return lp(x,0.06)*am*env*g*3
def clink(f=3200,g=0.18):
    t=tt(.6);return (np.sin(2*np.pi*f*t)+0.6*np.sin(2*np.pi*f*2.76*t)+0.3*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*9)*g
def plop(g=0.4):
    t=tt(.25);f=300+900*np.exp(-t*25);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)*g
CHm=[(196,246.9,293.7,370),(164.8,207.7,246.9,329.6),(174.6,220,261.6,329.6),(146.8,185,220,277.2)]
# hook hit
add(kick(1.3),0.0);add(boom(1.6,0.45),0.0);add(blip(1318,0.4,0.12),0.05);add(blip(1046,0.4,0.1),0.35)
add(swoosh(0.4),1.25,0.6)
add(plop(0.5),1.9);add(clink(1800,0.12),2.0)
# groove from 1.9 to 25.6
nb=int((25.6-1.9)/BP)
for b in range(nb):
    t=1.9+b*BP
    add(kick(0.75 if b%2==0 else 0.45),t);add(hat(0.03),t+BP/2,0.4,0.25);add(hat(0.015),t+BP*0.75,0.18,-0.3)
    if b%2==1:add(clap(),t,0.45)
    bn=[49,41.2,43.65,36.7][(b//4)%4];add(pluck(bn*2,0.5,0.14),t);add(pluck(bn*3,0.25,0.06),t+BP*0.75)
for k in range(int((25.6-1.9)/(4*BP))+1):add(pad(CHm[k%4],4*BP,0.018),1.9+k*4*BP)
# ice
for i,d in enumerate((0.0,0.25,0.5)):add(clink(2600+i*500,0.22),2.68+d);add(plop(0.25),2.7+d)
for c in (1.9,5.3,8.7,12.3,16.1,19.3):add(swoosh(0.3),c-0.1,0.35,0.5)
for (a,b) in ((5.6,7.4),(9.0,10.9),(12.6,14.3)):add(pour(b-a,0.22),a);add(clink(2100,0.06),b+0.05)
# like pill
add(blip(988,0.2,0.12),14.6);add(blip(1318,0.3,0.1),14.75)
# pinch + giggles
for i in range(24):add(click(3000+(i%5)*300,0.08),16.4+i*0.05,1,((i%5)/4-0.5))
for k in range(5):add(blip(700+k*120,0.12,0.09),17.3+k*0.18);add(blip(900+k*120,0.1,0.07),17.36+k*0.18)
# garnish
add(plop(0.5),19.75);add(clink(3400,0.14),19.8);add(swoosh(0.3),20.0,0.4);add(clink(2900,0.1),20.3)
# stir
for i in range(10):add(clink(2500+(i%2)*400,0.09),21.65+i*0.18)
add(riser(1.6,200,1200,0.04),21.8)
# done
add(kick(1.2),23.5);for_=[add(blip(f,0.8,0.09),23.5+i*0.07) for i,f in enumerate((1046.5,1318.5,1568,2093))]
add(pad((130.8,261.6,329.6,392),2.0,0.025),23.5)
# endcard
add(swoosh(0.5),25.35,0.8);add(boom(3.0,0.65),25.6);add(kick(1.5),25.6)
p=pad((98,196,246.9,293.7,440),4.4,0.03);add(p,25.6,1,0.1);add(p,25.62,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),26.3+i*0.1)
for b in range(6):add(kick(0.4),27.0+b*BP);add(hat(),27.3+b*BP,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.3*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
