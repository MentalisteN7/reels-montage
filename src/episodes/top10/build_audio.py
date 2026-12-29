"""Top 10 : « So Into You » (Tamia, 1998) acceleree x1,1 comme dans le Reel de reference (extraits officiels raccordes, 39 -> 84 s) + machine a ecrire.
Usage : <python avec numpy> src/episodes/top10/build_audio.py"""
import wave,subprocess,numpy as np
D='public/music/top10/';SR=48000;BEAT=7.10/12;V=1.1;HOOK=4*BEAT;DUR=994/30;N=round(DUR*SR)
def L(p): w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768,w.getframerate()
a,sr=L(D+'tamia_39s.wav');b,_=L(D+'tamia_54s.wav')
# alignement a l'echantillon : b dans a (debut attendu vers 15,03 s)
s=b[int(3*sr):int(9*sr)].mean(1);am=a.mean(1);n=1<<21
c=np.fft.irfft(np.fft.rfft(am,n)*np.conj(np.fft.rfft(s,n)),n)[:len(am)-len(s)];off=int(np.argmax(c))-int(3*sr)
j=off+int(8*sr);X=int(.03*sr);u,v=a[j-sr:j+sr],b[j-off-sr:j-off+sr];g=(u*v).sum()/(v*v).sum()
print('decalage %.4f s, correlation %.3f, gain %.2f'%(off/sr,np.corrcoef(u.mean(1),v.mean(1))[0,1],g))
r=np.linspace(0,1,X)[:,None];t=np.concatenate([a[:j],a[j:j+X]*(1-r)+b[j-off:j-off+X]*g*r,b[j-off+X:]*g]);T0=38.97
# moment fort de l'extrait d'Harry = 69,88 s ; meme place 8 mesures plus tot
P=69.88-8*4*BEAT*V;k=int(.002*sr);m=np.abs(t).max(1);i0=int((P-T0)*sr)
e=np.array([m[i:i+k].max() for i in range(i0-int(.06*sr),i0+int(.06*sr),k)]);d=e[3:]/(e[:-3]+.03);P=P-.06+(int(np.argmax(d))+2)*k/sr
print('attaque du n10 a %.3f s du morceau, rapport %.1f'%(P,d.max()))
st=int((P-HOOK*V-T0)*sr);seg=t[st:st+int(DUR*V*sr)+200];print('debut %.2f s, fin %.2f s, dispo jusqu a %.2f'%(T0+st/sr,T0+st/sr+DUR*V,T0+len(t)/sr))
w=wave.open(D+'seg.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(seg,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'seg.wav','-af',f'asetrate={round(sr*V)},aresample={SR}',D+'seg48.wav'],check=True)
mus=L(D+'seg48.wav')[0][:N].copy();mus=np.pad(mus,((0,N-len(mus)),(0,0)));f=int(.7*SR);mus[-f:]*=np.linspace(1,0,f)[:,None]**1.3;mus[:960]*=np.linspace(0,1,960)[:,None]
# machine a ecrire : une frappe par lettre (1 lettre = 2 images), rien sur les espaces
rng=np.random.default_rng(3);tw=np.zeros((N,2));txt='Top 10'+'des restos'+'de l’année'
for q,ch in enumerate(txt):
    if ch==' ': continue
    n=int(.055*SR);x=np.arange(n)/SR;z=rng.standard_normal(n);hp=np.diff(z,prepend=0)
    p=rng.uniform(.92,1.08);y=.9*hp*np.exp(-x/.0025)+.45*np.sin(2*np.pi*1900*p*x)*np.exp(-x/.004)+.5*np.sin(2*np.pi*210*p*x)*np.exp(-x/.012)
    h=int(.022*SR);y[h:]+=.35*np.diff(rng.standard_normal(n-h),prepend=0)*np.exp(-x[:n-h]/.003)   # retour du marteau
    y*=rng.uniform(.8,1)/np.abs(y).max();pan=.42+.16*q/len(txt);i=int(q*2/30*SR);tw[i:i+n,0]+=y*(1-pan);tw[i:i+n,1]+=y*pan
mr=np.sqrt((mus**2).mean());print('niveau musique %.1f dB'%(20*np.log10(mr)))
o=mus*(.16/mr);h=int(HOOK*SR);duck=np.ones(N);duck[:h]=.8;o=o*duck[:,None]+tw*.62
w=wave.open('public/mix/top10_brut.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o*.7,-1,1)*32767).astype('<i2').tobytes());w.close()
