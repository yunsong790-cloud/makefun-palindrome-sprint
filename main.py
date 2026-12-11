import os


def pal(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    total = 1
    s = str(n)
    L = len(s)
    for l in range(1, L):
        total += 9 * (10 ** ((l - 1) // 2))
    hl = (L + 1) // 2
    h = int(s[:hl])
    total += h - 10 ** (hl - 1)
    hs = s[:hl]
    p = hs + hs[:-1][::-1] if L % 2 else hs + hs[::-1]
    if int(p) <= n:
        total += 1
    return total


d = '/input'
f = os.listdir(d)[0]
with open(os.path.join(d, f), encoding='utf-8') as fh:
    vals = [int(x) for x in fh.read().split()]
out = ''.join(str(pal(v)) + '\n' for v in vals)
os.makedirs('/output', exist_ok=True)
with open(os.path.join('/output', f[:-3] + '.out'), 'w', encoding='utf-8') as fh:
    fh.write(out)
