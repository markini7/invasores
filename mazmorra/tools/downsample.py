# Reduce un modelo de vóxeles a menos resolución quedándose, en cada bloque, con el color que más se repite.
# Uso: python3 -I downsample.py entrada.json salida.json ALTO [lleno=0.3]
import sys, json, numpy as np
d = json.load(open(sys.argv[1])); W, H, D = d['W'], d['H'], d['D']
NH = int(sys.argv[2 + 1]); fill = float(sys.argv[4]) if len(sys.argv) > 4 else .3
prio = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else []   # colores que ganan aunque ocupen poco (ojos, nariz...)
g = []; [g.extend([v] * n) for v, n in zip(d['rle'][0::2], d['rle'][1::2])]
g = np.array(g).reshape(D, H, W)
f = H / NH; NW, ND = max(1, round(W / f)), max(1, round(D / f))
out = np.zeros((ND, NH, NW), np.int32)
for z in range(ND):
    for y in range(NH):
        for x in range(NW):
            b = g[int(z * f):max(int(z * f) + 1, int((z + 1) * f)), int(y * f):max(int(y * f) + 1, int((y + 1) * f)), int(x * f):max(int(x * f) + 1, int((x + 1) * f))]
            v = b[b > 0]
            pv = [c for c in prio if (v == c).sum() >= max(1, b.size * .12)]
            if pv: out[z, y, x] = pv[0]
            elif len(v) >= max(1, b.size * fill):
                out[z, y, x] = np.bincount(v).argmax()
flat = out.reshape(-1).tolist(); rle = []; prev = flat[0]; c = 0
for v in flat:
    if v == prev and c < 65535: c += 1
    else: rle += [prev, c]; prev = v; c = 1
rle += [prev, c]
json.dump({'W': NW, 'H': NH, 'D': ND, 'pal': d['pal'], 'rle': rle}, open(sys.argv[2], 'w'))
print('dimensiones', NW, NH, ND, 'llenos', int((out > 0).sum()))
