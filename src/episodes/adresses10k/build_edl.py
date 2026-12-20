"""Adresses pépites 10K — VO Harry (18/12) + réponses des abonnés — liste de montage (EDL) -> edl.json lu par la composition Remotion.
Secondes partout. Rushes = proxies 30 fps à vitesse réelle (temps source = temps du rush).

Règles de dynamisme (DA §8) appliquées automatiquement :
  - zones de parole détectées à l'énergie (tools/speech_regions.py) ; tout silence entre deux zones est COUPÉ
  - zones sans aucun mot reconnu par Whisper (« euh », souffle) = supprimées
  - chaque fin de zone (= fin de phrase / groupe) raccourcie de TRIM (≈ 1,5 image)
  - interviews : chaque coupe interne est cachée par un B-roll (plat, bouchée)
Sous-titres (DA §6bis) : découpe MANUELLE avec « | » (≤ 4 mots, 1 ligne, cohérente), *mot* = jaune, {emoji} = ligne à part
Usage : python src/episodes/adresses10k/build_edl.py
"""
import json, os, re, sys, unicodedata, difflib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from speech_regions import speech_regions

FPS = 30
TRIM = 0.07          # fin de phrase raccourcie (~2 images) — v3 : plus serré (0,09 mangeait « neuf », « dix »)
PAD_IN = 0.0         # attaque prise au ras (v3) ; négatif = mange les « Et » d'attaque
IV_DMIN = 0.15       # interviews : on ne coupe que les pauses >= 0,2 s (en dessous = respiration naturelle)
EMOJI_UNTIL = 5.0
VO = 'vo/adresses10k/vo.wav'

import glob
def R(code):
    """E/B = rushes soirée/backstage (recap10k), D = Pixel (PXL_…), I = interviews (soiree10k_itw)"""
    k, c = code[0], code[1:]
    pat = {'E': 'recap10k/2026121?_' + c, 'B': 'recap10k/2026120?_' + c, 'D': 'recap10k/PXL_*' + c, 'I': 'soiree10k_itw/20261210_' + c}[k]
    if k == 'B': pat = 'recap10k/202612??_' + c
    f = glob.glob(os.path.join(ROOT, 'public', 'rushes', pat + '.mp4'))
    assert len(f) == 1, (code, f)
    return os.path.relpath(f[0], os.path.join(ROOT, 'public')).replace(os.sep, '/')

_cache = {}
def regions(src, noise, dmin=0.12):
    k = (src, noise, dmin)
    if k not in _cache: _cache[k] = speech_regions(os.path.join(ROOT, 'public', src), noise, dmin)
    return _cache[k]

def words_of(name):
    w = []
    for s in json.load(open(os.path.join(HERE, 'words', name + '.words.json'), encoding='utf-8')):
        w += [{'w': x['w'].strip(), 's': x['s'], 'e': x['e']} for x in s['words']]
    return w

T = 0.0
audio, video, subs, overlays, sfx, cuts = [], [], [], [], [], []

# ------------------------------------------------------------------ découpe audio
def pieces(src, noise, wlist, t0, t1, dmin=0.12, trim=None, keep_all=False, merge=0.04, pad_in=PAD_IN):
    """Morceaux de parole utiles dans [t0, t1] : zones d'énergie contenant au moins un mot ; silences et « euh » retirés."""
    ws = [w for w in wlist if t0 - 0.05 <= w['s'] <= t1]
    out = []
    for a, b in regions(src, noise, dmin):
        a2, b2 = max(a, t0), min(b, t1)
        if b2 - a2 < 0.06: continue
        if not keep_all and not any(a2 - 0.10 <= w['s'] <= b2 for w in ws): continue   # aucun mot -> « euh » / bruit
        a2 = max(t0, a2 - pad_in) if a2 > t0 else t0
        b2 = b2 - (TRIM if trim is None else trim) if b2 < t1 else t1
        b2 = min(b2, t1)
        if out: a2 = max(a2, out[-1][1])           # deux zones ramenées sur t0 -> pas de son joué 2 fois
        if b2 - a2 < 0.04: continue
        if out and a2 - out[-1][1] < merge: out[-1][1] = max(out[-1][1], b2)
        else: out.append([a2, b2])
    return out

def place(src, ps, vol=1.0):
    """Pose les morceaux bout à bout à partir de T (aucun blanc). Retourne la table source->timeline."""
    global T
    table = []
    for k, (a, b) in enumerate(ps):
        audio.append({'src': src, 'in': round(a, 3), 'out': round(b, 3), 'at': round(T, 3), 'vol': vol})
        table.append((a, b, T))
        if k: cuts.append(T)
        T += b - a
    return table

def to_tl(table, t):
    """Temps source -> timeline (un temps tombé dans une coupe est ramené au morceau suivant)."""
    for a, b, at in table:
        if t < a: return at
        if t <= b: return at + (t - a)
    a, b, at = table[-1]
    return at + (b - a)

# ------------------------------------------------------------------ sous-titres
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r"[^a-z0-9]", '', s)

def add_subs(spec, wlist, t0, t1, table):
    """spec : « Les meilleures *pizzas* | de *Toulouse* {🍕} | ... ». Timing = mots Whisper alignés (difflib)."""
    chunks = [c.strip() for c in spec.split('|') if c.strip()]
    toks, owner = [], []
    for ci, c in enumerate(chunks):
        for t in re.sub(r'\{[^}]*\}', '', c).split():
            toks.append(t); owner.append(ci)
    ws = [w for w in wlist if t0 - 0.05 <= w['s'] <= t1 + 0.05]
    A = [norm(t.replace('*', '')) for t in toks]
    B = [norm(w['w']) for w in ws]
    times = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = ws[blk.b + k]['s']
    known = [(i, t) for i, t in enumerate(times) if t is not None]
    for i in range(len(times)):          # interpolation des mots non retrouvés
        if times[i] is None:
            prev = max((k for k in known if k[0] < i), key=lambda k: k[0], default=(-1, t0))
            nxt = min((k for k in known if k[0] > i), key=lambda k: k[0], default=(len(times), t1))
            times[i] = prev[1] + (nxt[1] - prev[1]) * (i - prev[0]) / max(1, nxt[0] - prev[0])
    end_tl = to_tl(table, t1)
    starts = [to_tl(table, times[owner.index(ci)]) for ci in range(len(chunks))]
    starts[0] = min(starts[0], to_tl(table, t0) + 0.0)
    for ci, c in enumerate(chunks):
        emo = ''.join(re.findall(r'\{([^}]*)\}', c))
        body = re.sub(r'\{[^}]*\}', '', c).split()
        hl, inside = [], False                     # *un mot* ou *plusieurs mots* = jaune
        for k, t in enumerate(body):
            if t.startswith('*'): inside = True
            if inside: hl.append(k)
            if t.rstrip('!?.,').endswith('*'): inside = False
        body = [t.replace('*', '') for t in body]
        at = starts[ci]
        end = starts[ci + 1] if ci + 1 < len(chunks) else end_tl
        if end - at < 0.15: end = at + 0.15
        subs.append({'words': body, 'hl': hl, 'emoji': emo if at < EMOJI_UNTIL else '',
                     'at': round(at, 3), 'end': round(end, 3)})
    return [(norm(toks[i].replace('*', '')), to_tl(table, times[i])) for i in range(len(toks))]


# ------------------------------------------------------------------ helpers
VO_WORDS = words_of('vo')
# reprises : les passages fusionnés par Whisper ont été retranscrits seuls et recalés dans words/vo.words.json

NICK_DUR = 2.7
NICK_ANIMS = [('slide', 'slide'), ('rise', 'rise'), ('type', 'blur'), ('wipe', 'drop'), ('zoom', 'shrink')]
def nickname(at, lines, until=None):
    k = sum(1 for o in overlays if o['type'] == 'nickname')
    a_in, a_out = NICK_ANIMS[k % len(NICK_ANIMS)]
    overlays.append({'type': 'nickname', 'at': round(at, 3), 'dur': round(min(NICK_DUR, (until or 1e9) - at), 3), 'lines': lines, 'in': a_in, 'out': a_out})

VO2 = None
VO2_WORDS = []

def vo(t0, t1, spec, shots=None, src=None):
    """Une phrase de VO (prise [t0, t1]), silences internes coupés, enchaînée sans blanc. Retourne (début, fin, mots datés)."""
    src = src or VO
    W = VO2_WORDS if src == VO2 else VO_WORDS
    for a, b in regions(src, -40):     # v6 : t0 (début Whisper) tombe 50–110 ms après l'attaque -> recaler sur le vrai début de parole
        if a < t0 <= b and t0 - a < 0.2: t0 = max(0.0, a - 0.02); break
    seg0 = T
    last = max((w['e'] for w in W if t0 - 0.05 <= w['s'] <= t1), default=t1)
    nxt = min((w['s'] for w in W if w['s'] > last - 0.01), default=1e9)
    t1 = max(t1, min(last + 0.08, nxt - 0.03, t1 + 0.25))   # fin Whisper parfois trop longue -> ne pas déborder sur la phrase suivante
    table = place(src, pieces(src, -40, W, t0, t1, trim=0.03, keep_all=True, merge=0.06, pad_in=0.0))   # Harry V1 : début lent -> 1-2 images de moins par blanc   # les prises ratées sont déjà exclues par [t0, t1]
    timed = add_subs(spec, W, t0, t1, table)
    if shots: anchored(seg0, T, timed, shots)
    return seg0, T, timed

def word_at(timed, w, after=-1.0):
    k = norm(w)
    r = [t for x, t in timed if k[:6] in x and t > after]
    if not r: print('  ! ancre introuvable / dépassée :', w)
    return r[0] if r else after

def anchored(seg0, seg1, timed, items):
    """items = [(ancre, rush, in)] : ancre = mot (le plan démarre sur ce mot) ou nombre (s après le début du plan précédent)."""
    starts, prev = [], seg0
    for k, (anc, rush, src_in) in enumerate(items):
        if k == 0: t = seg0
        elif isinstance(anc, str): t = max(prev + 0.35, word_at(timed, anc, prev) - 0.05)
        else: t = prev + anc
        starts.append(min(t, seg1)); prev = t
    MIN_SHOT = 0.4     # pas de plan flash : un plan trop court est absorbé par le précédent
    keep = list(range(len(items)))
    changed = True
    while changed:
        changed = False
        for j, k in enumerate(keep[1:], 1):
            nxt = starts[keep[j + 1]] if j + 1 < len(keep) else seg1
            if nxt - starts[k] < MIN_SHOT:
                keep.pop(j); changed = True; break
    items = [items[k] for k in keep]; starts = [starts[k] for k in keep]
    for k, (anc, rush, src_in) in enumerate(items):
        a = starts[k]; b = starts[k + 1] if k + 1 < len(items) else seg1
        if b - a > 0.05:
            video.append({'src': R(rush), 'in': round(src_in, 3), 'at': round(a, 3), 'dur': round(b - a, 3)})

def direct(rush, ranges, specs, vol=1.0):
    """Son direct face cam (« Et d'une ! ») : morceaux bruts [t0, t1], image synchrone."""
    wl = words_of(rush)
    seg0 = T
    for (t0, t1), spec in zip(ranges, specs):
        if T > seg0: cuts.append(T)
        tb = place(R(rush), [[t0, t1]], vol)
        add_subs(spec, wl, t0, t1, tb)
        video.append({'src': R(rush), 'in': round(t0, 3), 'at': round(tb[0][2], 3), 'dur': round(t1 - t0, 3)})
    return seg0, T

BEDS = []
def ambiance(seg0, seg1, vol=0.22):
    """Son d'ambiance synchrone : sous la VO, le son direct des plans affichés (foule, fanfare), très bas."""
    for v in video:
        a, b = max(seg0, v['at']), min(seg1, v['at'] + v['dur'])
        if b - a < 0.1: continue
        src_in = v['in'] + (a - v['at'])
        BEDS.append({'src': v['src'], 'in': round(src_in, 3), 'out': round(src_in + b - a, 3), 'at': round(a, 3), 'vol': vol})

POP = 'sfx/pop_harry.wav'
counter = []
def count(t, n, after=1.6):
    """Compteur affiché brièvement autour de chaque « Et de N » (Harry v2 : pas tout le temps) : n-1 puis n avec un pop."""
    a = t - 0.45
    overlays.append({'type': 'counter', 'at': round(a, 3), 'dur': round(t + after - a, 3), 'steps': [[0, n - 1], [round(t - a, 3), n]]})
    sfx.append({'src': POP, 'at': round(t, 3), 'vol': 1.2})


# ================================================================ MONTAGE (VO Audio 2_3.wav, 18/12)
# Prises VO : « Pour mes 10K… » 3,6 s (« favorites ») puis 8,6 s (« pépites ») -> la 2e ;
# « 3 semaines sans relâche… » 40,9 puis 47,8 s -> la 2e (la dernière).
def ov(kind, at, dur, **kw):
    overlays.append(dict(type=kind, at=round(at, 3), dur=round(dur, 3), **kw))

SPEECH = []
def V(*a, **k):
    r = vo(*a, **k); SPEECH.append((r[0], r[1], 'vo')); return r

def itw(rush, t0, t1, spec, noise=-32, cover=None, ranges=None):
    """Réponse d'interview en son direct, image synchrone. ranges = morceaux choisis à la main (silences coupés, mesurés
    à l'énergie + Whisper large-v3) ; cover = [(mot, rush, in, durée)] : B-roll posé par-dessus, le son continue."""
    wl = words_of(rush)
    seg0 = T
    ps = ranges or pieces(R(rush), noise, wl, t0, t1, dmin=0.25, trim=0.04)
    table = place(R(rush), ps)
    add_subs(spec, wl, t0, t1, table)
    for a, b, at in table:
        video.append({'src': R(rush), 'in': round(a, 3), 'at': round(at, 3), 'dur': round(b - a, 3)})
    SPEECH.append((seg0, T, 'itw'))
    for w, br, b_in, d in (cover or []):
        a = to_tl(table, w)
        for v in [v for v in video if v['at'] < a + d and v['at'] + v['dur'] > a]:
            video.remove(v)
            if v['at'] < a: video.append({**v, 'dur': round(a - v['at'], 3)})
            e = v['at'] + v['dur']
            if e > a + d: video.append({**v, 'in': round(v['in'] + a + d - v['at'], 3), 'at': round(a + d, 3), 'dur': round(e - a - d, 3)})
        video.append({'src': R(br), 'in': b_in, 'at': round(a, 3), 'dur': round(d, 3)})
    return seg0, T

def ticket(n, text):
    """Étiquette question (format Guest Interview) : affichée tant qu'ils répondent (Harry V2), dur fixée après la réponse."""
    o = dict(type='ticket', at=round(T, 3), dur=3.0, n=n, text=text); overlays.append(o)
    sfx.append({'src': 'sfx/ding.mp3', 'at': round(T, 3), 'vol': 0.5})
    return o

# 1. HOOK : la question
itw('I210531', 0.63, 2.62,   # V3 : +3 images, le « euh » d'attaque s'entendait encore
    "Pour un *date* | c'est quoi pour toi | la *meilleure adresse* ?")

# 2. VO soirée qui démarre
V(8.64, 13.36, "Pour mes *10K* | j'ai demandé | à mes *abonnés* | leurs *adresses pépites* | à *Toulouse*",
  shots=[(0, 'E201401', 0.4), ('abonnes', 'D313755', 0.3), ('pepites', 'E203003', 3.2)])
V(13.90, 16.32, "Mais avant | il fallait | les mettre *à l'aise*", shots=[(0, 'D416946', 4.0), ('fallait', 'E195837', 0.5), ('aise', 'E203304', 0.8)])
V(16.84, 18.58, "Et ça commence | par le *ventre*", shots=[(0, 'E192325', 0.8), ('ventre', 'E204711', 2.0)])

# 3. Interview bouffe
Q1 = ticket(1, 'Quelle note pour la soirée ?')
itw('I213107', 14.5, 17.45, "Et moi | je vais mettre | un *bon 9* | parce que la *bouffe* | *incroyable*")
itw('I213107', 20.2, 21.5, "On *recommande* | *fortement*")
Q1['dur'] = round(T - Q1['at'], 3)

# 4. VO tapas + DJs
V(20.26, 25.06, "L'*Annexe Saint-Georges* | nous a *régalés* | et nos *2 DJs* | ont mis le *feu* | toute la soirée",
  shots=[(0, 'E182606', 1.0), ('nous', 'E203603', 1.5), ('regales', 'E205414', 0.8), ('nos', 'E195443', 0.3), ('feu', 'E213209', 6.4), ('soiree', 'E221152', 9.0)])

# 5. Réponse date
Q0 = ticket(2, 'Pour un date, la meilleure adresse ?')
itw('I213533', 6.95, 17.9, "Moi je dirais | un bol de *sushi* | au *Yoshi* | et aller se poser | sur le quai | de la *Daurade* | au *coucher* de *soleil*",
    ranges=[[6.95, 7.9], [10.05, 11.3], [11.55, 12.45], [12.9, 15.85], [16.65, 17.8]])
itw('I213533', 20.75, 24.25, "Moi je vais | être *direct* | j'irai au *McDonald's* | de *Wilson*")
Q0['dur'] = round(T - Q0['at'], 3)

# 6. VO photobooth
V(26.28, 28.96, "Les *Toulousains* | se sont *éclatés* | surtout au *photobooth*",
  shots=[(0, 'E205424', 1.0), ('eclates', 'E211612', 1.5), ('photobooth', 'E203405', 1.5)])
V(29.92, 32.42, "On aurait dit | qu'ils avaient *5 ans* | mais c'était | très *mignon*",
  shots=[(0, 'E212436', 1.2), ('ans', 'E211520', 2.0), ('mignon', 'E205424', 5.6)])
V(34.16, 36.02, "Le moment était *idéal* | pour *demander*…", shots=[(0, 'E201401', 1.5)])   # V2 : 3.0 dépassait la fin du rush = freeze

# 6b. Harry pose la question (V2 : « trouve un moment où je le demande »)
Q2 = ticket(3, 'Le meilleur kebab de Toulouse ?')   # V5 : l'étiquette démarre quand Harry pose la question
itw('I210212', 4.03, 6.14, "C'est quoi pour vous | le meilleur *kebab* | de *Toulouse* ?", ranges=[[4.03, 6.14]])
# 7. Réponse gueule de bois
itw('I234732', 3.25, 11.5, "Au *Sable d'or* | mec ! | Avant, pendant, après | *Sable d'or* | Pendant la soirée | petit *Sable d'or* | Tacos de *viande* | *merguez tenders* | *sauce algérienne*",
    ranges=[[3.25, 4.72], [4.72, 9.55], [9.92, 11.5]])
Q2['dur'] = round(T - Q2['at'], 3)   # V2 : guacamole retiré (Harry)

# 8. VO t-shirts
V(38.74, 42.2, "Et bien sûr | on avait nos *t-shirts* | *incroyables*",
  shots=[(0, 'E205130', 0.6), ('incroyables', 'B173437', 95.1)])
V(47.80, 51.04, "*3 semaines* | sans relâche | à travailler le *logo* | pour qu'au final…",
  shots=[(0, 'B173759', 4.0), ('logo', 'D235844', 9.0)])   # Harry : « sans relâche » = moi qui bosse sur l'ordi
# silence de la musique juste avant la chute : on tient le dernier plan
GAP = 0.0   # V4 : plus de blanc avant la chute (Harry : « silence total »)
MUSIC_STOP = T

# 9. Chute
Q3 = ticket(4, 'Quelle note pour les tee shirts ?')
itw('I235129', 16.18, 21.74, "Qui ressemblent | à la fois | à une *salière* | à la fois | à une *beuteu* {😭} | Donc je dirais pas | *lequel c'est*", noise=-34)
Q3['dur'] = round(T - Q3['at'], 3)

# ------------------------------------------------------------------ musique d'ambiance (Mixkit « Feeling Happy ») : basse sous la parole
import numpy as np, subprocess as _sp
MUSIC = r'D:\Harrison\Influencer\Guest-Lunch\10k\03 MUSIQUE\mixkit_5_feeling_happy.mp3'
def music_bed(duration, out, start=0.0):
    SR = 48000
    x = np.frombuffer(_sp.run(['ffmpeg', '-v', 'error', '-ss', str(start), '-i', MUSIC, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                              capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    n = int(duration * SR); x = np.pad(x, (0, max(0, n - len(x))))[:n]
    t = np.arange(n) / SR
    env = np.full(n, 0.55)
    for a, b, k in SPEECH:
        env[(t >= a - 0.1) & (t < b + 0.1)] = 0.11 if k == 'vo' else 0.07     # prio à la VO (Harry)
    r = int(0.3 * SR); env = np.convolve(env, np.ones(r) / r, mode='same')
    env[t >= MUSIC_STOP] = 0.0                       # musique coupée net avant « beuteu »
    env[:int(0.15 * SR)] *= np.linspace(0, 1, int(0.15 * SR))
    _sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', out],
                   input=(x * env).astype(np.float32).tobytes(), check=True)
music_bed(T, os.path.join(ROOT, 'public', 'sfx', 'adresses10k_bed.wav'))
sfx.insert(0, {'src': 'sfx/adresses10k_bed.wav', 'at': 0, 'vol': 1.0})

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
# v6 : un plan qui dépasse la fin de son rush = ARRÊT SUR IMAGE (Harry, V5 : 0:23 et 0:26) -> on refuse
import subprocess
_dur = {}
def rush_dur(src):
    if src not in _dur:
        _dur[src] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                          os.path.join(ROOT, 'public', src)], capture_output=True, text=True).stdout)
    return _dur[src]
frozen = [f"{v['at']:.2f}s {os.path.basename(v['src'])} (in {v['in']} + {v['dur']} > {rush_dur(v['src']):.2f})"
          for v in video if v['in'] + v['dur'] > rush_dur(v['src']) - 0.04]

edl = {'fps': FPS, 'duration': round(T, 3), 'audio': audio + BEDS, 'video': video, 'subs': subs,
       'overlays': overlays, 'sfx': sfx}
# ------------------------------------------------------------------ mixage audio à l'échantillon (tools/mixdown.py)
from mixdown import mixdown
SRC = r'D:\Harrison\Influencer\Guest-Lunch\10k'
_VD = os.path.join(SRC, '01 PROJET', 'Adobe Premiere Pro Captured and Generated', '10k')
ORIG = {VO: os.path.join(_VD, 'Audio 2_3.wav')}
def resolve(src):
    if src in ORIG: return ORIG[src]
    sub = '02 RUSHES guest interview' if 'soiree10k_itw' in src else '02 RUSHES evenement'
    o = os.path.join(SRC, sub, os.path.basename(src))     # rush original (pas le proxy)
    if not os.path.exists(o): o = os.path.join(SRC, '02 RUSHES backstage', os.path.basename(src))
    if not os.path.exists(o): o = os.path.join(SRC, '02 RUSHES evenement', 'from_drive', os.path.basename(src))
    return o if os.path.exists(o) else os.path.join(ROOT, 'public', src)
if '--no-mix' not in sys.argv:
    g, L = mixdown(audio + BEDS, sfx, T, os.path.join(ROOT, 'public', 'mix', 'adresses10k.wav'), resolve)
    print('mix :', L, 'LUFS | gains par source (dB) :', g)
edl['mix'] = 'mix/adresses10k.wav'
json.dump(edl, open(os.path.join(HERE, 'edl.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{T:.1f} s | {len(video)} plans | {T / len(video):.2f} s/plan | '
      f'{sum(1 for v in video if v["at"] < 3)} plans < 3 s | {len(subs)} sous-titres | {len(audio)} morceaux audio')
print('blancs audio > 20 ms :', gaps or 'aucun')
print('trous/chevauchements video :', holes or 'aucun')
print('sous-titres > 4 mots :', long_sub or 'aucun')
print('ARRÊTS SUR IMAGE (plan > rush) :', frozen or 'aucun')
if frozen: sys.exit('⛔ plan plus long que son rush -> corriger avant de rendre')
