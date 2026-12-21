import os
name=os.listdir('/input')[0]
s=open('/input/'+name,'rb').read().strip()
out=[];prev=s[0];n=1
for c in s[1:]:
    if c==prev:n+=1
    else:out.append(bytes((prev,))+str(n).encode());prev=c;n=1
out.append(bytes((prev,))+str(n).encode())
os.makedirs('/output',exist_ok=True)
open('/output/'+name[:-3]+'.out','wb').write(b''.join(out))
