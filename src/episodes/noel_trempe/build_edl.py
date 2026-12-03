"""Meilleur stand du marché de Noël — épisode 1 : Trempé (soupes + pain à tremper) — liste de montage (EDL) -> edl.json lu par la composition Remotion.
Secondes partout. Rushes = proxies 30 fps à vitesse réelle (temps source = temps du rush).

Règles de dynamisme (DA §8) appliquées automatiquement :
  - zones de parole détectées à l'énergie (tools/speech_regions.py) ; tout silence entre deux zones est COUPÉ
  - zones sans aucun mot reconnu par Whisper (« euh », souffle) = supprimées
  - chaque fin de zone (= fin de phrase / groupe) raccourcie de TRIM (≈ 1,5 image)
  - interviews : chaque coupe interne est cachée par un B-roll (plat, bouchée)
Sous-titres (DA §6bis) : découpe MANUELLE avec « | » (≤ 4 mots, 1 ligne, cohérente), *mot* = jaune, {emoji} = ligne à part
Usage : python src/episodes/noel_trempe/build_edl.py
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
VO = 'vo/noel_trempe_vo.wav'

import glob
def R(i):
    f = glob.glob(os.path.join(ROOT, 'public', 'rushes', 'noel_trempe', '*', f'20261202_{i}.mp4'))
    assert f, i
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
# la 2e prise « Avec le topping au comté et le pain aux oignons confits, c'était juste trop bon » (58,9–64,9 s)
# est fusionnée par Whisper avec la 1re (54,1–56,7) -> mots recalés à la main sur les zones de parole
_RETAKE = [('Avec', 60.45), ('le', 60.77), ('topping', 60.93), ('au', 61.21), ('comté', 61.45), ('et', 62.44), ('le', 62.6),
           ('pain', 62.75), ('aux', 63.07), ('oignons', 63.15), ('confits,', 63.4), ("c'était", 63.94), ('juste', 64.15),
           ('trop', 64.61), ('bon.', 64.78)]
VO_WORDS = [w for w in VO_WORDS if not (56.8 < w['s'] < 65.5)] + [{'w': w, 's': s, 'e': s + 0.2} for w, s in _RETAKE]
VO_WORDS.sort(key=lambda w: w['s'])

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
    t1 = max(t1, min(last + 0.08, nxt - 0.03))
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

# ================================================================ MONTAGE (100 % voix off, série « Meilleur stand du marché de Noël », DA Kebab)
POP = 'sfx/pop_harry.wav'

# 1. HOOK — marché + plats déjà testés (soupe, hot dog, galette), ~0,5 s/plan ; carton titre sur « premier épisode »
s0, s1, tm = vo(1.2, 4.5, "Je cherche | le *meilleur stand* | du *marché de Noël* {🎄} | et pour ce | premier *épisode*",
   shots=[(0, '201931', 1.0),        # V3 (Harry) : hot dog en 1er, Harry tire la langue
          (0.68, '194324', 9.0),     # les 3 soupes
          (0.68, '200705', 4.933)])  # V3 : +4 images, on voit plus longtemps le fromage dégouliner    # galette, fromage qui dégouline (le carton titre arrive juste après)
t_title = word_at(tm, 'premier') - 0.05
overlays.append({'type': 'title', 'at': round(t_title, 3), 'dur': 1.3})
sfx.append({'src': POP, 'at': round(t_title, 3), 'vol': 2.0})
vo(8.45, 10.9, "je teste | un tout *nouveau stand* | au concept | *réconfortant*",
   shots=[(0, '193553', 0.2), ('reconfortant', '193853', 6.8)])     # V2 : vue du stand, puis la louche qui verse

# 2. HARRY — selfie + surnom ; puis le marché
s0, s1, tm = vo(11.55, 13.75, "Moi c'est *Harry* | *l'influenceur* en *carton*", shots=[(0, '194533', 7.9)])
nickname(word_at(tm, 'influenceur') - 0.05, ["L'influenceur", 'en carton'], until=s1 + 0.9)
vo(14.35, 16.85, "et je m'engage | à vous trouver | des *meilleurs stands* | du *marché de Noël*",
   shots=[(0, '191645', 0.1), ('trouver', '185047', 0.4), ('meilleurs', '185134', 1.4), ('marche', '203532', 19.8)])     # V4 : cookie entamé, chocolat visible, devant le sapin (« 203353 » introuvable)

# 3. LE CONCEPT — « Chez Trempé » + 2e prise de « l'idée est de tremper… » (23,6 s ; la 1re à 19,9 s est écartée)
vo(18.4, 19.1, "Chez *Trempé*", shots=[(0, '193553', 1.5)])
vo(23.55, 26.75, "l'idée est de *tremper* | des morceaux | de *pain gourmands* | dans une *soupe* | bien *chaude*",
   shots=[(0, '194838', 5.0), ('pain', '194019', 0.2), ('soupe', '194122', 0.3)])     # V2 : pain dans la soupe, fromage visible
vo(27.06, 30.45, "Tout est *bio* | *fait maison* | et le stand | n'existe qu'au | *marché de Noël*",
   shots=[(0, '193730', 9.0), ('fait', '194026', 0.5), ('stand', '193544', 0.5)])

# 4. PRIX — chaque prix sur son panneau
s0, s1, tm = vo(31.85, 38.35, "Pour les *prix* | on est à *8€* | la soupe | à partir de *2€* | pour les *toppings* | et *3€* | pour le *pain*",
   shots=[(0, '193608', 0.9), ('2', '193608', 6.0), ('3', '193608', 12.4)])
sfx.append({'src': 'sfx/kaching.wav', 'at': round(word_at(tm, '8'), 3), 'vol': 0.45})   # Harry V1 : 1 seul ka-ching, moins fort

# 5. LES 3 COMBOS
vo(39.85, 42.4, "J'ai fait confiance | au *chef* | pour me préparer | ces *3 combos* gagnants",
   shots=[(0, '193807', 0.0), ('combos', '194324', 1.1)])

# 6. LES AMIS (Gouz & co, pas nommés)
vo(44.55, 48.95, "Mes *amis* ont préféré | la soupe à *l'oignon* | avec *canard* | en topping | et *tomate mozza* | pour le pain",
   shots=[(0, '194911', 1.6), ('oignon', '194133', 0.3), ('canard', '194007', 0.9), ('tomate', '194940', 0.3)])

# 7. HARRY — champignon, comté, oignons confits (2e prise 58,9–64,9)
vo(50.55, 53.4, "De mon côté | celle au *champignon* | était *incroyable*",
   shots=[(0, '194719', 4.4), ('champignon', '194152', 0.3), ('incroyable', '194533', 9.4)])
vo(60.4, 64.95, "Avec le topping | au *comté* | et le pain | aux *oignons confits* | c'était juste | *trop bon*",
   shots=[(0, '193807', 4.6), ('pain', '193807', 10.0), ('juste', '194838', 10.0)])

# 8. CONCLUSION
vo(66.9, 73.98, "*Merci* à ce | nouveau stand | pour la *découverte* | l'accueil était *top* | donc malgré le *prix* | je ne peux que | vous *conseiller* | de *tester*",
   shots=[(0, '193302', 3.6), ('accueil', '193853', 0.6), ('malgre', '194639', 2.5), (0.75, '194607', 5.0), ('conseiller', '195631', 9.6)])   # V2 : plus de panneau prix ; « Ahhh » à 10 s

# 9. CARTON RÉSULTAT — posé sur « 7,5 sur 10… premier du classement »
s0, s1, tm = vo(74.9, 78.2, "Ce sera un *7,5* | sur 10 | ce qui l'amène | au *premier* | du *classement*",
   shots=[(0, '194719', 23.0)])
t_res = s0          # V2 : +0,05 laissait 1 image du plan dessous (clignotement)
overlays.append({'type': 'result', 'at': round(t_res, 3), 'dur': round(s1 - t_res, 3),
                 'name': 'Trempé', 'note': '7,5', 'ranking': [['1er', 'Trempé', '7,5']]})
sfx.append({'src': 'sfx/paper.mp3', 'at': round(t_res, 3), 'vol': 0.5})
sfx.append({'src': 'sfx/ding.mp3', 'at': round(t_res + 0.35, 3), 'vol': 0.35})

# 10. TEASER — prochain stand (hot dog Papinette)
vo(79.0, 80.4, "À très vite | pour le *prochain stand*",
   shots=[(0, '201755', 0.2), ('prochain', '202115', 7.0)])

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
SRC = r'D:\Harrison\Influencer\Guest-Lunch\marche_de_noel_2026'
_VD = os.path.join(SRC, '01 PROJET', 'Adobe Premiere Pro Captured and Generated', 'marche_de_noel')
ORIG = {VO: os.path.join(_VD, 'Audio 2_2.wav')}
def resolve(src):
    if src in ORIG: return ORIG[src]
    o = os.path.join(SRC, '02 RUSHES', src.split('/')[-2], os.path.basename(src))     # rush original (pas le proxy)
    return o if os.path.exists(o) else os.path.join(ROOT, 'public', src)
if '--no-mix' not in sys.argv:
    g, L = mixdown(audio + BEDS, sfx, T, os.path.join(ROOT, 'public', 'mix', 'noel_trempe.wav'), resolve)
    print('mix :', L, 'LUFS | gains par source (dB) :', g)
edl['mix'] = 'mix/noel_trempe.wav'
json.dump(edl, open(os.path.join(HERE, 'edl.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{T:.1f} s | {len(video)} plans | {T / len(video):.2f} s/plan | '
      f'{sum(1 for v in video if v["at"] < 3)} plans < 3 s | {len(subs)} sous-titres | {len(audio)} morceaux audio')
print('blancs audio > 20 ms :', gaps or 'aucun')
print('trous/chevauchements video :', holes or 'aucun')
print('sous-titres > 4 mots :', long_sub or 'aucun')
print('ARRÊTS SUR IMAGE (plan > rush) :', frozen or 'aucun')
if frozen: sys.exit('⛔ plan plus long que son rush -> corriger avant de rendre')
