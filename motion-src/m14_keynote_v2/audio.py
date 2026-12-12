import numpy as np, wave
SR=44100;D=22.5;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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

# ---- m14 keynote v2: 120 BPM, 22 s ----
D2=22.0;BP=0.5
add(kick(1.4),0.0);add(boom(1.2,0.45),0.0);add(blip(988,0.2,0.08),0.12);add(blip(1318,0.25,0.07),0.28)
for b in range(int(22.0/BP)):
    t=b*BP
    if t<0.5 or 15.1<=t<15.7 or t>=18.4: continue
    soft=0.6 if t>15.7 else 1.0
    add(kick((0.85 if b%2==0 else 0.55)*soft),t);add(hat(0.03),t+BP/2,0.4*soft,0.25);add(hat(0.012),t+BP*0.25,0.12,-0.3);add(hat(0.012),t+BP*0.75,0.12,0.3)
    if b%2==1 and t<15.1:add(clap(),t,0.38)
    if t<15.1 or t>15.7:
        bn=[55,55,43.65,49][(b//8)%4];add(pluck(bn*2,0.32,0.14*soft),t);add(pluck(bn*4,0.18,0.04),t+BP*0.5)
for k in range(7):add(pad(CH[k%4],2.0,0.012),1.0+k*2.0)
for a in (2.68,4.85,6.95,7.3,8.76):add(click(2400,0.28),a);add(click(1700,0.16),a+0.1)
add(riser(0.45,300,1600,0.04),1.45);add(swoosh(0.25),1.9,0.5)
add(swoosh(0.3),2.2,0.4,0.3);add(blip(784,0.3,0.08),2.35)
for k in range(6):add(click(1500+k*120,0.14),2.82+k*0.035,1,(k%3-1)*0.4)   # iris blades close
for k in range(6):add(click(1900+k*150,0.12),3.13+k*0.04,1,(k%3-1)*0.4)    # open
add(swoosh(0.3),3.45,0.4)
for k in range(9):add(swoosh(0.12),3.95+[0,0.06,0.12,0.18,0.27,0.33,0.39,0.45,0.5][k],0.25,(k%3-1)*0.5)
add(riser(0.55,200,2000,0.05),4.95)
add(boom(3.0,0.65),5.5);add(kick(1.5),5.5);p=pad((98,196,246.9,293.7,440),3.0,0.03);add(p,5.5,1,0.1)
for i in range(5):add(blip(1046.5*(1.12**i),0.2,0.06),5.58+i*0.07)
add(swoosh(0.35),6.0,0.5);add(swoosh(0.3),6.5,0.5,-0.3)
add(riser(1.0,220,880,0.05),7.3)
add(swoosh(0.4),8.35,0.5)
for i,f in enumerate((1318.5,1760,2093)):add(blip(f,0.45,0.08),8.78+i*0.08)
add(swoosh(0.4),9.5,0.6);add(swoosh(0.4),9.98,0.5,0.3)
add(blip(659,0.15,0.06),10.55);add(blip(988,0.3,0.08),11.0);add(blip(1318,0.4,0.08),11.1)
add(swoosh(0.4),11.5,0.5)
for i,f in enumerate((1046.5,1318.5,1568)):add(blip(f,0.4,0.09),11.95+i*0.07)
for k in range(14):add(click(3000,0.05),12.8+k*0.05)
add(swoosh(0.5),13.65,0.6,0.4)
for k in range(12):add(click(2600+(k%3)*200,0.07),14.45+k*0.045)
add(blip(1975,0.5,0.08),15.0)
add(boom(1.5,0.5),15.1);add(swoosh(0.4),15.05,0.7)
for i in range(4):add(kick(0.9),15.72+i*0.12);add(boom(0.5,0.2),15.72+i*0.12)
add(riser(0.5,300,2200,0.05),17.95);add(swoosh(0.3),18.2,0.5)
add(boom(3.0,0.6),18.75);add(kick(1.4),18.75);p=pad((98,196,246.9,293.7,440),3.2,0.03);add(p,18.75,1,0.1);add(p,18.77,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),19.2+i*0.1)
for b in range(5):add(kick(0.4),19.75+b*BP);add(hat(),20.0+b*BP,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.4*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
