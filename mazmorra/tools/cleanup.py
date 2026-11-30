# Quita motas sueltas: cada cubito toma el color que más se repite entre él y sus vecinos.
# Los colores protegidos (ojos, brillos) no se tocan. Uso: cleanup.py entrada.json salida.json PASADAS [protegidos=5,6]
import sys, json, numpy as np
d = json.load(open(sys.argv[1])); W, H, D = d['W'], d['H'], d['D']
passes = int(sys.argv[3]); keep = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else []
g = []; [g.extend([v] * n) for v, n in zip(d['rle'][0::2], d['rle'][1::2])]
g = np.array(g).reshape(D, H, W)
K = len(d['pal'])
for _ in range(passes):
    cnt = np.zeros((K + 1,) + g.shape)
    for dz in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                r = np.roll(g, (dz, dy, dx), (0, 1, 2))
                for k in range(1, K + 1): cnt[k] += (r == k) * (2 if (dx, dy, dz) == (0, 0, 0) else 1)
    best = cnt[1:].argmax(0) + 1
    m = (g > 0) & ~np.isin(g, keep)
    g = np.where(m, best, g)
flat = g.reshape(-1).tolist(); rle = []; prev = flat[0]; c = 0
for v in flat:
    if v == prev and c < 65535: c += 1
    else: rle += [prev, c]; prev = v; c = 1
rle += [prev, c]
json.dump({**d, 'rle': rle}, open(sys.argv[2], 'w')); print('ok')
