"""Rend les 13 slides : 1 bundle, 1 navigateur, PNG sRGB 1080x1350 + planche.  Usage : rendre.py [ids...]"""
import os, sys, shutil, subprocess, glob
from PIL import Image, ImageCms
C = 'D:/Harrison/Influencer/Guest-Lunch/carrousel/'; R = 'D:/Harrison/Influencer/claude_montage/'
T = os.path.join(os.environ['TEMP'], 'carrousel_pub'); OUT = C + '04 EXPORTS/'
IDS = ['couverture', 'janvier', 'fevrier', 'mars', 'avril', 'mai', 'juin', 'juillet', 'aout', 'septembre', 'octobre', 'novembre', 'decembre']
os.makedirs(T + '/pub/carrousel', exist_ok=True)
for f in glob.glob(C + '05 IMAGES/03_retouchees/*.png'): shutil.copy(f, T + '/pub/carrousel/')
Image.open(C + '05 IMAGES/02_choix/09_septembre.png').convert('RGB').resize((1080, 1350), Image.LANCZOS).save(T + '/pub/carrousel/09_septembre.png')
sh = lambda c: subprocess.run(c, shell=True, check=True, cwd=R, capture_output=True)
sh(f'npx remotion bundle src/episodes/carrousel/entry.tsx --out-dir="{T}/bundle" --public-dir="{T}/pub"')
srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
ids = sys.argv[1:] or IDS; nom = lambda i: f'{IDS.index(i) + 1:02d}_{i}.png'
sh(f'node src/episodes/carrousel/stills.mjs "{T}/bundle" "{OUT}" ' + ' '.join(f'{i}={nom(i)}' for i in ids))
for i in ids:
    im = Image.open(OUT + nom(i)).convert('RGB'); assert im.size == (1080, 1350); im.save(OUT + nom(i), icc_profile=srgb)
W, H, g = 432, 540, 16; P = Image.new('RGB', (5 * (W + g) + g, 3 * (H + g) + g), (30, 30, 30))
for k, i in enumerate(IDS):
    p = f'{OUT}{k + 1:02d}_{i}.png'
    if os.path.exists(p): P.paste(Image.open(p).resize((W, H), Image.LANCZOS), (g + k % 5 * (W + g), g + k // 5 * (H + g)))
P.save(OUT + 'planche_carrousel.jpg', quality=93); print('ok')
