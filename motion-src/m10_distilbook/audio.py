import numpy as np, wave
SR=44100;D=37.0;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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

# ---- m10 distilbook: 128 BPM, 36 s ----
D2=36.0;BP=60/128
# hook: paper slam + punches
for i in range(9):add(lp(rng.standard_normal(int(0.08*SR)),0.3)*0.5,0.0+i*0.035,0.6,(i%3-1)*0.3)
add(kick(1.5),0.32);add(boom(1.6,0.6),0.32);add(clap(),0.15,0.5);add(kick(1.3),0.65);add(blip(988,0.3,0.1),0.7);add(blip(1318,0.3,0.08),0.85)
add(riser(0.9,200,1800,0.05),1.3)
cuts=[2.2,6.2,10.0,14.0,16.4,20.6,24.2]
for c in cuts:add(swoosh(0.35),c-0.2,0.6,0.3);add(kick(1.2),c)
t=2.2;b=0
while t<28.8:
    if not (14.0<=t<16.4):
        add(kick(0.8 if b%2==0 else 0.5),t);add(hat(0.03),t+BP/2,0.42,0.25);add(hat(0.012),t+BP*0.25,0.13,-0.3);add(hat(0.012),t+BP*0.75,0.13,0.3)
        if b%2==1:add(clap(),t,0.42)
        bn=[55,55,49,41.2][(b//8)%4];add(pluck(bn*2,0.3,0.15),t);add(pluck(bn*4,0.18,0.05),t+BP*0.5)
    t+=BP;b+=1
for k in range(int(26.6/(8*BP))+1):add(pad(CH[k%4],8*BP,0.015),2.2+k*8*BP)
# pages: paper flicks + drops
for i in range(5):add(lp(rng.standard_normal(int(0.06*SR)),0.4)*0.35,2.2+i*0.05,1,(i-2)*0.3)
for i in range(5):add(blip(700+i*90,0.12,0.06),2.8+i*0.15)
for i in range(6):add(blip(1500-i*60,0.18,0.07),3.8+i*0.28+0.5)
for i in range(5):add(blip(523*(1+i*0.12),0.2,0.07),4.2+i*0.28)
# script: typing clicks + ticks
for i in range(5):
    t0=6.2+0.35+i*0.55
    for j in range(10):add(click(2600+(j%3)*300,0.07),t0+j*0.045,1,(j%5)/4-0.5)
    add(blip(1318,0.18,0.08),t0+0.5)
# styles: tile pops
for r in range(9):add(click(1800+r*120,0.12),10.2+r*0.06)
add(swoosh(0.4),12.3,0.5);add(blip(880,0.3,0.08),12.4)
# like
add(kick(1.3),14.0);add(boom(1.2,0.4),14.0)
for i in range(6):add(blip(660+i*110,0.15,0.08),14.1+i*0.08)
add(pad((130.8,164.8,196,261.6),2.4,0.03),14.0)
# languages: shimmer
for i in range(21):add(blip(800+(i*137)%900,0.12,0.045),16.6+i*0.04,1,((i%5)/4-0.5))
# format morphs
add(swoosh(0.5),21.4,0.6);add(swoosh(0.5),22.8,0.6,-0.3);add(swoosh(0.4),23.5,0.6,0.3)
add(blip(1568,0.3,0.08),21.6)
# statement
add(boom(1.8,0.5),24.2);add(kick(1.3),24.8);add(blip(988,0.35,0.09),24.85)
for i in range(4):add(kick(0.9),26.5+i*0.1)
add(riser(1.6,200,2200,0.06),27.3)
# end
add(swoosh(0.5),28.8,0.8);add(boom(3.0,0.65),29.0);add(kick(1.5),29.0)
p=pad((98,196,246.9,293.7,440),5.0,0.03);add(p,29.0,1,0.1);add(p,29.02,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),29.7+i*0.1)
for b in range(12):add(kick(0.4),30.4+b*BP);add(hat(),30.6+b*BP,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.5*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
