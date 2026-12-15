"""Soirée 10K « rien ne s'est passé comme prévu » — VO Harry + 2 interviews — liste de montage (EDL) -> edl.json lu par la composition Remotion.
Secondes partout. Rushes = proxies 30 fps à vitesse réelle (temps source = temps du rush).

Règles de dynamisme (DA §8) appliquées automatiquement :
  - zones de parole détectées à l'énergie (tools/speech_regions.py) ; tout silence entre deux zones est COUPÉ
  - zones sans aucun mot reconnu par Whisper (« euh », souffle) = supprimées
  - chaque fin de zone (= fin de phrase / groupe) raccourcie de TRIM (≈ 1,5 image)
  - interviews : chaque coupe interne est cachée par un B-roll (plat, bouchée)
Sous-titres (DA §6bis) : découpe MANUELLE avec « | » (≤ 4 mots, 1 ligne, cohérente), *mot* = jaune, {emoji} = ligne à part
Usage : python src/episodes/soiree10k/build_edl.py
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
VO = 'vo/soiree10k/vo.wav'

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

VO2 = 'vo/soiree10k/vo_court.wav'
VO2_WORDS = words_of('vo_court')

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
    table = place(src, pieces(src, -40, W, t0, t1, trim=-0.04, keep_all=True, merge=0.06, pad_in=0.03))   # les prises ratées sont déjà exclues par [t0, t1]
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

# ================================================================ MONTAGE (VO Harry 15/12 + 2 interviews)
# VO = Audio 2_1.wav. Prises : « J'ai organisé une soirée pour mes abonnés » 1,5 s puis 4,0 s -> la 2e ;
# « On a également failli ne jamais recevoir les t-shirts » 59,1 puis 66,8 s -> la 2e. Trous Whisper recalés à la main (words/vo).
def ov(kind, at, dur, **kw):
    overlays.append(dict(type=kind, at=round(at, 3), dur=round(dur, 3), **kw))

def fx_last(n, fx):
    for v in video[-n:]: v['fx'] = fx

SPEECH = []      # zones de parole (timeline) : la musique baisse dessous
def V(*a, **k):
    r = vo(*a, **k); SPEECH.append((r[0], r[1], 'vo')); return r

# 1. HOOK
h0, h1, tm = V(4.0, 6.15, "J'ai organisé | une *soirée* | pour mes *abonnés*",
   shots=[(0, 'E201401', 0.4), (0.45, 'D313755', 0.3), (0.45, 'E212436', 5.5), (0.45, 'D416946', 4.3), (0.4, 'E221410', 19.0)])
HOOK_SFX = [h0, None]            # 2 sons du hook : à poser quand Harry aura envoyé la vidéo de référence
a, b, tm = V(6.75, 8.35, "et *rien* | ne s'est passé | *comme prévu*", shots=[(0, 'D342042', 1.2)])
HOOK_SFX[1] = a
sfx.append({'src': 'sfx/hook_son1.wav', 'at': 0.0, 'vol': 1.0})      # sons du hook repris de la réf. TikTok (isolés avec Demucs)
sfx.append({'src': 'sfx/hook_son2.wav', 'at': round(a - 0.03, 3), 'vol': 1.0})
fx_last(1, 'freeze')             # arrêt sur image + noir et blanc pendant « rien ne s'est passé comme prévu »

# 2. 10 000 ABONNÉS -> la plus grosse soirée
a, b, tm = V(10.05, 12.4, "J'ai eu | les *10 000* | dernièrement", shots=[(0, 'E201401', 2.0)])
ov('insta', a - 0.1, b - a + 0.2, hit=round(b - a - 0.45, 3))      # le compteur finit avec la phrase (ne cache plus la suite)
V(13.05, 14.75, "et je voulais faire | la *plus grosse soirée* | de ma *vie*",
  shots=[(0, 'E191753', 0.6), ('grosse', 'E213209', 6.4)])
V(15.8, 17.35, "Personne | ne m'avait *prévenu* | de ce qui m'attendait", shots=[(0, 'B173759', 5.0)])

# 3. LE RESTO
a, b, tm = V(21.35, 30.25, "Déjà | trouver un *resto* | qui accepte | une *privatisation* | pour *70 personnes* | avec une *formule* | à *10 €* | c'est juste | *impossible*",
  shots=[(0, 'E182606', 1.0), ('resto', 'B122114', 1.5), ('privatisation', 'E201401', 1.0), ('personnes', 'D313755', 0.5),
         ('formule', 'E203003', 3.2), ('impossible', 'B172204', 1.7)])
ov('tag', word_at(tm, '10'), 1.4, text='10 €', style='price')
a, b, tm = V(32.3, 36.65, "Mais l'*Annexe Saint-Georges* | m'a fait *confiance* | et ils nous ont | *littéralement régalés*",
  shots=[(0, 'I213107', 2.0), ('confiance', 'E205414', 1.0), ('ils', 'E204701', 0.6), ('regale', 'E212436', 5.3)])
ov('tag', a + 0.1, 2.2, text='@lannexestgeorges')
s0 = T
direct('I213107', [(14.5, 17.45), (20.2, 21.5)], ["Et moi | je vais mettre | un *bon 9* | parce que la *bouffe* | *incroyable*", "On *recommande* | *fortement*"])
SPEECH.append((s0, T, 'itw'))

# 4. LE DJ
V(38.4, 38.95, "Ensuite", shots=[(0, 'E191753', 0.2)])          # « notre DJ a eu » 1re prise (39,7) écartée : dit 2 fois
V(41.55, 45.1, "notre *DJ* a eu | un *imprévu* | *3 jours* avant | l'événement | j'ai vraiment cru | que c'était *fini*",
  shots=[(0, 'E191753', 0.75), ('jours', 'B173759', 1.5), ('cru', 'B172204', 3.4)])
a, b, tm = V(46.85, 52.65, "Mais *Rorenu* | et *Salem* | m'ont littéralement | *sauvé* | et ont fait | à eux 2 | une *prestation* | *de malade*",
  shots=[(0, 'E221152', 9.0), ('sauve', 'E213209', 7.0), ('prestation', 'E221152', 12.0)])
_s = word_at(tm, 'salem'); _e = word_at(tm, 'sauve') + 0.4
ov('ig', a + 0.05, _e - a - 0.05, slot=0, user='_rorenu_', name='RORĒNUU23', img='img/soiree10k/av_rorenu.jpg', followers='949', bio='DJ chez @electronyx31')
ov('ig', _s - 0.05, _e - _s + 0.05, slot=1, user='salemisnotfunny_aka_o2r', name='Salem/Odil 2 Rave', img='img/soiree10k/av_salem.jpg', followers='253', bio='🧠 Cerveau TDAH · MUSIKA')
V(54.3, 57.7, "J'ai arrêté de compter | les *remerciements* | que j'ai reçus | à croire | c'est *moi* | qui ai *mixé*",
  shots=[(0, 'E221152', 0.3)])
fx_last(1, '')

# 5. LES TEE-SHIRTS
V(69.0, 73.05, "On a également | *failli* ne jamais | recevoir | les *t-shirts* | on a vraiment *galéré* | à se mettre d'accord | sur le *design*",
  shots=[(0, 'B173437', 47.5), ('recevoir', 'B111255', 0.6), ('galere', 'B173437', 95.1)])
a, b, tm = V(73.95, 78.8, "*Heureusement* | *Floc Flex Studio* | ont été *hyper réactifs* | et j'ai été *livré* | le jour même | à *13h*",
  shots=[(0, 'B173437', 97.0), ('reactifs', 'E193012', 0.1), ('livre', 'B111255', 1.4), ('13h', 'B173845', 26.3)])
ov('tag', word_at(tm, 'floc') - 0.05, 2.4, text='@flocflexstudio82')
a, b, tm = V(81.55, 92.15, "C'est du | *100 % coton* | et ils ont | *20 %* de réduction | jusqu'au *31 janvier* | et *10 %* cumulables | jusqu'au 31 décembre | avec le code promo | *GUESTLUNCH*",
  shots=[(0, 'E205130', 0.6), ('reduction', 'D235844', 9.0), ('cumulables', 'B173845', 52.7), ('code', 'B173437', 95.5)])
ov('tag', word_at(tm, '20') - 0.05, word_at(tm, 'et', word_at(tm, 'janvier')) - word_at(tm, '20') + 0.05, text='-20 %|jusqu\'au 31 janvier', style='promo')
_c = word_at(tm, '10', word_at(tm, 'janvier'))
ov('tag', _c - 0.05, b - _c + 0.05, text='-10 % cumulables|code GUESTLUNCH', style='promo')
s0 = T
direct('I235129', [(10.9, 12.95), (38.0, 38.95)], ["Et on a eu | de *magnifiques* | *t-shirts*", "Les t-shirts | sont *incroyables*"])
SPEECH.append((s0, T, 'itw'))

# 6. LE PHOTOBOOTH
V(94.2, 99.2, "Autant dire | que j'ai *peu dormi* | mais ça | ne se voit | même pas | sur les *photos* | prises avec le *photobooth* | que j'ai fait venir",
  shots=[(0, 'B173759', 11.0), ('voit', 'E212436', 1.2), ('photobooth', 'E203424', 1.9)])
a, b, tm = V(102.45, 106.2, "*Valentin* | vient avec son *matos* | gère l'*installation* | et l'*animation* | du stand",
  shots=[(0, 'E205424', 2.6), ('installation', 'E203405', 1.5), ('animation', 'E205424', 5.6)])
ov('tag', a + 0.05, 2.0, text='@vaalnatiion')

# 7. FIN
V(107.3, 111.4, "*Bref* | tous ces *imprévus* | ne sont *rien* comparé | au fait que | je n'ai pas eu | *le temps* | de *manger*",
  shots=[(0, 'E221604', 2.0), ('fait', 'E205414', 1.0), ('manger', 'E204701', 0.6)])
V(113.5, 115.7, "alors que c'est | *littéralement* | l'*essence même* | de ma page", shots=[(0, 'E221604', 8.4)])
a, b, tm = V(118.2, 120.85, "*Merci* | à tout le monde | et j'ai vraiment *hâte* | de notre *prochain événement* {✨}",
  shots=[(0, 'D313755', 0.6), ('hate', 'D503663', 7.6)])
END_TAIL = 0.0                      # la photo du trophée reste, la musique remonte
video[-1]['dur'] = round(video[-1]['dur'] + END_TAIL, 3)
T += END_TAIL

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
        env[(t >= a - 0.1) & (t < b + 0.1)] = 0.16 if k == 'vo' else 0.08
    r = int(0.3 * SR); env = np.convolve(env, np.ones(r) / r, mode='same')
    fade = int(1.2 * SR); env[-fade:] *= np.linspace(1, 0, fade)
    env[:int(0.15 * SR)] *= np.linspace(0, 1, int(0.15 * SR))
    _sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', out],
                   input=(x * env).astype(np.float32).tobytes(), check=True)
music_bed(T, os.path.join(ROOT, 'public', 'sfx', 'soiree10k_bed.wav'))
sfx.insert(0, {'src': 'sfx/soiree10k_bed.wav', 'at': 0, 'vol': 1.0})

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
ORIG = {VO: os.path.join(_VD, 'Audio 2_1.wav'), VO2: os.path.join(_VD, 'Audio 2.wav')}
def resolve(src):
    if src in ORIG: return ORIG[src]
    sub = '02 RUSHES guest interview' if 'soiree10k_itw' in src else '02 RUSHES evenement'
    o = os.path.join(SRC, sub, os.path.basename(src))     # rush original (pas le proxy)
    if not os.path.exists(o): o = os.path.join(SRC, '02 RUSHES backstage', os.path.basename(src))
    if not os.path.exists(o): o = os.path.join(SRC, '02 RUSHES evenement', 'from_drive', os.path.basename(src))
    return o if os.path.exists(o) else os.path.join(ROOT, 'public', src)
if '--no-mix' not in sys.argv:
    g, L = mixdown(audio + BEDS, sfx, T, os.path.join(ROOT, 'public', 'mix', 'soiree10k.wav'), resolve)
    print('mix :', L, 'LUFS | gains par source (dB) :', g)
edl['mix'] = 'mix/soiree10k.wav'
json.dump(edl, open(os.path.join(HERE, 'edl.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{T:.1f} s | {len(video)} plans | {T / len(video):.2f} s/plan | '
      f'{sum(1 for v in video if v["at"] < 3)} plans < 3 s | {len(subs)} sous-titres | {len(audio)} morceaux audio')
print('blancs audio > 20 ms :', gaps or 'aucun')
print('trous/chevauchements video :', holes or 'aucun')
print('sous-titres > 4 mots :', long_sub or 'aucun')
print('ARRÊTS SUR IMAGE (plan > rush) :', frozen or 'aucun')
if frozen: sys.exit('⛔ plan plus long que son rush -> corriger avant de rendre')
