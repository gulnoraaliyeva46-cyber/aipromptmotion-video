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
# intro 0-5: light pulse
for b in range(10):
    t=b*0.5;add(kick(0.45),t);add(hat(),t+0.25,0.3,0.2)
for k in range(3):add(pad(CH[k%4],2.0,0.03),k*2.0-0.0 if k else 0.0)
add(pad(CH[3],1.0,0.03),4.0)
add(kick(1.2),0.0);add(blip(880,0.3,0.15),0.0)
add(riser(0.5,300,900,0.05),0.5);add(blip(1318,0.18,0.14),1.0);add(swoosh(0.3),1.0,0.5);add(blip(1046,0.2,0.1),1.35)
add(click(),2.08,1.4)
for i in range(6):add(click(1400+i*90,0.25),2.12+i*0.045,1,(i%3-1)*0.4)
add(swoosh(0.25),2.45,0.6);add(blip(1568,0.3,0.1),2.5)
add(blip(784,0.15,0.12),2.75)
for d in range(4):add(blip(523.25*2**(d*4/12),0.14,0.1),3.15+d*0.09,1,(d%2-0.5)*0.6)
add(swoosh(0.35),3.75,0.6)
add(click(),4.45,1.4);add(riser(0.5,150,2000,0.07),4.5);add(swoosh(0.5),4.5,0.8)
# drop 5.0 - 16.0
bass=[55,43.65,49,41.2]
for b in range(22):
    t=5.0+b*0.5
    add(kick(1.0),t);add(hat(),t+0.25,0.55,0.25);add(hat(0.02),t+0.125,0.25,-0.3);add(hat(0.02),t+0.375,0.25,0.3)
    if b%2==1:add(clap(),t,0.7)
    bn=bass[(b//4)%4];add(pluck(bn*2,0.4,0.17),t+0.25);add(pluck(bn*2,0.22,0.11),t)
for k in range(6):add(pad(CH[k%4],2.0,0.028),5.0+k*2.0)
add(boom(2.0,0.5),5.0);add(kick(1.4),5.0)
add(blip(1046,0.2,0.12),5.15);add(click(),5.6,1.4)
add(riser(1.2,250,700,0.035),6.0)
for i in range(5):add(kick(0.5),7.25+i*0.24);add(blip(660+i*110,0.12,0.12),7.25+i*0.24)
add(swoosh(0.4),8.5,0.7);add(swoosh(0.4),9.0,0.6)
for i,f in enumerate((1318.5,1760)):add(blip(f,0.35,0.12),9.55+i*0.08)
for i,f in enumerate((987.8,1318.5)):add(blip(f,0.35,0.12),10.15+i*0.08)
add(swoosh(0.45),11.0,0.6);add(blip(392,0.2,0.18),11.9);add(swoosh(0.4),11.9,0.6)
for i in range(30):add(click(2400+(i%6)*120,0.12),12.8+i*0.018,1,((i%6)/5-0.5)*0.8)
add(blip(1568,0.4,0.12),13.35)
add(swoosh(0.35),13.5,0.6)
for t0 in (13.75,14.3,15.0):add(blip(880,0.15,0.12),t0)
add(riser(0.55,300,1200,0.04),14.4)
for i,f in enumerate((1046.5,1318.5,1568)):add(blip(f,0.45,0.11),15.5+i*0.07)
# flood + breakdown
add(riser(0.3,200,800,0.06),15.7);add(boom(2.5,0.7),16.0);add(kick(1.5),16.0)
for t0 in (16.4,16.55,16.7):add(kick(0.9),t0);add(clap(),t0,0.5)
add(pad(CH[0],3.0,0.035),16.0)
add(kick(1.0),17.55);add(blip(784,0.3,0.14),17.55)
for b in range(3):add(kick(0.6),17.75+b*0.5);add(hat(),18.0+b*0.5,0.4)
add(swoosh(0.4),19.05,0.6)
add(boom(3.0,0.6),19.35);add(kick(1.5),19.35)
p=pad((110,220,261.6,329.6,493.9),3.6,0.035);add(p,19.35,1,0.1);add(p,19.37,0.7,-0.1)
for i,f in enumerate((1318.5,1568,1975.5)):add(blip(f,0.4,0.07),20.0+i*0.1)
st=np.stack([L,R],1);st=np.tanh(st*1.4)/np.tanh(1.4);st/=np.abs(st).max()/0.89
fd=int(0.1*SR);st[-fd:]*=np.linspace(1,0,fd)[:,None]
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('ok')
