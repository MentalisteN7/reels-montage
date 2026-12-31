"""« Mes résolutions 2026 » — montage complet (bougie + Strauss, choix d'Harry du 29/12/2026).
Usage : python src/episodes/resolutions/build.py [video|son]   -> public/rushes/resolutions/*.mp4 et public/mix/resolutions_<musique>.wav
Les originaux sont seulement lus. Aucun recadrage des mains (demande d'Harry, 29/12)."""
import os, subprocess, sys, re, glob
from concurrent.futures import ThreadPoolExecutor
import numpy as np
G = 'D:/Harrison/Influencer/Guest-Lunch/'; R = G + '2026_recap/resolutions/'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'public', 'rushes', 'resolutions'); SOI = G + '10k/02 RUSHES evenement/'
FPS, SR = 30, 48000
# mains : ambiance bougie (choix d'Harry), 3 plans alternés, non recadrés : (fichier, entrée)
MAINS = [('A1', 3), ('A2', 2), ('A3', 14), ('A1', 8), ('A2', 5.5), ('A3', 18), ('A1', 12.5), ('A2', 7.5), ('A3', 22), ('A1', 14.8), ('A3', 25)]
MN, CA, JZ, G1, G2 = 'marche_de_noel_2026/02 RUSHES/papinette/', 'les_mecs_au_camion/02 RUSHES/', 'jeez/02 RUSHES/', 'top_3_glaces/02 RUSHES/', 'top_3_glaces_02/02 RUSHES/'
# réalités : liste de (rush, entrée s, images) ; total 51 images chacune. Rendu muet : plus de son des vidéos (Harry, 29/12)
REELS = [
 [('kebab_cafe/02 RUSHES/20261204_124448', 3.3, 51)],                          # Mieux m'habiller
 [(MN + '20261202_201931', 1.0, 51)],                                          # Faire un régime : il montre le hot-dog en tirant la langue
 [('10k/02 RUSHES 02/20261020_225113', 156.0, 51)],                            # Cuisiner maison
 [(JZ + '20260216_200420', 5.4, 13), (JZ + '20260216_201251', 15.0, 13), (JZ + '20260216_203930', 4.4, 13), (JZ + '20260216_195914', 4.2, 12)],
 [(G1 + '20260709_185338', 16.2, 11), (G1 + '20260709_193142', 50.7, 10), (G2 + '20260818_185646', 28.5, 10), (G2 + '20260806_125324', 38.0, 10), (G2 + '20260818_192656', 41.2, 10)],
 [(CA + '20261205_165720', 9.8, 26), (CA + '20261205_165720', 14.85, 25)],      # il montre le burger, puis l'amène à sa bouche
 [('aligofest/02 RUSHES/20261114_133530', 12.7, 51)], [('airport_business_dallas/02 RUSHES LOW/20260514_181601', 17.2, 51)],
 [('le_roll/02 RUSHES/20260129_211414', 5.66, 51)],                            # Voir la vie en rose (avant-dernière)
 [('10k/02 RUSHES evenement/20261210_201401', 1.0, 51)]]
MUSIQUE, M_IN, M_FIN = '1_Strauss', 16.62 - 48 / 30, 89.42   # en continu ; trompette sur la résolution 1, accords sur les résolutions 4 et 10 ; accord final sur « On garde les mêmes » (photo : public/rushes/resolutions/fin.jpg, fournie par Harry)
# musique détendue sous les extraits : (fichier, 1er temps en s, tempo)
JAZZ = {'808': (ROOT + '/public/music/mixkit_808.mp3', .169, 120.0), '680': (G + '10k_annonce/03 MUSIQUE/mixkit_680.mp3', .327, 150.0)}
M_DEBUT = 19.30
F_INTRO, F_RES, F_REEL, F_FIN = 48, 45, 51, 45 + 90     # intro : « Mes résolutions 2026 » sur la même prise que la résolution 1
def path(p): return (os.path.join(ROOT, 'public/rushes', p[1:]) if p[0] == '@' else G + p) + '.mp4'
FIT = 'fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920'
ENC = ['-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-g', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '3']
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
def video():
    os.makedirs(OUT, exist_ok=True)
    def main(i):
        f, t = MAINS[i]     # contraste cinéma + vignette légère + grain léger
        ff('-ss', t, '-i', glob.glob(R + f'mains/{f}_*.mp4')[0], '-frames:v', F_RES + 2 + (F_INTRO if i == 0 else 0), '-vf',
           FIT + ",curves=all='0/0 0.25/0.26 0.5/0.57 0.75/0.84 1/0.98',eq=saturation=0.92,vignette=PI/9,noise=c0s=9:c0f=t", *ENC, f'{OUT}/main_{i + 1}.mp4')
    def reel(a): (i, j) = a; p, t, n = REELS[i][j]; ff('-ss', t, '-i', path(p), '-frames:v', n + 2, '-vf', FIT, *ENC, f'{OUT}/reel_{i + 1}_{j + 1}.mp4')
    with ThreadPoolExecutor(5) as ex: list(ex.map(lambda j: j[0](j[1]), [(main, i) for i in range(11)] + [(reel, (i, j)) for i in range(10) for j in range(len(REELS[i]))]))
def load(p, t, d):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-t', str(d + .1), '-i', p, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2)[:round(d * SR)].astype(float)
def niveau(x, db): return x * 10 ** (db / 20) / np.sqrt((x ** 2).mean())
def bords(x, a=.004, b=.004):
    x = x.copy(); n, m = int(a * SR), int(b * SR); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; return x
def lisse(x, cible):
    w = int(.6 * SR); e = (x ** 2).mean(1)
    for _ in range(2):                       # moyenne glissante x2 (rapide, par somme cumulée)
        c = np.cumsum(np.pad(e, (w // 2 + 1, w - w // 2 - 1), 'edge')); e = np.concatenate([(c[w:] - c[:-w]) / w, [0]])[:len(x)]; e[-1] = e[-2]
    e += 1e-7
    return x * (10 ** (cible / 20) / np.sqrt(e))[:, None] ** .8 * (10 ** (cible / 20) / np.sqrt((x ** 2).mean())) ** .2
XF = .30          # fondu enchaîné Strauss <-> jazz, centré sur la coupe image
def son(nom):
    """Strauss sur les mains, musique détendue sur les extraits ; à chaque extrait elle repart sur un 1er temps."""
    P = F_RES + F_REEL; tot = F_INTRO + 10 * P + F_FIN; N = round(tot / FPS * SR); E = lambda f: round(f / FPS * SR)
    mix = np.zeros((N, 2)); h = int(XF / 2 * SR); jf, t0, bpm = JAZZ[nom]; mesure = 4 * 60 / bpm
    mf = glob.glob(R + f'musique/{MUSIQUE}*')[0]
    coupes = [(F_INTRO + i * P + F_RES, F_INTRO + (i + 1) * P) for i in range(10)] + [(F_INTRO + 10 * P + F_RES, tot)]
    part = np.zeros(N)                                              # 1 = extrait, 0 = main, rampes de XF
    for a, b in coupes:
        a, b = E(a), min(E(b), N); part[a:b] = 1
        part[a - h:a + h] = np.linspace(0, 1, 2 * h)
        if b < N: part[b - h:b + h] = np.linspace(1, 0, 2 * h)
    sc = np.zeros((N, 2)); n1 = E(F_INTRO + 10 * P)
    sc[:n1] = lisse(load(mf, M_IN, n1 / SR), -17); fin = lisse(load(mf, M_FIN, (F_RES + 10) / FPS), -17)
    n0 = E(F_INTRO + F_RES) + h; y = load(mf, M_DEBUT, n0 / SR + .5); fq = np.fft.rfftfreq(len(y), 1 / SR)
    y = np.fft.irfft(np.fft.rfft(y, axis=0) * (.2 + .8 / (1 + (220 / np.maximum(fq, 1)) ** 4))[:, None], len(y), axis=0)      # graves baissés : la trompette s'entend sur téléphone
    sc[:n0] = lisse(y[:n0], -17)      # ouverture : directement sur la 2e note de trompette (Harry : « le son démarre tard »)
    k = int(.02 * SR); sc[n1 - k:n1] *= np.linspace(1, 0, k)[:, None]; sc[n1:n1 + len(fin)] = bords(fin, .008, .02)
    mix += sc * np.cos(part * np.pi / 2)[:, None]
    jz = lisse(load(jf, 0, 60), -17); m = 1 if nom == '808' else 0; m += 8         # on saute l'intro
    for a, b in coupes:
        d = (b - a) / FPS; i0, i1 = E(a) - h, min(E(b) + h, N); q = round((t0 + m * mesure) * SR) - h
        mix[i0:i1] += jz[q:q + i1 - i0] * np.sin(part[i0:i1] * np.pi / 2)[:, None]; m += int(np.ceil(d / mesure))
    f = int(1.2 * SR); mix[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None]; k = int(.01 * SR); mix[:k] *= np.linspace(0, 1, k)[:, None]
    p = os.path.join(ROOT, f'public/mix/resolutions_{nom}.wav')
    def w(x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'alimiter=limit=0.82:attack=2:release=60:level=0:latency=1', '-c:a', 'pcm_s24le', p], input=x.astype(np.float32).tobytes(), check=True)
    def lufs(): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    w(mix); w(mix * 10 ** ((-14 - lufs()) / 20)); print(nom, 'LUFS', lufs(), 'durée', tot / FPS)
if __name__ == '__main__':
    q = sys.argv[1:] or ['video', 'son']
    if 'video' in q: video()
    if 'son' in q: son('808')
