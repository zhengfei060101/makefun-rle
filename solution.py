import sys
s=sys.stdin.buffer.read().strip()
if s:
    out=[]
    prev=s[0];n=1
    for c in s[1:]:
        if c==prev:n+=1
        else:out.append(bytes((prev,))+str(n).encode());prev=c;n=1
    out.append(bytes((prev,))+str(n).encode())
    sys.stdout.buffer.write(b''.join(out))
