"""Recap soirée 10K — V3 (12/12 : vidéos 1 et C seulement, cf. retours en bas de DA §19). V2 (retours Harry 11/12 soir). 3 vidéos × 2 musiques, montées sur les VRAIS temps du morceau
(liste de temps détectés : Come On Eileen / Love Is All ont un tempo de batteur, qui varie).
  A : rafale + récap rapide (plus de salle vide, plus d'horaires), fin = Harry + trophée 10K en photo
  B : hook mots-chocs empilés sur le beat (sans bruits d'apparition) + récap effet photo, fin = trophée
  C : DA du template « Event highlight » : intro 3 bandes + titre, transitions lumière orange / zoom flou /
      carte 3D, plans plus longs, un seul texte à la fois
Versions : <vidéo><musique>  ex. AE = A sur Come On Eileen, CL = C sur Love Is All.
Usage : python src/episodes/recap10k/build_edl.py [AE AL BE BL CE CL]
"""
import json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
PROX = os.path.join(ROOT, 'public', 'rushes', 'recap10k')
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
MUS = 'D:/Harrison/Influencer/Guest-Lunch/10k/03 MUSIQUE/'
# musique : fichier, temps détectés (beats/<x>.json), temps du « refrain » (index dans la liste)
#   Come On Eileen (single edit) : refrain « Come on Eileen » = temps 109 (59,76 s), ~106 BPM
#   Love Is All (Roger Glover)   : refrain « Well love is all » = temps 77 (40,80 s), ~114 BPM
MUSIC = {
    'E': (MUS + 'come_on_eileen.wav', 'eileen', 109),
    'L': (MUS + 'love_is_all_glover.wav', 'love', 77),
    #   Dancing in the Moonlight (Toploader) : refrain « Dancing in the moonlight » = temps 109 (55,88 s), 120 BPM
    'M': (MUS + 'moonlight.wav', 'moonlight', 109),
    #   Mr. Blue Sky (ELO) : refrain « Mr. Blue Sky » = temps 183 de la grille régulière (123,96 s), 89 BPM -> montage ×0,75 calé sur les demi-temps
    'B': (MUS + 'bluesky.wav', 'bluesky', 183, 0.75),
}
DROP = {'A': 10, 'C': 8}      # à quel temps de la vidéo tombe le refrain
CUR = {}
SFX = False                              # bruitages (déclencheur photo, whoosh) : retirés à la demande d'Harry (12/12)

_dur = {}
def src_of(code):
    suf = code[1:] + '.mp4'
    pre = 'PXL_' if code[0] == 'D' else '2026'
    c = [f for f in os.listdir(PROX) if f.endswith(suf) and f.startswith(pre)]
    assert len(c) == 1, (code, c)
    p = os.path.join(PROX, c[0])
    if p not in _dur:
        _dur[p] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                       capture_output=True, text=True).stdout)
    return c[0], _dur[p]

FLIP = {'D725952', 'D032545'}

def S(code, t_in, beats, speed=1.0, fx=(), snd=0.0, hold=0.0, bands=None, pile=None):
    """un plan : rush, point d'entrée (s), durée en temps, vitesse, effets, gain du son direct, figé (temps)"""
    return dict(code=code, t_in=t_in, beats=beats, speed=speed, fx=list(fx), snd=snd, hold=hold, bands=bands, pile=pile)

def T(beat, beats, kind, *lines):
    return dict(beat=beat, beats=beats, kind=kind, lines=list(lines))

# ------------------------------------------------------------------ V3 (retours Harry 12/12) : on garde 2 vidéos
#  1 = rafale + infos une par une (cadence Guest Lunch ~1 s/plan), 2 = DA « Event highlight » + mur de photos final
RAFALE = [('D416946', 4.3), ('E195454', 1.0), ('E183426', 0.5), ('E183357', 1.7), ('E192325', 1.1), ('E202343', 0.5),
          ('E203003', 3.5), ('E212436', 5.5), ('E204641', 4.1), ('E205130', 0.5), ('E191753', 0.6), ('E203304', 1.0)]
A_SHOTS = [S(c, t, 0.5, fx=['flash'] if i % 2 == 0 else []) for i, (c, t) in enumerate(RAFALE)] + [
    S('E193012', 0.1, 2, fx=['punch'], speed=0.9),      # terrasse, t-shirt Guest Lunch (raccourci)
    S('E203424', 1.9, 2),                               # la bande photobooth sort de l'imprimante (fin du hook)
    S('E201401', 0.4, 3, fx=['flashbig'], snd=0.5),     # refrain : salle pleine, « 60 personnes »
    S('E195655', 0.5, 1),                               # on sert un verre (raccourci : « long sur la fille »)
    S('E195837', 1.0, 1, snd=0.4),                      # trinquer
    S('E221152', 9.0, 2, snd=0.3),                      # les 2 DJ
    S('E213209', 6.4, 1),                               # platines
    S('E205424', 2.6, 3, hold=1.5, fx=['photo'], snd=0.35),   # photobooth -> photo
    S('E183005', 0.4, 2),                               # cadeaux sous le grand sapin
    S('B175305', 1.4, 2),                               # selfie d'Harry avec l'invitation « Repas offert » (choix d'Harry 12/12)
    S('D220551', 0.5, 2, snd=0.6),                      # rire
    S('D235844', 17.0, 2, snd=0.4),                     # câlin
    S('D313755', 0.0, 2, fx=['punch'], snd=0.7),        # la foule crie
    S('E211612', 0.25, 1.5, speed=1.5),                 # selfie allongés
    S('E221410', 2.5, 1.5, snd=0.4),                    # gâteau qui arrive
    S('E221604', 8.4, 1.5, snd=0.4),                    # fou rire d'Harry en coupant le gâteau (« top », Harry)
    S('E221410', 18.5, 1),                              # bougies étincelles
    S('E231950', 4.0, 1.5),                             # livre d'or
    S('D503663', 8.2, 5, hold=2.5, fx=['photo'], snd=0.4),   # fin : Harry + trophée 10K
]
A_TEXTS = [
    T(0, 6, 'slam', "Soirée d'un", 'influenceur', '*toulousaign*'),   # apparaît d'un coup (impact), sans zoom
    T(10, 3, 'plain', '*60 personnes*'),
    T(15, 3, 'plain', '*2* DJ'),
    T(18, 1.5, 'plain', '*1* photobooth'),
    T(21, 2, 'plain', '+ de *10 cadeaux*', 'à gagner'),
    T(25, 4, 'plain', 'Des rires', 'et des *rencontres*'),
    T(40.5, 2.5, 'low', 'À quand', 'la *prochaine* ?'),
]

# ------------------------------------------------------------------ C : DA « Event highlight » (plans plus courts)
#  effet d'ENTRÉE du plan : push (monte du bas), leak (lumière orange), whip (zoom flou), card (carte 3D), flash
#  fin : « mur de photos » — les moments de la soirée tombent en polaroïds, le trophée se pose en dernier
C_SHOTS = [   # corps volontairement différent de la vidéo 1 (autres rushes / autres moments, autre ordre)
    S('BANDS', 0, 3, bands=[('E201401', 1.0), ('E191753', 0.6), ('E221410', 18.0)]),   # 3 bandes, une par demi-temps
    S('E182938', 0.8, 2, fx=['push']),                 # un sac de chocolats posé sous le sapin
    S('B175305', 1.6, 2, fx=['card']),                  # selfie d'Harry avec l'invitation « Repas offert »
    S('E195655', 0.3, 1, fx=['leak']),                  # on te sert un verre (très court)
    S('E201401', 2.0, 3, fx=['whip'], snd=0.4),         # refrain : salle pleine
    S('E205414', 1.0, 2, fx=['flash']),                 # grosse bouchée
    S('E204701', 0.6, 2, fx=['leak']),                  # guacamole
    S('E203424', 1.9, 2, fx=['card']),                  # bande photobooth (début de la sortie)
    S('E212436', 1.2, 2, fx=['flash']),                 # une invitée montre sa bande
    S('D342042', 1.2, 2, fx=['whip'], snd=0.4),         # Harry sous la roue
    S('D427996', 1.8, 2, fx=['flash'], snd=0.5),        # une gagnante arrive les bras tendus
    S('D143867', 1.2, 2, fx=['leak'], snd=0.4),         # Harry tend un sac de chocolats (remplace 617928, « nul »)
    S('E221604', 8.4, 2, fx=['card'], snd=0.4),         # fou rire d'Harry en coupant le gâteau
    S('D316653', 2.4, 2, fx=['whip'], snd=0.3),         # discours devant la salle pleine
    S('D503663', 7.0, 10, fx=['card', 'pile'], hold=7.5, snd=0.4,
      pile=[('E205414', 1.5), ('E212436', 1.4), ('D427996', 2.2), ('E201401', 2.4), ('E221604', 8.8), ('D143867', 1.6)]),
]
C_TEXTS = [
    T(1, 4, 'event', 'GUEST NIGHT', 'Soirée 10K'),
    T(5, 2, 'single', '+ de *10* cadeaux'),
    T(8, 3, 'single', '*60* personnes'),
    T(36, 3, 'eventlow', 'MERCI', 'pour les 10K'),
]

VIDEOS = {'A': (A_SHOTS, A_TEXTS), 'C': (C_SHOTS, C_TEXTS)}

def fr(beat):
    """temps de la vidéo -> image, sur les vrais temps du morceau (interpolés pour les demi-temps)"""
    B, s0 = CUR['beats'], CUR['s0']
    k = s0 + round(beat * CUR['mult'] * 2) / 2
    i = min(int(k), len(B) - 2)
    t = B[i] + (k - i) * (B[i + 1] - B[i])
    return round((t - B[s0]) * FPS)

def build(key):
    v, m = key[0], key[1]
    shots, texts = VIDEOS[v]
    path, bj, drop, *mult = MUSIC[m]
    CUR['mult'] = mult[0] if mult else 1.0
    CUR['music'] = path
    CUR['beats'] = json.load(open(os.path.join(HERE, 'beats', bj + '.json')))['beats']
    CUR['s0'] = drop - round(DROP[v] * CUR['mult'])
    CUR['start'] = CUR['beats'][CUR['s0']]
    out, b, problems, sfx = [], 0.0, [], []
    for s in shots:
        f0, f1 = fr(b), fr(b + s['beats'])
        if s['bands']:
            bands = []
            for j, (c, t) in enumerate(s['bands']):
                name, dur = src_of(c)
                bands.append(dict(src=f'rushes/recap10k/{name}', inF=round(t * FPS), at=fr(b + 0.5 * j) - f0, flip=c in FLIP))
            out.append(dict(src='', code='BANDS', frm=f0, dur=f1 - f0, inF=0, speed=1, flip=False, fx=['bands'], hold=0,
                            snd=0, tin=0, pre=0, bands=bands))
            b += s['beats']
            continue
        name, dur = src_of(s['code'])
        hold = fr(b + s['beats']) - fr(b + s['beats'] - s['hold']) if s['hold'] else 0
        pre = 8 if ('card' in s['fx'] or 'push' in s['fx']) else 0      # le plan entre par-dessus le précédent
        t_in = max(0.0, s['t_in'] - pre / FPS * s['speed'])
        play = (f1 - f0 + pre - hold) / FPS * s['speed']
        if t_in + play > dur - 0.05:
            problems.append(f"{s['code']} déborde : {t_in:.2f}+{play:.2f} > {dur:.2f}")
        out.append(dict(src=f'rushes/recap10k/{name}', code=s['code'], frm=f0 - pre, dur=f1 - f0 + pre, inF=round(t_in * FPS),
                        speed=s['speed'], flip=s['code'] in FLIP, fx=s['fx'], hold=hold, snd=s['snd'], tin=t_in + pre / FPS * s['speed'],
                        pre=pre, bands=[], pile=[]))
        if s['pile']:
            hb = b + s['beats'] - s['hold']
            for j, (c, t) in enumerate(s['pile']):
                pn, _ = src_of(c)
                at = fr(hb + 0.25 + 0.5 * j) - fr(hb)
                out[-1]['pile'].append(dict(src=f'rushes/recap10k/{pn}', inF=round(t * FPS), at=at, flip=c in FLIP))
                sfx.append((fr(hb) + at, 'sfx/shutter.wav', 0.5))
            out[-1]['trophyAt'] = fr(hb + 0.5 * len(s['pile']) + 1) - fr(hb)     # le trophée se pose en dernier
            sfx.append((fr(hb) + out[-1]['trophyAt'], 'sfx/shutter.wav', 0.8))
        if 'photo' in s['fx']:
            sfx.append((f1 - hold, 'sfx/shutter.wav', 0.9))
        if 'flashbig' in s['fx'] or 'whip' in s['fx']:
            sfx.append((f0 - (4 if 'whip' in s['fx'] else 0), 'sfx/whoosh.mp3', 0.45))
        b += s['beats']
    total = fr(b)
    tx = []
    for t in texts:
        lines = []
        for ln in t['lines']:
            at = 0
            if '@' in ln:
                ln, a = ln.rsplit('@', 1); at = fr(t['beat'] + float(a)) - fr(t['beat'])
            lines.append(dict(text=ln, at=at))
        tx.append(dict(frm=fr(t['beat']), dur=fr(t['beat'] + t['beats']) - fr(t['beat']), kind=t['kind'], lines=lines))
    mix = f'mix/recap10k_{key}.wav'
    mixdown(out, sfx, total, os.path.join(ROOT, 'public', mix))
    edl = dict(fps=FPS, frames=total, shots=out, texts=tx, mix=mix, grade=v == 'C')
    json.dump(edl, open(os.path.join(HERE, f'edl_{key}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{key}: {len(out)} plans, {total / FPS:.1f} s, {total / len(out) / FPS:.2f} s/plan, musique depuis {CUR["start"]:.2f} s',
          '| PROBLEMES:' if problems else '', *problems)

def mixdown(shots, sfx, total, dst):
    """son : musique + ambiance des plans « snd » + SFX ; fondus courts, -14 LUFS, crête ~ -1 dBFS."""
    ins, parts = [], []
    def add(path, filt):
        ins.extend(['-i', path]); parts.append(f'[{len(ins) // 2 - 1}:a]{filt},aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={total / FPS:.3f}[a{len(parts)}]')
    d = total / FPS
    add(CUR['music'], f'atrim=start={CUR["start"]:.4f}:duration={d + 0.5:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={d - 1.2:.3f}:d=1.2,volume=0.55')
    for s in shots:
        if s['snd'] <= 0:
            continue
        dd = (s['dur'] - s['pre'] - s['hold']) / FPS * s['speed']
        t0 = (s['frm'] + s['pre']) / FPS
        sp = f",atempo={s['speed']}" if s['speed'] != 1 else ''
        add(os.path.join(ROOT, 'public', s['src']),
            f"atrim=start={s['tin']:.3f}:duration={dd:.3f},asetpts=PTS-STARTPTS{sp},afade=t=in:d=0.01,afade=t=out:st={max(0, dd / s['speed'] - 0.06):.3f}:d=0.06,"
            f"volume={s['snd'] * 0.45},adelay={int(t0 * 1000)}:all=1")
    for f, p, g in (sfx if SFX else []):     # 12/12 : Harry n'aime pas les bruitages -> retirés
        add(os.path.join(ROOT, 'public', p), f'volume={g},adelay={int(max(0, f) / FPS * 1000)}:all=1')
    graph = ';'.join(parts) + ';' + ''.join(f'[a{i}]' for i in range(len(parts))) + \
        f'amix=inputs={len(parts)}:normalize=0:duration=longest,aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-14:TP=-3:LRA=11,alimiter=limit=0.75:level=false,aresample=48000,apad'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', graph, '-t', f'{total / FPS:.3f}', '-ar', '48000', dst], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:])

KEYS = ['AE', 'CL', 'CM', 'CB']
if __name__ == '__main__':
    for k in (sys.argv[1:] or KEYS):
        build(k)
