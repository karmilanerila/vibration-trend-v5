import json,os
I=os.getenv("MAKEFUN_INPUT_DIR")or"/input"
O=os.getenv("MAKEFUN_OUTPUT_DIR")or"/output"
f=os.listdir(I)[0]
T,V=json.load(open(I+"/"+f)).values()
n=sorted(V)[len(V)//2]/3
A=[(o,k)for o,k in zip(T,V)if k>n];n=len(A);o=None
if n<15 or A[-1][0]-A[0][0]<14:L="insufficient_data"
else:
 P=[0];[P.append(P[-1]+k)for o,k in A]
 w=n//4;M,k=max(((P[k+w]-P[k])/(P[k]-P[k-w]),k)for k in range(w,n-max(w,10)))
 if M<1.15:L="no_change"
 else:
  M=P[k+10]-P[k+5];w=P[n]-P[n-5];o=A[k][0]
  if w>1.25*M:L="sustained_rise";o=A[k+5][0]+(P[5]-M)*(A[-1][0]-A[k+5][0])/(w-M)
  elif w<.8*M:L="spike_recovery"
  else:L="step_stable"
M=O+"/"+f[:-3]+".out";open(M,"wb").write(json.dumps({"label":L,"onset_time":o}).encode());os.chmod(M,420)
