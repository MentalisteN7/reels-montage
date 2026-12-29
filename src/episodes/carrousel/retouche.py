"""Carrousel 2026 : recadrage 4:5 + retouche douce (bruit -> balance/exposition -> taille -> nettete), sans IA generative.
Usage : python src/episodes/carrousel/retouche.py [mois...]   (sources : carrousel/05 IMAGES/02_choix)"""
import os, sys, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
B = 'D:/Harrison/Influencer/Guest-Lunch/carrousel/05 IMAGES/'
OUT = B + '03_retouchees/'; os.makedirs(OUT, exist_ok=True)
# x0, y0 = coin haut gauche (fractions), w = largeur (fraction) ; rot ; h = debruitage ; wb = force balance ; g = gamma (<1 eclaircit) ; c = contraste
P = {
 '01_janvier':   dict(x=.0,  y=.245, w=.95, h=2, wb=.10, g=.92, c=.10),
 '02_fevrier':   dict(x=0,   y=.255, w=1,  h=2, wb=.35, g=.90, c=.10),
 '03_mars':      dict(x=0,   y=.0,   w=1,  h=2, wb=.15, g=.95, c=.08, rot=2),
 '03_mars_B':    dict(x=0,   y=.17,  w=1,  h=2, wb=.15, g=.95, c=.08),
 '04_avril':     dict(x=0,   y=.03,  w=1,  h=4, wb=.0,  g=.85, c=.06),
 '05_mai':       dict(x=0,   y=.21,  w=1,  h=3, wb=.15, g=.90, c=.08),
 '05_mai_B':     dict(x=0,   y=.245, w=1,  h=3, wb=.25, g=.88, c=.10),
 '06_juin_A':    dict(x=0,   y=.125, w=1,  h=3, wb=.30, g=.92, c=.08),
 '06_juin':      dict(x=0,   y=.125, w=1,  h=3, wb=.30, g=.92, c=.08),
 '06_juin_C':    dict(x=0,   y=.125, w=1,  h=3, wb=.30, g=.92, c=.08),
 '07_juillet':   dict(x=0,   y=.12,  w=1,  h=2, wb=.10, g=.95, c=.06),
 '08_aout':      dict(x=0,   y=.225, w=1,  h=3, wb=.22, g=.80, c=.10),
 '10_octobre':   dict(x=0,   y=.045, w=1,  h=2, wb=.10, g=.95, c=.06),
 '11_novembre':  dict(x=0,   y=.215, w=1,  h=2, wb=.10, g=.95, c=.06),
 '12_decembre':  dict(x=0,   y=.27, w=1,  h=4, wb=.22, g=.88, c=.08),
}
def rd(p): return cv2.imdecode(np.fromfile(p, np.uint8), 1)
def wr(p, im): cv2.imencode('.png', im)[1].tofile(p)
def go(m):
    k = P[m]; im = rd(B + f'02_choix/{m}.png')
    if k.get('rot'): im = cv2.rotate(im, cv2.ROTATE_90_CLOCKWISE if k['rot'] == 1 else cv2.ROTATE_90_COUNTERCLOCKWISE)
    H, W = im.shape[:2]; w = int(k['w'] * W); h = int(w * 1.25); x = int(k['x'] * W); y = min(int(k['y'] * H), H - h)
    c = im[:, x:x + w]; HH = round(1080 * H / w)
    avant = cv2.resize(c, (1080, HH), interpolation=cv2.INTER_AREA if w > 1080 else cv2.INTER_CUBIC)
    o = cv2.fastNlMeansDenoisingColored(c, None, k['h'], k['h'] + 2, 5, 13)                       # 1. bruit
    f = o.astype(np.float32) / 255
    e = (f ** 6).mean((0, 1)) ** (1 / 6); f = f * (1 + k['wb'] * (e.mean() / e - 1))              # 2a. balance des blancs partielle
    lab = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_BGR2LAB); L = lab[..., 0] / 100                 # 2b. exposition sur la luminosite seule
    L = np.clip(L, 0, 1) ** k['g']; L = L + k['c'] * (L - .5) * (1 - np.abs(2 * L - 1)); lab[..., 0] = np.clip(L, 0, 1) * 100
    f = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2BGR), 0, 1)
    f = cv2.resize(f, (1080, HH), interpolation=cv2.INTER_AREA if w > 1080 else cv2.INTER_LANCZOS4)  # 3. taille
    lab = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_BGR2LAB); L = lab[..., 0]                        # 4. nettete legere, plafonnee (pas de halo)
    d = L - cv2.GaussianBlur(L, (0, 0), 1.0 if w > 1080 else 1.5); lab[..., 0] = np.clip(L + np.clip(.45 * d, -4, 4), 0, 100)
    f = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2BGR), 0, 1)
    ap = (f * 255).round().astype(np.uint8); wr(OUT + m + '.png', ap)
    a = round(y * 1080 / w); return m, avant[a:a + 1350], ap[a:a + 1350]
if __name__ == '__main__':
    ms = sys.argv[1:] or list(P)
    with ThreadPoolExecutor(3) as ex: R = list(ex.map(go, ms))
    S = []
    for m, a, b in R:
        t = np.hstack([cv2.resize(a, (432, 540), interpolation=3), np.full((540, 6, 3), 255, np.uint8), cv2.resize(b, (432, 540), interpolation=3), np.zeros((540, 24, 3), np.uint8)])
        for q, z in ((5, (0, 0, 0)), (2, (255, 255, 255))):
            cv2.putText(t, m[3:].upper() + ' avant', (10, 28), 0, .8, z, q); cv2.putText(t, 'apres', (448, 28), 0, .8, z, q)
        S.append(np.vstack([t, np.zeros((20, t.shape[1], 3), np.uint8)]))
    while len(S) % 3: S.append(np.zeros_like(S[0]))
    cv2.imencode('.jpg', np.vstack([np.hstack(S[i:i + 3]) for i in range(0, len(S), 3)]), [1, 92])[1].tofile(B + 'avant_apres.jpg')
    print('ok', [r[0] for r in R])
