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

# ---- m16 product sting v2 (dark): 124 BPM, 16 s ----
D2=16.0;BP=60/124
add(kick(1.2),0.0);add(boom(1.2,0.4),0.0);add(blip(659,0.25,0.07),0.05);add(blip(988,0.3,0.06),0.22)
for k in range(4):add(hat(0.02),0.1+k*BP,0.25)
add(pad(CH[0],2.4,0.016),0.0)
add(swoosh(0.3),0.9,0.35);add(click(2600,0.3),2.3);add(click(1800,0.16),2.38)
add(swoosh(0.3),2.12,0.6)
# drop at the 2.4 cut
for b in range(int(D2/BP)):
    t=2.4+b*BP
    if t>=10.15: break
    add(kick(0.9 if b%2==0 else 0.65),t);add(hat(0.03),t+BP/2,0.38,0.25);add(hat(0.012),t+BP*0.25,0.1,-0.3);add(hat(0.012),t+BP*0.75,0.1,0.3)
    if b%2==1:add(clap(),t,0.34)
    bn=[55,55,43.65,49][(b//8)%4];add(pluck(bn*2,0.3,0.14),t);add(pluck(bn*4,0.16,0.045),t+BP*0.5)
add(boom(1.2,0.5),2.4)
for k in range(4):add(swoosh(0.15),2.42+k*0.1,0.25,(k%2-0.5))
add(swoosh(0.35),3.2,0.6);add(click(2600,0.3),3.85);add(swoosh(0.25),3.9,0.35,0.3)
for k in range(30):add(click(3000+(k%3)*180,0.06),4.1+k*0.03,1,(k%3-1)*0.3)
add(riser(0.5,300,1800,0.05),4.85);add(swoosh(0.45),5.1,0.8)
add(blip(1318,0.3,0.06),5.85)
add(swoosh(0.4),6.1,0.6);add(kick(1.0),6.3);add(blip(988,0.25,0.06),6.4)
add(swoosh(0.35),7.0,0.6);add(boom(0.8,0.35),7.2);for_i=[add(blip(1318.5*(1.12**i),0.2,0.05),7.35+i*0.07) for i in range(4)]
add(swoosh(0.4),8.05,0.7);add(boom(2.0,0.5),8.3);add(kick(1.3),8.3);p=pad((98,196,246.9,293.7,440),2.0,0.025);add(p,8.3,1,0.1)
add(blip(784,0.4,0.07),8.7);add(blip(1175,0.5,0.06),8.85)
add(riser(0.5,300,2200,0.05),9.8);add(swoosh(0.4),10.0,0.8)
add(boom(2.2,0.55),10.2);add(kick(1.4),10.2);add(pad((110,220,277.2,329.6),1.8,0.03),10.2)
add(swoosh(0.3),11.75,0.5)
add(boom(3.0,0.6),11.95);add(kick(1.4),11.95);p=pad((98,196,246.9,293.7,440),3.2,0.03);add(p,11.95,1,0.1);add(p,11.97,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),12.4+i*0.1)
for b in range(6):add(kick(0.4),13.0+b*BP);add(hat(),13.0+b*BP+BP/2,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.4*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
