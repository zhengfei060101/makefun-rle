import os
name = os.listdir('/input')[0]
s = open('/input/' + name, 'rb').read().strip()
NUM = [str(i).encode() for i in range(10000)]
out = []
ap = out.append
prev = s[0]
n = 1
for c in s[1:]:
    if c == prev:
        n += 1
    else:
        ap(bytes((prev,)) + (NUM[n] if n < 10000 else str(n).encode()))
        prev = c
        n = 1
ap(bytes((prev,)) + (NUM[n] if n < 10000 else str(n).encode()))
os.makedirs('/output', exist_ok=True)
open('/output/' + name[:-3] + '.out', 'wb').write(b''.join(out))
