import numpy as np, wave
SR=44100;D=24.0;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(3)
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

# ---- m11 showreel v3: telefon -> kino, 109 BPM, 23.2 s ----
D2=23.2;BP=0.55;S0=2.0;SD=2.2;BA=15.2;STM=17.6;ENDT=19.2
# hook: phone-ish shaky ticks, then hit on KINO
for i in range(8):add(click(1800+(i%3)*400,0.08),0.05+i*0.06,1,(i%3-1)*0.3)
add(kick(1.3),0.05);add(swoosh(0.3),0.4,0.5);add(kick(1.4),0.6);add(boom(1.4,0.5),0.6);add(blip(784,0.3,0.08),0.95);add(blip(1046,0.35,0.07),1.1)
add(riser(0.8,250,1600,0.05),1.2)
for i in range(6):
    s=S0+i*SD;add(swoosh(0.25),s-0.15,0.5,0.3);add(clap(),s,0.35)
nb=int((BA-S0)/BP)
for b in range(nb):
    t=S0+b*BP
    add(kick(0.9 if b%2==0 else 0.6),t);add(hat(0.03),t+BP/2,0.4,0.25);add(hat(0.012),t+BP*0.25,0.12,-0.3);add(hat(0.012),t+BP*0.75,0.12,0.3)
    if b%2==1:add(clap(),t,0.45)
    bn=[49,49,41.2,55][(b//4)%4];add(pluck(bn*2,0.4,0.16),t);add(pluck(bn*4,0.2,0.05),t+BP*0.5)
for k in range(6):add(pad(CH[k%4],SD,0.016),S0+k*SD)
# step accents
add(blip(1318,0.2,0.08),S0+0.85);add(blip(1760,0.25,0.07),S0+0.95)           # LOCK
add(boom(1.6,0.45),S0+SD+0.3)                                                   # letterbox
add(riser(0.8,300,900,0.03),S0+2*SD+0.1)                                        # grade sweep
s3=S0+3*SD;add(riser(0.5,900,120,0.05),s3);add(boom(1.0,0.3),s3+0.5);add(riser(0.3,200,2400,0.06),s3+1.1);add(kick(1.3),s3+1.4);add(swoosh(0.4),s3+1.35,0.7)
for i in range(3):add(blip([880,1046,1318][i],0.18,0.1),S0+4*SD+i*0.62);add(click(2600,0.2),S0+4*SD+i*0.62)
add(pad((196,246.9,293.7,392),SD,0.03),S0+5*SD)
# before/after + statement + end
add(swoosh(0.5),BA,0.7);add(kick(1.2),BA)
for b in range(4):add(kick(0.6),BA+b*BP);add(hat(),BA+b*BP+BP/2,0.3)
add(blip(659,0.3,0.08),BA+0.6);add(blip(523,0.4,0.08),BA+0.8)
for i in range(4):add(kick(0.9),STM+i*0.1)
add(riser(1.2,200,2000,0.05),STM+0.4)
add(swoosh(0.5),ENDT-0.25,0.8);add(boom(3.0,0.65),ENDT);add(kick(1.5),ENDT)
p=pad((98,196,246.9,293.7,440),3.8,0.03);add(p,ENDT,1,0.1);add(p,ENDT+0.02,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),ENDT+0.7+i*0.1)
for b in range(5):add(kick(0.4),ENDT+1.4+b*BP);add(hat(),ENDT+1.4+b*BP+BP/2,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.3*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
