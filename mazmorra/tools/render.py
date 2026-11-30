# Dibuja el modelo original con su textura (puntos de la superficie con z-buffer), de frente, de lado y a 3/4.
import sys, numpy as np, trimesh
from PIL import Image
m = trimesh.load(sys.argv[1], force='mesh'); out = sys.argv[2]; N = 900000
pts, fi = trimesh.sample.sample_surface(m, N)
mat = m.visual.material; tex = mat.baseColorTexture
tri = m.triangles[fi]; bary = trimesh.triangles.points_to_barycentric(tri, pts)
uv = (m.visual.uv[m.faces[fi]] * bary[:, :, None]).sum(1)
T = np.asarray(tex.convert('RGB')); th, tw = T.shape[:2]
col = T[np.clip((1 - uv[:, 1] % 1) * th, 0, th - 1).astype(int), np.clip((uv[:, 0] % 1) * tw, 0, tw - 1).astype(int)].astype(float)
nrm = m.face_normals[fi]
lo, hi = m.bounds; S = 420 / (hi - lo)[1]
def view(yaw):
    c, s_ = np.cos(yaw), np.sin(yaw)
    x = pts[:, 0] * c + pts[:, 2] * s_; z = -pts[:, 0] * s_ + pts[:, 2] * c
    nz = -nrm[:, 0] * s_ + nrm[:, 2] * c
    w = 460; img = np.full((440, w, 3), 18.0); zb = np.full((440, w), -1e9)
    u = ((x - x.mean()) * S + w / 2).astype(int); v = (430 - (pts[:, 1] - lo[1]) * S).astype(int)
    shade = (0.55 + 0.45 * np.clip(nz, 0, 1))[:, None]
    for du in (0, 1):
        for dv in (0, 1):
            uu = np.clip(u + du, 0, w - 1); vv = np.clip(v + dv, 0, 439)
            order = np.argsort(z)
            zb_flat = zb.reshape(-1); img_flat = img.reshape(-1, 3); k = vv[order] * w + uu[order]
            img_flat[k] = col[order] * shade[order]; zb_flat[k] = z[order]
    return Image.fromarray(img.clip(0, 255).astype(np.uint8))
ims = [view(a) for a in (0, np.pi / 2, np.pi / 4)]
W = Image.new('RGB', (460 * 3 + 20, 440)); [W.paste(im, (i * 470, 0)) for i, im in enumerate(ims)]; W.save(out)
