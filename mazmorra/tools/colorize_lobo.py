# Pinta el hombre lobo por partes siguiendo las reglas de pixel art:
# colores planos por parte (el motor del juego pone la luz), contraste de claridad entre partes,
# puntos de atención (ojos, dientes, garras) y sombras algo moradas.
# Entrada: el modelo convertido a 52 de alto mirando al frente (+z). Uso: colorize_lobo.py entrada.json salida.json
import sys, json, numpy as np
d = json.load(open(sys.argv[1])); W, H, D = d['W'], d['H'], d['D']
g = []; [g.extend([v] * n) for v, n in zip(d['rle'][0::2], d['rle'][1::2])]
g = np.array(g).reshape(D, H, W) > 0
PAL = {   # un color por parte (tono base); el motor del juego añade la luz y la sombra
  'pelo':   '#4a3640',   # pelaje: marrón muy oscuro con sombra morada
  'pelo2':  '#6a5048',   # pelo de brazos y piernas, un poco más claro
  'pecho':  '#b08a62',   # pecho y vientre claros: separan el cuerpo de los brazos
  'hocico': '#9c8676',   # hocico gris claro: destaca la cabeza
  'nariz':  '#141014',
  'diente': '#f4eee0',   # dientes y garras: blanco hueso, punto de atención
  'ojo':    '#ffd23a',   # ojos amarillos brillantes: punto de atención
  'oreja':  '#2e2228',
  'cola':   '#7a6052',
}
front = np.full((H, W), -1)
for y in range(H):
    for x in range(W):
        nz = np.nonzero(g[:, y, x])[0]
        if len(nz): front[y, x] = nz.max()
def region(x, y, z):
    zf = front[y, x]
    if z <= 8 and 9 <= y <= 20: return 'cola'
    if y >= 49: return 'oreja'
    if y >= 36 and 13 <= x <= 36:                                  # cabeza
        if y in (44, 45) and z == zf and (x in (20, 21) or x in (28, 29)): return 'ojo'
        if z >= 35:                                                 # hocico: solo lo que sale hacia delante
            if y >= 41 and z >= zf - 1 and 22 <= x <= 27: return 'nariz' if z >= 37 else 'hocico'
            if y <= 38 and z >= zf - 1: return 'diente'
            return 'hocico'
        return 'pelo'
    if (x <= 12 or x >= 37) and y <= 12:                           # manos
        return 'diente' if y <= 9 and z >= zf - 1 else 'pelo'
    if y <= 1 and z >= zf - 1: return 'diente'                     # garras de los pies
    if 14 <= x <= 35 and 17 <= y <= 33 and z >= zf - 3: return 'pecho'
    if y <= 16 or x <= 12 or x >= 37: return 'pelo2'
    return 'pelo'
names = list(PAL); out = np.zeros(g.shape, np.int32); cnt = {}
for z, y, x in zip(*np.nonzero(g)):
    r = region(x, y, z); out[z, y, x] = names.index(r) + 1; cnt[r] = cnt.get(r, 0) + 1
flat = out.reshape(-1).tolist(); rle = []; prev = flat[0]; c = 0
for v in flat:
    if v == prev and c < 65535: c += 1
    else: rle += [prev, c]; prev = v; c = 1
rle += [prev, c]
json.dump({'W': W, 'H': H, 'D': D, 'pal': list(PAL.values()), 'rle': rle}, open(sys.argv[2], 'w'))
print(cnt)
