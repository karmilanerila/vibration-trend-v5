import os,json
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];T,V=json.load(open(I+'/'+f)).values()
m=sorted(V)[len(V)//2]/3
t,a=zip(*[p for p in zip(T,V)if p[1]>m]);n=len(a)
L='insufficient_data';o=None
if n>=15 and t[-1]-t[0]>=14:
 w=n//4;R=[sum(a[i:i+w])/sum(a[i-w:i])for i in range(w,n-w)];r=max(R);k=R.index(r)+w
 B=sum(a[:5]);E=sum(a[k+5:k+10]);Z=sum(a[-5:]);u=(t[k-1]+t[k])/2
 if r<1.15:L='no_change'
 elif Z<.8*E:L='spike_recovery';o=u
 elif Z>1.25*E:L='sustained_rise';o=t[k+5]-(E-B)*(t[-1]-t[k+5])/(Z-E)
 else:L='step_stable';o=u
p=O+'/'+f[:-2]+'out';open(p,'wb').write(json.dumps({'label':L,'onset_time':o}).encode());os.chmod(p,420)
