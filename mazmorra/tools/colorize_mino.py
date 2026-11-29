# Pinta el minotauro por partes (cuernos, cara, ojos, pelo, piel, taparrabos, hacha, pezuñas),
# usando lo claro u oscuro del modelo original para el sombreado dentro de cada parte.
# Entrada: el modelo convertido mirando al frente (+z).  Uso: colorize_mino.py entrada.json salida.json
import sys, json, numpy as np
d = json.load(open(sys.argv[1])); W, H, D = d['W'], d['H'], d['D']
pal = np.array([[int(c[i:i+2], 16) for i in (1, 3, 5)] for c in d['pal']], float)
lum = pal @ np.array([.299, .587, .114]); lum = (lum - lum.min()) / (lum.max() - lum.min())
g = []; [g.extend([v] * n) for v, n in zip(d['rle'][0::2], d['rle'][1::2])]
g = np.array(g).reshape(D, H, W)
R = {   # gamas de oscuro a claro
  'cuerno': ['#5a4a32', '#9a8460', '#d8c8a0', '#f4ecd8'],
  'pelo':   ['#2a140c', '#4a2414', '#6e3a1e', '#8e5430'],
  'piel':   ['#3a1c10', '#6a3420', '#94502e', '#b8724a'],
  'hocico': ['#4a2a1e', '#8a5a44', '#b88468', '#d8aa8a'],
  'ojo':    ['#ff3020', '#ff6040', '#ffa060', '#ffd080'],
  'tela':   ['#2a0c10', '#4e1418', '#741e20', '#9a3028'],
  'madera': ['#2e1a0c', '#5a3818', '#84562a', '#a87440'],
  'metal':  ['#2a3038', '#56606a', '#8a96a0', '#c8d2d8'],
  'pezuna': ['#0c0a0a', '#221c1a', '#3a302a', '#52463c'],
}
front = np.full((H, W), -1); back = np.full((H, W), D)
for y in range(H):
    for x in range(W):
        nz = np.nonzero(g[:, y, x])[0]
        if len(nz): front[y, x] = nz.max(); back[y, x] = nz.min()
def region(x, y, z):
    xb = W - 1 - x                     # coordenada x vista desde la espalda (donde se midieron cuernos, hacha y patas)
    zf = front[y, x]
    if y <= 9 and (xb < 14 or xb > 38): return None                 # restos de la peana: fuera
    if y >= 45 and (xb <= 19 or xb >= 31): return 'cuerno'
    if 20 <= xb <= 30 and 34 <= y <= 49:                            # cabeza
        if z >= zf - 1 and y in (40, 41) and x in (29, 30, 35, 36): return 'ojo'
        if z >= zf - 3 and y <= 39: return 'hocico'
        return 'pelo'
    if xb >= 39 and 10 <= y <= 27:                                  # hacha
        return 'metal' if xb >= 44 else 'madera'
    t = np.clip(((xb - 4) * 24 + (y - 16) * 10) / (24 * 24 + 10 * 10), 0, 1)
    if np.hypot(xb - (4 + 24 * t), y - (16 + 10 * t)) < 1.6 and z <= back[y, x] + 2: return 'madera'   # correa de la espalda
    if 22 <= x <= 42 and 11 <= y <= 24 and z >= zf - 4: return 'tela'   # taparrabos (delante)
    if y <= 4 and 14 <= xb <= 38: return 'pezuna'
    if y <= 15: return 'pelo'
    if y >= 37: return 'pelo'
    return 'piel'
names = list(R); newpal = []; idx = {}
for n in names:
    for k, c in enumerate(R[n]): idx[(n, k)] = len(newpal) + 1; newpal.append(c)
out = np.zeros_like(g); cnt = {}
for z, y, x in zip(*np.nonzero(g)):
    r = region(x, y, z)
    if r is None: continue
    k = min(3, int(lum[g[z, y, x] - 1] * 4)); out[z, y, x] = idx[(r, k)]; cnt[r] = cnt.get(r, 0) + 1
flat = out.reshape(-1).tolist(); rle = []; prev = flat[0]; c = 0
for v in flat:
    if v == prev and c < 65535: c += 1
    else: rle += [prev, c]; prev = v; c = 1
rle += [prev, c]
json.dump({'W': W, 'H': H, 'D': D, 'pal': newpal, 'rle': rle}, open(sys.argv[2], 'w'))
print(cnt)
