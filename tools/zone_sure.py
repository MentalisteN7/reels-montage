"""Contrôle ZONE SÛRE Instagram/TikTok (DA §6ter) sur des cartons plein écran (fond papier clair).
Usage : python tools/zone_sure.py <image_1080x1920.png> [...]   -> liste les débordements (texte/sticker = pixels colorés ou sombres)
Règles (1080×1920) :
  - partout : x ≥ 90 et x ≤ 990 ; y ≥ 220 (en-tête Insta / onglets TikTok) ; y ≤ 1440 (légende, pseudo, musique)
  - bande des boutons (y 800–1700) : x ≤ 900 (j'aime / commentaire / partage à droite)
"""
import sys, numpy as np
from PIL import Image
L, R, TOP, BOT, BAND, RB = 90, 990, 220, 1440, (800, 1700), 900
bad = 0
for f in sys.argv[1:]:
    a = np.array(Image.open(f).convert('RGB').resize((1080, 1920))).astype(int)
    m = ((a.max(2) - a.min(2)) > 60) | (a.max(2) < 90)     # rouge, sticker, texte noir (le papier est gris clair peu saturé)
    ys, xs = np.where(m)
    pb = []
    if xs.min() < L: pb.append(f'gauche x={xs.min()} < {L}')
    if xs.max() > R: pb.append(f'droite x={xs.max()} > {R}')
    if ys.min() < TOP: pb.append(f'haut y={ys.min()} < {TOP}')
    if ys.max() > BOT: pb.append(f'bas y={ys.max()} > {BOT}')
    band = m[BAND[0]:BAND[1]]
    xb = np.where(band.any(0))[0]
    if len(xb) and xb.max() > RB: pb.append(f'boutons : x={xb.max()} > {RB} entre y {BAND[0]}–{BAND[1]}')
    print(f, '-> OK' if not pb else '-> DÉBORDE : ' + ' ; '.join(pb), f'(contenu x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()})')
    bad += bool(pb)
sys.exit(1 if bad else 0)
