"""Maison Pillon — review face cam d'un flan (1 seul rush de 4 min 22, son direct) -> edl.json lu par Pillon.tsx.
Secondes partout. Source unique : public/rushes/pillon/171912_4k.mp4 (2160x3840, 30 fps, vitesse réelle).

V2 (retours Harry 19/12) :
  - découpe AU MOT : un morceau va du début du 1er mot à la FIN du dernier (+ queue d'énergie) -> plus de mot mangé
    (« caram », « fondant ») ; seuls les silences > SIL_CUT entre deux mots sont retirés
  - hook SANS animation (coupes franches, cadrages fixes)
  - transitions variées (recherche « talking head » / Shorts) : coupe franche, zoom progressif avant / arrière sur une phrase,
    whip pan flouté entre chapitres, flash blanc sur le verdict, secousse sur les réactions fortes, zoom sec rare
  - les actions se voient : il sent la crème, la cuillère entre dans la bouche (plans « action » sans parole)
  - chapitres animés (crème / dessus / pâte / verdict), animations de texte variées, bruitages (whoosh, pop, typing, ding, impact…)
Sous-titres (DA §6bis) : « | » sépare les apparitions (≤ 4 mots), *mot* = jaune, {emoji} = ligne à part, « ! » en tête = apparition « pop »
Usage : python src/episodes/pillon/build_edl.py [--no-mix]
"""
import json, os, re, sys, unicodedata, difflib, statistics, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from speech_regions import speech_regions

FPS = 30
SRC = 'rushes/pillon/171912_4k.mp4'
AUD = 'rushes/pillon/171912.wav'
EMOJI_UNTIL = 5.0
SIL_CUT = 0.20          # silence retiré entre deux mots s'il dépasse ça (en dessous = débit naturel)
TAIL = 0.04             # marge gardée après la fin d'énergie du dernier mot (jamais de mot mangé)

WORDS = []
for s in json.load(open(os.path.join(HERE, 'words', '171912.large.json'), encoding='utf-8')):
    WORDS += [{'w': x['w'].strip(), 's': x['s'], 'e': x['e']} for x in s['words']]
# reprise du prix (« nous sommes sur un flan à… hop là… sur un flan à 4,20 € ») -> mots de la 2e prise recalés à la main
WORDS = [w for w in WORDS if not (41.0 <= w['s'] < 49.0)] + [
    {'w': 'Sur', 's': 46.70, 'e': 46.94}, {'w': 'un', 's': 46.94, 'e': 47.06}, {'w': 'flan', 's': 47.06, 'e': 47.36},
    {'w': 'à', 's': 47.36, 'e': 47.48}, {'w': '4,20', 's': 47.48, 'e': 48.2}, {'w': '€', 's': 48.2, 'e': 48.5},
    {'w': 'donc', 's': 48.85, 'e': 49.1}]
# recalages vus à la retranscription mot à mot (19/12)
FIX = {(234.14, 'Meilleur'): (235.30, 235.80), (131.26, 'pense'): (132.00, 132.10), (129.48, 'je'): (131.86, 132.00),
       (184.68, 'chacun'): (186.70, 187.00), (231.72, 'c'): (232.55, 232.62), (232.00, "'est"): (232.62, 232.84), (256.26, 'à'): (256.30, 256.62)}
for w in WORDS:
    for (s, txt), (a, b) in FIX.items():
        if abs(w['s'] - s) < 0.02 and w['w'].lower().startswith(txt.lower()): w['s'], w['e'] = a, b
# « c'est presque un… (pause) c'est presque un fondant » : Whisper étire « fondant » sur la pause -> 2e prise recalée
WORDS = [w for w in WORDS if not (161.1 <= w['s'] < 166)] + [
    {'w': "c'est", 's': 161.12, 'e': 161.46}, {'w': 'presque', 's': 161.46, 'e': 162.08}, {'w': 'un', 's': 162.08, 'e': 162.42},
    {'w': "c'est", 's': 164.72, 'e': 165.0}, {'w': 'presque', 's': 165.0, 'e': 165.12}, {'w': 'un', 's': 165.12, 'e': 165.3},
    {'w': 'fondant', 's': 165.3, 'e': 165.95}]
for w in WORDS:
    if abs(w['s'] - 182.68) < 0.02: w['s'], w['e'] = 182.18, 182.34          # « Moi, » (retranscription isolée)
WORDS.sort(key=lambda w: w['s'])

TRACK = json.load(open(os.path.join(HERE, 'track.json')))
REG = speech_regions(os.path.join(ROOT, 'public', AUD), -42, 0.08)      # énergie fine (queues de mots comprises)
REG2 = speech_regions(os.path.join(ROOT, 'public', AUD), -35, 0.12)     # vrais silences internes
INNER = 0.22
PROTECT = [(107.2, 108.0), (11.0, 11.5)]

T = 0.0
audio, video, inserts, subs, overlays, sfx = [], [], [], [], [], []

# ------------------------------------------------------------------ cadrages
FACE_Y = 0.36
FR = {'W': 1.0, 'M': 1.28, 'C': 1.6}
CYCLE = ['W', 'C', 'M', 'W', 'C', 'W', 'M']
_cyc = [0]

def face_at(t0, t1):
    pts = [o['face'] for o in TRACK if t0 - 0.2 <= o['t'] <= t1 + 0.2 and o['face'] and 0.12 < o['face'][2] < 0.35]
    if not pts: pts = [o['face'] for o in TRACK if abs(o['t'] - (t0 + t1) / 2) < 3 and o['face']]
    if not pts: return [0.46, 0.39]
    return [round(statistics.median(p[0] for p in pts), 3), round(statistics.median(p[1] for p in pts), 3)]

def next_frame(prev):
    while True:
        k = CYCLE[_cyc[0] % len(CYCLE)]; _cyc[0] += 1
        if k != prev: return k

# ------------------------------------------------------------------ découpe AU MOT
def region_of(t):
    for a, b in REG:
        if a - 0.02 <= t <= b + 0.02: return a, b
    return None

def pieces(t0, t1):
    ws = [w for w in WORDS if w['s'] >= t0 - 0.02 and w['s'] < t1]
    if not ws: return []
    groups = [[ws[0]]]
    for w in ws[1:]:
        prev = groups[-1][-1]
        # silence réel entre les deux mots (énergie) — Whisper étire parfois un mot sur une pause
        gap_a, gap_b = prev['e'], w['s']
        sil = [(max(a, prev['s']), min(b, w['e'])) for a, b in REG if b > prev['s'] and a < w['e']]
        hole = 0.0
        for (x0, x1), (y0, y1) in zip(sil, sil[1:]): hole = max(hole, y0 - x1)
        if w['s'] - prev['e'] > SIL_CUT or hole > SIL_CUT: groups.append([w])
        else: groups[-1].append(w)
    out = []
    for g in groups:
        a, b = g[0]['s'], g[-1]['e']
        ra = region_of(a + 0.03)
        a = (ra[0] - 0.03) if ra and a - ra[0] < 0.25 else a - 0.05
        rb = region_of(b - 0.03)
        b = max(b + 0.03, min(rb[1], b + 0.22) if rb else b) + TAIL
        a, b = max(a, t0 - 0.05), min(b, t1 + 0.12)
        if out and a - out[-1][1] < 0.08: out[-1][1] = b
        else: out.append([round(a, 3), round(b, 3)])
    # silences internes (énergie à -35 dB) > INNER retirés, sauf dans un mot étiré exprès (PROTECT : « caramé…lisé »)
    res = []
    for a, b in out:
        cur = a
        inner = [(x, y) for x, y in REG if y > a and x < b]
        for (x0, x1), (y0, y1) in zip(inner, inner[1:]):
            if y0 - x1 > INNER and not any(p0 <= x1 and y0 <= p1 for p0, p1 in PROTECT):
                res.append([cur, round(x1 + TAIL, 3)]); cur = round(y0 - 0.03, 3)
        res.append([cur, b])
    res = [r for r in res if r[1] - r[0] > 0.08]
    k = 0
    while k < len(res):          # morceau < 0,3 s = plan flash -> rattaché au voisin le plus proche (on garde le petit trou)
        if res[k][1] - res[k][0] < 0.3 and len(res) > 1:
            gl = res[k][0] - res[k - 1][1] if k else 9
            gr = res[k + 1][0] - res[k][1] if k + 1 < len(res) else 9
            if gl <= gr: res[k - 1][1] = res[k][1]
            else: res[k + 1][0] = res[k][0]
            res.pop(k); continue
        k += 1
    return res

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r"[^a-z0-9]", '', s)

def to_tl(table, t):
    for a, b, at in table:
        if t < a: return at
        if t <= b: return at + (t - a)
    a, b, at = table[-1]
    return at + (b - a)

def add_subs(spec, t0, t1, table):
    chunks = [c.strip() for c in spec.split('|') if c.strip()]
    toks, owner = [], []
    for ci, c in enumerate(chunks):
        for t in re.sub(r'\{[^}]*\}', '', c).lstrip('!').split():
            toks.append(t); owner.append(ci)
    ws = [w for w in WORDS if t0 - 0.05 <= w['s'] <= t1 + 0.05]
    A = [norm(t.replace('*', '')) for t in toks]
    B = [norm(w['w']) for w in ws]
    times = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size): times[blk.a + k] = ws[blk.b + k]['s']
    known = [(i, t) for i, t in enumerate(times) if t is not None]
    for i in range(len(times)):
        if times[i] is None:
            prev = max((k for k in known if k[0] < i), key=lambda k: k[0], default=(-1, t0))
            nxt = min((k for k in known if k[0] > i), key=lambda k: k[0], default=(len(times), t1))
            times[i] = prev[1] + (nxt[1] - prev[1]) * (i - prev[0]) / max(1, nxt[0] - prev[0])
    end_tl = table[-1][2] + table[-1][1] - table[-1][0]
    starts = [to_tl(table, times[owner.index(ci)]) for ci in range(len(chunks))]
    starts[0] = min(starts[0], table[0][2])
    for ci, c in enumerate(chunks):
        pop = c.startswith('!')
        emo = ''.join(re.findall(r'\{([^}]*)\}', c))
        body = re.sub(r'\{[^}]*\}', '', c).lstrip('!').split()
        hl, inside = [], False
        for k, t in enumerate(body):
            if t.startswith('*'): inside = True
            if inside: hl.append(k)
            if t.rstrip('!?.,').endswith('*'): inside = False
        body = [t.replace('*', '') for t in body]
        at = starts[ci]
        end = starts[ci + 1] if ci + 1 < len(chunks) else end_tl
        if end - at < 0.15: end = at + 0.15
        subs.append({'words': body, 'hl': hl, 'emoji': emo if at < EMOJI_UNTIL else '', 'pop': pop,
                     'at': round(at, 3), 'end': round(end, 3)})
    return [(norm(toks[i].replace('*', '')), to_tl(table, times[i])) for i in range(len(toks))]

def word_at(timed, w, after=-1.0):
    k = norm(w)
    r = [t for x, t in timed if x.startswith(k[:6]) and t > after]
    if not r: print('  ! ancre introuvable :', w)
    return r[0] if r else None

# ------------------------------------------------------------------ bruitages (calés sur leur pic d'énergie)
_peak = {}
def peak(src):
    if src not in _peak:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(ROOT, 'public', src), '-f', 's16le', '-ac', '1', '-ar', '8000', '-'],
                             capture_output=True).stdout
        x = np.abs(np.frombuffer(raw, np.int16).astype(float))
        env = np.convolve(x, np.ones(160) / 160, 'same')
        _peak[src] = float(np.argmax(env)) / 8000
    return _peak[src]

SFX = {'whoosh': 'sfx/mixkit/whoosh_fast.mp3', 'sweep': 'sfx/mixkit/sweep_fast.mp3', 'whoosh2': 'sfx/mixkit/whoosh_cine.mp3',
       'pop': 'sfx/pop_harry.wav', 'pop2': 'sfx/mixkit/pop_light.mp3', 'typing': 'sfx/mixkit/typing_short.wav',
       'impact': 'sfx/mixkit/impact_deep.mp3', 'sparkle': 'sfx/mixkit/sparkle.mp3', 'ding': 'sfx/ding.mp3',
       'boing': 'sfx/mixkit/boing.mp3', 'trombone': 'sfx/mixkit/trombone.mp3', 'kaching': 'sfx/kaching.wav',
       'zoom': 'sfx/mixkit/air_zoom.mp3', 'shutter': 'sfx/shutter.wav'}
def fx(name, t, vol=0.6, on_peak=True):
    src = SFX[name]
    at = t - (peak(src) if on_peak else 0.0)
    sfx.append({'src': src, 'at': round(max(0.0, at), 3), 'vol': vol, 'name': name})

# ------------------------------------------------------------------ une phrase
def say(t0, t1, spec, frame=None, move=None, punch=None, ins=None, ranges=None, tr=None, alt=True):
    """frame : cadrage du 1er morceau ; alt : alterner le cadrage à chaque coupe interne (zoom jump cut), sinon cadrage fixe ;
    move : (z_debut, z_fin) zoom PROGRESSIF continu sur toute la phrase (avant si fin > début, arrière sinon) ;
    punch : [(mot, facteur, secousse)] zoom sec (+ secousse) ; ins : [(mot|décalage, t_source, durée, cadrage)] B-roll recadré ;
    tr : transition d'entrée du 1er plan ('whip', 'flash')."""
    global T
    seg0 = T
    ps = []
    for a, b in (ranges or [(t0, t1)]): ps += pieces(a, b)
    if audio and ps and audio[-1]['in'] < ps[0][0] < audio[-1]['out']: ps[0][0] = audio[-1]['out']
    table = []
    prev = video[-1]['frame'] if video else None
    for k, (a, b) in enumerate(ps):
        audio.append({'src': AUD, 'in': a, 'out': b, 'at': round(T, 3), 'vol': 1.0})
        table.append((a, b, T))
        if k == 0: fr = frame if frame and frame != prev else next_frame(prev)
        elif alt and not move: fr = next_frame(prev)
        else: fr = prev
        fx_, fy_ = face_at(a, b)
        z = FR[fr]
        video.append({'src': SRC, 'in': a, 'at': round(T, 3), 'dur': round(b - a, 3), 'frame': fr,
                      'z0': z, 'z1': z, 'fx': fx_, 'fy': fy_, 'ty': FACE_Y})
        if k == 0 and tr: video[-1]['tr'] = tr
        prev = fr
        T += b - a
    timed = add_subs(spec, t0, t1, table) if spec else []
    clips = [v for v in video if v['at'] >= seg0 - 1e-6]
    if move:
        span = T - seg0
        for v in clips:
            v['z0'] = round(move[0] + (move[1] - move[0]) * (v['at'] - seg0) / span, 4)
            v['z1'] = round(move[0] + (move[1] - move[0]) * (v['at'] + v['dur'] - seg0) / span, 4)
            v['frame'] = 'P'
    for w, fac, shake in (punch or []):
        t = word_at(timed, w)
        if t is None: continue
        for v in video:
            if v['at'] <= t < v['at'] + v['dur']:
                v['punch'] = [round(t - v['at'] - 0.03, 3), fac]
                if shake: v['shake'] = round(t - v['at'], 3)
    for w, src_t, dur, frm in (ins or []):
        t = word_at(timed, w) if isinstance(w, str) else seg0 + w
        if t is None: continue
        d = min(dur, T - (t - 0.04))
        if T - (t - 0.04 + d) < 0.45: d = T - (t - 0.04)      # V3 : pas de bout de plan d'1-2 images après un insert
        if d < 0.5: continue                                   # insert trop court = flash -> supprimé
        inserts.append({'src': SRC, 'in': src_t, 'at': round(t - 0.04, 3), 'dur': round(d, 3), **frm})
    return seg0, T, timed

def action(a, b, frame='M', z=None, z1=None, focus=None, tr=None):
    """Action sans parole (il sent, la cuillère entre dans la bouche) : son direct gardé, cadrage FIXE ou zoom doux."""
    global T
    if audio and audio[-1]['in'] < a < audio[-1]['out']: a = audio[-1]['out']
    audio.append({'src': AUD, 'in': a, 'out': b, 'at': round(T, 3), 'vol': 1.0})
    f = focus or face_at(a, b)
    z0 = z or FR[frame]
    video.append({'src': SRC, 'in': a, 'at': round(T, 3), 'dur': round(b - a, 3), 'frame': frame,
                  'z0': z0, 'z1': z1 or z0, 'fx': f[0], 'fy': f[1], 'ty': FACE_Y})
    if tr: video[-1]['tr'] = tr
    T += b - a
    return T - (b - a)

FLAN = lambda z=2.1, fx=0.42, fy=0.74, z1=None: {'z0': z, 'z1': z1 or z, 'fx': fx, 'fy': fy, 'ty': 0.5}
BOX = {'z0': 1.3, 'z1': 1.3, 'fx': 0.5, 'fy': 0.6, 'ty': 0.5}

def chapter(text, anim, at, dur=1.6, sound=None, vol=0.55):
    overlays.append({'type': 'chapter', 'text': text, 'anim': anim, 'at': round(at, 3), 'dur': dur})
    if sound: fx(sound, at + (0.0 if sound in ('typing',) else 0.05), vol, on_peak=sound not in ('typing',))

# ================================================================ MONTAGE
# 1. HOOK — aucune animation (Harry V1 : « trop d'animation, on n'arrive pas à suivre ») : 3 plans fixes, coupes franches
POV = {'type': 'pov', 'at': 0.0, 'dur': 3.0, 'lines': ['Le meilleur flan', 'de Toulouse ?']}
overlays.append(POV)
say(21.58, 23.84, "On dit | que c'est *le meilleur* | de la *ville rose* {🌸}", frame='W', alt=False,
    ranges=[(21.58, 22.56), (23.22, 23.84)], ins=[(0.0, 121.0, 0.75, FLAN(2.2))])
say(24.26, 25.43, "Ah, *rose* | c'est *rose* ! {😂}", frame='M', alt=False,
    ins=[('cest', 24.6, 0.8, {'z0': 1.9, 'z1': 1.9, 'fx': 0.5, 'fy': 0.62, 'ty': 0.5})])
POV['dur'] = round(T, 3)

# 2. LUBIE + MAISON PILLON — whip d'entrée puis zoom progressif avant
s0, _, _ = say(5.88, 11.9, "En ce moment | j'ai une petite *lubie* | autour des *flans* | genre la *vanille* etc. | le côté *onctueux* | *crémeux* | bref je suis *fan*",
               frame='M')
s0, s1, tm = say(12.30, 15.4, "On m'a conseillé | de goûter le *flan* | de chez…", frame='C',
                ranges=[(12.30, 13.30), (14.44, 17.56)])
t = to_tl([(a['in'], a['out'], a['at']) for a in audio if a['at'] >= s0 - 1e-6], 16.02) - 0.05
overlays.append({'type': 'brand', 'at': round(t, 3), 'dur': 2.6, 'lines': ['MAISON', 'PILLON'], 'sub': 'Toulouse'})
fx('pop2', t + 0.05, 0.5)
say(246.5, 248.25, "Je suis parti | le prendre à *Capitole* {📍}", frame='W')     # V5 : plus d'insert (on lisait « onctueux » sur les lèvres)
say(18.74, 21.2, "Je sais pas | ce que ça vaut | mais j'en *attends beaucoup*", frame='M')

# 3. DÉBALLAGE + PRIX
say(28.44, 30.6, "On va *tester* ça", frame='W', alt=False, ranges=[(28.40, 28.90), (29.95, 30.6)])
s0, s1, tm = say(46.76, 48.62, "Sur un flan | !à *4,20 €*", frame='C', alt=False)
t = word_at(tm, '420')
overlays.append({'type': 'price', 'at': round(t - 0.02, 3), 'dur': 1.8, 'text': '4,20 €'})
fx('kaching', t - 0.02, 0.45, on_peak=False)
say(48.82, 53.7, "Donc on est | sur une *gamme* | *de prix* | plutôt *supérieure*", frame='W', ranges=[(48.82, 49.26), (50.42, 53.7)])

# 4. LE FLAN — zoom progressif sur le flan au « ça »
s0, s1, tm = say(54.2, 60.7, "Et le flan | il ressemble | à *ça* | il est *très joli*", frame='W', alt=False,
                ranges=[(54.55, 57.2), (59.6, 60.95)], ins=[('ressemble', 57.2, 9, FLAN(1.6, z1=2.0))])

# 5. LA CRÈME
s0, _, tm = say(70.35, 76.95, "Moi d'abord | j'aime bien *goûter* | chaque ingrédient | *séparément* | on peut commencer | par la *crème*",
    frame='M', ins=[('creme', 78.4, 1.2, FLAN(2.3, fx=0.4, fy=0.73))])
chapter('1. La crème', 'type', word_at(tm, 'creme') - 0.25, 1.9, 'typing', 0.35)
action(84.9, 85.88, 'W')                  # il sent la cuillère (V2 : l'action se voit, plan fixe)
say(85.9, 88.5, "On est sur | une odeur | très *vanillée*", frame='W', alt=False, punch=[('vanillee', 1.3, False)])   # V5 : zoom sur le « hmmm »
video[-1]['frame'] = 'W'
action(88.8, 89.7, 'C')                   # la cuillère entre dans la bouche
s0, s1, tm = say(98.4, 104.4, "Ah ouais | ça fait *plaisir* | Putain | c'est *super bon*", frame='W',
                 ranges=[(98.4, 98.9), (101.2, 104.4)], alt=False)
fx('ding', word_at(tm, 'super'), 0.5)

# 6. LE DESSUS
s0, _, tm = say(104.3, 108.8, "On va goûter | le *dessus* là | qui m'a l'air | un petit peu | *caramélisé* | j'ai l'impression", frame='M',
                ins=[('caramelise', 106.5, 1.4, FLAN(1.9, fx=0.42, fy=0.72, z1=2.4))])
chapter('2. Le dessus', 'pop', s0 + 0.1, 1.6)
action(111.9, 112.75, 'C')                 # bouchée du dessus
s0, s1, tm = say(119.3, 122.72, "Ah oui même | le *dessus* | est *vachement bon* | et en effet | *caramélisé*", frame='W')

# 7. LA PÂTE
s0, _, _ = say(124.98, 129.15, "Maintenant | on va goûter | juste la *pâte*", frame='C', ranges=[(124.98, 127.15), (128.40, 129.55)])
fx('pop2', s0 + 0.1, 0.5)
chapter('3. La pâte', 'slide', s0 + 0.1, 1.6)
say(131.86, 133.1, "Je pense qu'elle est | *faite maison* | la pâte", frame='W', ins=[('faite', 137.0, 1.2, FLAN(2.0, fx=0.48, fy=0.74))])
action(138.2, 139.0, 'M')                 # bouchée de la pâte
say(148.3, 154.2, "La *texture* | de la *pâte* | est *bonne* | mais au niveau | du *goût* | ça n'apporte pas | forcément | *grand-chose*",
    frame='C', move=(1.5, 1.0))
say(158.86, 166.1, "Ah ouais | dès que tu goûtes | c'est presque un | !*fondant*", frame='C', alt=False,
    ranges=[(158.86, 160.94), (164.6, 166.1)])

# 8. LES DEUX ÉCOLES
say(168.26, 178.9, "Il y a | *plusieurs écoles* | il y en a | qui disent | qu'un *fondant* | ça doit être | *bien dur* | il y en a | qui disent | au *contraire* | ça doit être | *onctueux* | presque *mousseux*",
    frame='W', ranges=[(168.26, 171.8), (175.44, 178.9)])
s0, s1, tm = say(182.08, 190.15, "Moi mon avis | est *très clair* | sur la question | chacun fait | comme il veut | moi je m'en *fiche* | franchement | disons | que c'est *bon*",
                 frame='M', punch=[('fiche', 1.18, False)])

# 9. VERDICT — flash + impact
s0, _, _ = say(209.94, 215.6, "C'est pas un flan | que tu vas | aller chercher | à la *boulangerie* | il a | sa *propre recette* | en fait", frame='W', tr='flash',
               ranges=[(209.94, 212.78), (214.3, 215.6)])
chapter('Le verdict', 'stamp', s0 + 0.1, 1.7)
say(218.36, 220.12, "Je pense que | la plupart des gens | vont *aimer*", frame='M')
s0, s1, tm = say(232.5, 234.2, "C'est *copieux* | par contre | !c'est *très copieux*", frame='C', punch=[('tres', 1.2, True)])
s0, s1, tm = say(235.2, 241.15, "Meilleur flan | de *Toulouse* ? | Je sais pas | il faut | que j'en goûte | *d'autres* en fait", frame='W', alt=False,
                 ranges=[(235.2, 236.5), (238.9, 241.15)])
s0, _, _ = say(256.2, 258.0, "À *très vite* | ciao ciao !", frame='C', alt=False)


# ------------------------------------------------------------------ contrôles
MIN_SUB = 0.32
subs.sort(key=lambda x: x['at'])
for x, y in zip(subs, subs[1:]):
    if y['at'] - x['at'] < MIN_SUB and y['end'] - (x['at'] + MIN_SUB) >= MIN_SUB:
        y['at'] = round(x['at'] + MIN_SUB, 3)
    x['end'] = min(x['end'], y['at'])
video.sort(key=lambda v: v['at'])
au = sorted(audio, key=lambda a: a['at'])
gaps = [(round(x['at'], 2), round(y['at'] - x['at'] - x['out'] + x['in'], 3)) for x, y in zip(au, au[1:])
        if y['at'] - (x['at'] + x['out'] - x['in']) > 0.02]
holes = [(round(x['at'] + x['dur'], 2), round(y['at'] - x['at'] - x['dur'], 3)) for x, y in zip(video, video[1:])
         if abs(y['at'] - x['at'] - x['dur']) > 0.02]
long_sub = [' '.join(s['words']) for s in subs if len(s['words']) > 4]
short = [(v['at'], v['dur']) for v in video if v['dur'] < 0.3]
import numpy as _np, subprocess as _sp
def music_bed(duration, out, src=os.path.join(ROOT, 'public', 'music', os.environ.get('PILLON_MUSIC', 'mixkit_808.mp3'))):
    SR = 48000
    x = _np.frombuffer(_sp.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                               capture_output=True, check=True).stdout, _np.float32).astype(_np.float64)
    n = int(duration * SR); x = _np.pad(x, (0, max(0, n - len(x))))[:n]
    t = _np.arange(n) / SR
    env = _np.full(n, 0.16)                                    # entre les phrases (actions)
    for a in audio:
        d = a['out'] - a['in']
        env[(t >= a['at'] - 0.05) & (t < a['at'] + d + 0.05)] = 0.075   # sous la voix : discrète
    r = int(0.25 * SR); env = _np.convolve(env, _np.ones(r) / r, mode='same')
    env[:int(0.3 * SR)] *= _np.linspace(0, 1, int(0.3 * SR))
    f = int(1.5 * SR); env[-f:] *= _np.linspace(1, 0, f)
    _sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', out],
            input=(x * env).astype(_np.float32).tobytes(), check=True)
MUSIC_ON = os.environ.get('PILLON_MUSIC') != 'none'
if MUSIC_ON:
    music_bed(T, os.path.join(ROOT, 'public', 'mix', 'pillon_music.wav'))
    sfx.insert(0, {'src': 'mix/pillon_music.wav', 'at': 0, 'vol': 1.0})
edl = {'fps': FPS, 'duration': round(T, 3), 'audio': audio, 'video': video, 'inserts': inserts, 'subs': subs,
       'overlays': overlays, 'sfx': sfx}
from mixdown import mixdown
if '--no-mix' not in sys.argv:
    g, L = mixdown(audio, sfx, T, os.path.join(ROOT, 'public', 'mix', 'pillon.wav'), lambda s: os.path.join(ROOT, 'public', s))
    print('mix :', L, 'LUFS')
edl['mix'] = 'mix/pillon.wav'
json.dump(edl, open(os.path.join(HERE, 'edl.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{T:.1f} s | {len(video)} plans + {len(inserts)} inserts | {T / (len(video) + len(inserts)):.2f} s/plan | {len(subs)} sous-titres | {len(sfx)} bruitages')
print('blancs audio > 20 ms :', gaps or 'aucun')
print('trous vidéo :', holes or 'aucun')
print('plans < 0,3 s :', short or 'aucun')
print('sous-titres > 4 mots :', long_sub or 'aucun')
