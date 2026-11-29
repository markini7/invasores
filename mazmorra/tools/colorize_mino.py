# Pinta el minotauro por partes (cuernos, cara, ojos, pelaje, taparrabos, arma, pezuñas),
# usando lo claro u oscuro del modelo original para el sombreado dentro de cada parte.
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
  'piedra': ['#1e1e24', '#34343e', '#4c4c58', '#686874'],
}
front = np.full((H, W), -1)
for y in range(H):
    for x in range(W):
        nz = np.nonzero(g[:, y, x])[0]
        if len(nz): front[y, x] = nz.max()
def region(x, y, z):
    zf = front[y, x]
    if y <= 9 and (x < 14 or x > 38): return None                   # restos de la peana: fuera
    if y >= 45 and (x <= 19 or x >= 31): return 'cuerno'
    if 20 <= x <= 30 and 34 <= y <= 49:
        if z >= zf - 1 and y in (41, 42) and x in (21, 22, 28, 29): return 'ojo'
        if z >= zf - 3 and y <= 40: return 'hocico'
        return 'pelo'
    if x >= 39 and 10 <= y <= 27:                                   # hoja del hacha
        return 'metal' if x >= 44 else 'madera'
    # mango cruzado: cerca de la recta (4,16)-(28,26)
    t = np.clip(((x - 4) * 24 + (y - 16) * 10) / (24 * 24 + 10 * 10), 0, 1)
    if np.hypot(x - (4 + 24 * t), y - (16 + 10 * t)) < 1.6 and z >= zf - 2: return 'madera'
    if 16 <= x <= 36 and 11 <= y <= 24 and z >= zf - 4: return 'tela'
    if y <= 4 and 14 <= x <= 38: return 'pezuna'
    if y <= 15: return 'pelo'                                        # patas peludas
    if y >= 37: return 'pelo'                                        # melena de los hombros
    return 'piel'
names = list(R); newpal = []; idx = {}
for n in names:
    for c in R[n]: idx[(n, len([k for k in idx if k[0] == n]))] = len(newpal) + 1; newpal.append(c)
out = np.zeros_like(g); cnt = {}
for z, y, x in zip(*np.nonzero(g)):
    r = region(x, y, z); l = lum[g[z, y, x] - 1]
    if r is None: continue
    k = min(3, int(l * 4)); out[z, y, x] = idx[(r, k)]; cnt[r] = cnt.get(r, 0) + 1
flat = out.reshape(-1).tolist(); rle = []; prev = flat[0]; c = 0
for v in flat:
    if v == prev and c < 65535: c += 1
    else: rle += [prev, c]; prev = v; c = 1
rle += [prev, c]
json.dump({'W': W, 'H': H, 'D': D, 'pal': newpal, 'rle': rle}, open(sys.argv[2], 'w'))
print(cnt)
