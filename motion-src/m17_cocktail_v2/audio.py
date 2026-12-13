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

# ---- m17 cocktail v2: lounge-house 116 BPM, 22.5 s ----
D2=22.5;BP=60/116
def clink(g=0.25):
    t=tt(1.2);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in ((2637,5),(3951,7),(5274,10),(1760,4)))*g*0.3
def pour(d,g=0.3):
    n=int(d*SR);x=rng.standard_normal(n);s=np.arange(n)/SR;am=0.6+0.4*np.sin(2*np.pi*9*s+np.sin(2*np.pi*2.3*s)*2)
    env=np.minimum(1,s/0.08)*np.minimum(1,(d-s)/0.15);return lp(x,0.06)*am*env*g*3
def plop(f=400,g=0.25):
    t=tt(.18);fr=f*(1+2.5*np.exp(-t*40));return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*25)*g
def icecube(g=0.3):
    return click(3200,g)+click(2100,g*0.6)
add(swoosh(0.5),0.05,0.6);add(clink(0.55),0.55);add(kick(1.2),0.55);add(boom(1.4,0.45),0.55)
add(blip(784,0.3,0.06),0.95);add(blip(1175,0.3,0.06),1.25)
add(riser(0.6,250,1600,0.05),1.6);add(swoosh(0.35),2.0,0.5)
# groove
for b in range(int((14.4-2.2)/BP)):
    t=2.2+b*BP
    add(kick(0.85 if b%2==0 else 0.6),t);add(hat(0.025),t+BP/2,0.32,0.25);add(hat(0.01),t+BP*0.25,0.08,-0.3)
    if b%2==1:add(clap(),t,0.26)
    ch=CH[(b//4)%4];add(pluck(ch[0]/2,0.4,0.13),t);add(pluck(ch[(b%3)],0.25,0.05),t+BP*0.75,1,0.2)
    if b%4==0:add(pad(ch,BP*4,0.012),t)
ING=[2.5,4.8,7.0,9.4]
for t0 in ING:
    add(swoosh(0.3),t0,0.4,0.4);add(click(1500,0.15),t0+0.3);add(pour(1.25,0.22),t0+0.48,1,-0.1);add(plop(380,0.2),t0+0.55)
    for k in range(3):add(blip(988*1.12**k,0.12,0.03),t0+1.75+k*0.06)
add(blip(659,0.3,0.06),8.6);add(blip(988,0.3,0.05),8.75)
for k in range(3):add(icecube(0.35),11.6+k*0.16+0.25,1,(k-1)*0.4);add(plop(250,0.25),11.6+k*0.16+0.3)
add(riser(0.8,200,1800,0.05),13.6)
# stir
add(boom(1.0,0.35),14.4);add(kick(1.0),14.4)
for k in range(12):add(click(4200+(k%2)*400,0.05),14.5+k*0.15,1,np.sin(k)*0.5)
add(pad((110,220,277.2,329.6),2.2,0.02),14.4);add(clink(0.35),15.65);add(blip(1318,0.4,0.05),15.7)
add(swoosh(0.45),16.5,0.7)
add(boom(1.5,0.5),16.6);add(kick(1.3),16.6)
for k in range(30):add(click(2800+(k%4)*200,0.05),17.05+k*0.025,1,(k%3-1)*0.4)
for b in range(4):add(kick(0.7),16.6+b*BP);add(hat(),16.6+b*BP+BP/2,0.3)
add(swoosh(0.4),18.45,0.7)
add(boom(3.0,0.6),18.7);add(kick(1.4),18.7);p=pad((98,196,246.9,293.7,440),3.6,0.03);add(p,18.7,1,0.1);add(p,18.72,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.5,0.08),19.1+i*0.1)
for b in range(6):add(kick(0.4),19.8+b*BP);add(hat(),19.8+b*BP+BP/2,0.3)
N2=int(D2*SR);st=np.stack([L[:N2],R[:N2]],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.4*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
