# Convierte un modelo 3D (.glb) en vóxeles de colores para el juego.
# Uso: python3 -I voxelize.py modelo.glb salida.json ALTO_EN_VOXELES NUM_COLORES
import sys, json, numpy as np, trimesh
from PIL import Image
src, out, H, NC = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
opt = dict(a.split('=') for a in sys.argv[5:])   # rot=90 (grados en Y), cut=0.1 (parte de abajo que se quita), tint=#hex,#hex,...
mesh = trimesh.load(src, force='mesh')
if 'rot' in opt: mesh.apply_transform(trimesh.transformations.rotation_matrix(np.radians(float(opt['rot'])), [0, 1, 0]))
if 'cut' in opt:
    y0 = mesh.bounds[0][1] + (mesh.bounds[1][1] - mesh.bounds[0][1]) * float(opt['cut'])
    keep = mesh.triangles_center[:, 1] >= y0
    mesh.update_faces(keep); mesh.remove_unreferenced_vertices()
lo, hi = mesh.bounds; size = hi - lo
pitch = size[1] / H
dims = np.ceil(size / pitch).astype(int) + 1
# muestras muy densas de la superficie con su color de textura
area = mesh.area; n = int(area / (pitch * pitch) * 40)
pts, fi = trimesh.sample.sample_surface(mesh, n)
mat = mesh.visual.material
tex = getattr(mat, 'baseColorTexture', None) or getattr(mat, 'image', None)
fac = np.array(getattr(mat, 'baseColorFactor', None) if getattr(mat, 'baseColorFactor', None) is not None else [255, 255, 255, 255], float)
if fac.max() <= 1: fac = fac * 255
if tex is not None and mesh.visual.uv is not None:
    tri = mesh.triangles[fi]; bary = trimesh.triangles.points_to_barycentric(tri, pts)
    uv = (mesh.visual.uv[mesh.faces[fi]] * bary[:, :, None]).sum(axis=1)
    T = np.asarray(tex.convert('RGB')); th, tw = T.shape[:2]
    u = np.clip((uv[:, 0] % 1) * tw, 0, tw - 1).astype(int); v = np.clip((1 - uv[:, 1] % 1) * th, 0, th - 1).astype(int)
    cols = T[v, u].astype(float) * fac[:3] / 255
else:
    cols = np.tile(fac[:3], (len(pts), 1))
idx = np.floor((pts - lo) / pitch).astype(int); idx = np.clip(idx, 0, dims - 1)
key = (idx[:, 2] * dims[1] + idx[:, 1]) * dims[0] + idx[:, 0]
cols = np.asarray(cols)[:, :3].astype(float)
order = np.argsort(key); key = key[order]; cols = cols[order]
uk, start = np.unique(key, return_index=True)
mean = np.add.reduceat(cols, start) / np.diff(np.append(start, len(key)))[:, None]
# suavizado: cada cubito se mezcla con sus vecinos (quita el ruido de texturas de pelo)
if 'smooth' in opt:
    cg = np.zeros((int(dims.prod()), 3)); filled = np.zeros(int(dims.prod()), bool)
    cg[uk] = mean; filled[uk] = True
    cg = cg.reshape(dims[2], dims[1], dims[0], 3); fl = filled.reshape(dims[2], dims[1], dims[0])
    acc = np.zeros_like(cg); nn = np.zeros(fl.shape)
    for dz in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                w = 1 if (dx or dy or dz) else float(opt['smooth'])
                acc += np.roll(cg * fl[..., None], (dz, dy, dx), (0, 1, 2)) * w; nn += np.roll(fl, (dz, dy, dx), (0, 1, 2)) * w
    mean = (acc / np.maximum(nn, 1)[..., None]).reshape(-1, 3)[uk]
if 'bright' in opt: mean = np.clip(mean * float(opt['bright']), 0, 255)
# paleta corta para que parezca pixel art
img = Image.fromarray(mean.astype(np.uint8).reshape(1, -1, 3), 'RGB').quantize(colors=NC, method=Image.Quantize.MEDIANCUT)
pal = np.array(img.getpalette()[:NC * 3]).reshape(-1, 3)
if 'tint' in opt:   # pinta los grises con una rampa de color según lo claros que son
    ramp = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in opt['tint'].split(',')], float)
    lum = pal @ np.array([.299, .587, .114]); t = (lum - lum.min()) / max(1, lum.max() - lum.min()) * (len(ramp) - 1)
    a = np.floor(t).astype(int).clip(0, len(ramp) - 2); f = (t - a)[:, None]
    pal = (ramp[a] * (1 - f) + ramp[a + 1] * f).round().astype(int)
lab = np.array(img).reshape(-1)
grid = np.zeros(int(dims.prod()), np.uint8)
grid[uk] = lab + 1
# compresión por tramos: [valor, repeticiones]
rle = []; prev = int(grid[0]); cnt = 0
for v in grid.tolist():
    if v == prev and cnt < 65535: cnt += 1
    else: rle += [prev, cnt]; prev = v; cnt = 1
rle += [prev, cnt]
json.dump({'W': int(dims[0]), 'H': int(dims[1]), 'D': int(dims[2]), 'pal': ['#%02x%02x%02x' % tuple(c) for c in pal], 'rle': rle}, open(out, 'w'))
print('dimensiones', dims.tolist(), 'vóxeles llenos', len(uk), 'muestras', n, 'tamaño json', len(json.dumps(rle)) // 1024, 'KB')
