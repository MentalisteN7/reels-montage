import React from 'react';
import {
  AbsoluteFill, Audio, Easing, Freeze, Img, OffthreadVideo, Sequence, interpolate, spring,
  staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';
import {loadFont as loadSlab} from '@remotion/google-fonts/RobotoSlab';
import {loadFont as loadSans} from '@remotion/google-fonts/Montserrat';
import {loadFont as loadMono} from '@remotion/google-fonts/CourierPrime';
import edl from './edl.json';
import {InstaIntro} from '../10k/Annonce10k';

// TikTok Sans = police « Classique » de TikTok (libre, Google Fonts) — DA §6bis
const {fontFamily: TIKTOK} = loadFont('normal', {weights: ['600', '700', '800'], subsets: ['latin', 'latin-ext']});
const {fontFamily: SLAB} = loadSlab('normal', {weights: ['800'], subsets: ['latin']});

// ------------------------------------------------------------------ style (paramétrable, cf. DA §6bis)
export const STYLE = {
  subFont: TIKTOK,
  subWeight: 700,
  subSize: 64,            // petits mots
  subHlScale: 1.16,       // mots clés un peu plus gros
  subTop: 1190,           // ~62 % de 1920, hors zones d'UI Insta/TikTok
  subMaxWidth: 820,       // une seule ligne, marge pour like/comment
  hlColor: '#F0FF00',     // jaune exact mesuré sur le Kebab publié (RGB 240,255,0)
  titleTop: 250,          // titres surnoms ~13 % du haut (réf. Kebab)
  titleSize: 76,
  green: '#1E8449',
  red: '#C8102E',
  paper: '#F5F1E8',
  script: '"Segoe Script", "Brush Script MT", cursive',
  serif: '"Rockwell Extra Bold", "Rockwell", Georgia, serif',
};

type Edl = typeof edl;
const F = (s: number) => Math.round(s * edl.fps);

// ------------------------------------------------------------------ étiquette question = « bon de commande » du format Guest Interview (Alexis)
// arrive au centre avec le « ding », reste 0,7 s, puis file s'accrocher au rail en haut (Harry 19/12 : « à l'image de Guest Interview »)
const {fontFamily: GI_SANS} = loadSans('normal', {weights: ['800', '900'], subsets: ['latin', 'latin-ext']});
const {fontFamily: GI_MONO} = loadMono('normal', {weights: ['400', '700'], subsets: ['latin', 'latin-ext']});
const GI = {paper: '#F7EFEC', rose: '#5E1A24', ink: '#5E1A24', railY: 236};   // V3 : couleurs inversées (Harry)
const tcl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const zigzag = (n: number, h = 10) => {
  const pts: string[] = ['0% 0%', '100% 0%'];
  for (let i = n; i >= 0; i--) pts.push(`${(i / n) * 100}% calc(100% - ${i % 2 ? 0 : h}px)`);
  return `polygon(${pts.join(',')})`;
};
const Ticket: React.FC<{n: number; text: string}> = ({n, text}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const pop = spring({frame: f, fps, config: {damping: 11, stiffness: 190}});
  const up = interpolate(f, [22, 34], [0, 1], {...tcl, easing: Easing.inOut(Easing.cubic)});
  const out = interpolate(f, [durationInFrames - 6, durationInFrames], [0, 1], tcl);
  const W = 880;
  const sc = interpolate(up, [0, 1], [1, 0.66]) * (0.6 + 0.4 * pop);
  const x = interpolate(up, [0, 1], [(1080 - W) / 2, 60]);
  const y = interpolate(up, [0, 1], [700, GI.railY + 6]);
  const sway = up >= 1 ? Math.sin((f - 34) / 9) * 0.8 * Math.exp(-(f - 34) / 40) : 0;
  return (
    <>
      <div style={{position: 'absolute', left: 40, width: 640, top: GI.railY, height: 7, borderRadius: 4,
        background: 'linear-gradient(#d9d9d9,#8a8a8a)', boxShadow: '0 2px 4px rgba(0,0,0,0.4)', opacity: up * (1 - out)}} />
      <div style={{position: 'absolute', left: x, top: y, width: W, transformOrigin: '0 0',
        transform: `scale(${sc}) rotate(${sway + (1 - up) * -2}deg) translateY(${out * -260}px)`,
        opacity: Math.min(1, pop * 2) * (1 - out), filter: 'drop-shadow(0 8px 14px rgba(0,0,0,0.55)) drop-shadow(0 0 3px rgba(0,0,0,0.5))'}}>
        <div style={{background: GI.paper, padding: '26px 40px 44px', clipPath: zigzag(36), boxShadow: `inset 0 0 0 4px ${GI.rose}`}}>
          <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: GI_MONO, fontWeight: 700, fontSize: 32, color: GI.rose,
            letterSpacing: 2, borderBottom: `2px dashed ${GI.rose}`, paddingBottom: 10, marginBottom: 16}}>
            <span>BON N° {String(n).padStart(2, '0')}</span><span>QUESTION {n}</span>
          </div>
          <div style={{fontFamily: GI_SANS, fontWeight: 800, fontSize: 58, lineHeight: 1.12, color: GI.ink}}>{text}</div>
        </div>
      </div>
    </>
  );
};
export const ADRESSES10K_FRAMES = F(edl.duration);

// contour noir fin + légère ombre (comme les sous-titres TikTok)
const OUTLINE = (px: number) => {
  const d: string[] = [];
  for (let a = 0; a < 16; a++) {
    const r = (a / 16) * Math.PI * 2;
    d.push(`${(Math.cos(r) * px).toFixed(1)}px ${(Math.sin(r) * px).toFixed(1)}px 0 #000`);
  }
  return d.join(', ') + ', 0 4px 10px rgba(0,0,0,0.45)';
};

// ------------------------------------------------------------------ carton titre (DA §5 : papier froissé « qui bouge » + rouge, comme la série Kebab)
// Papier (réf. Kebab) : la texture reste 12 images, puis son reflet miroir 12 images, et ainsi de suite
const PaperFlip: React.FC<{children?: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  const mirror = Math.floor(f / 12) % 2 === 1;
  return (
    <AbsoluteFill style={{background: '#e9e9e7', overflow: 'hidden'}}>
      <Img src={staticFile('img/paper.jpg')} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover',
        transform: `${mirror ? 'scaleX(-1) ' : ''}scale(${1.02 + 0.0006 * f})`}} />
      {children}
    </AbsoluteFill>
  );
};
// Plat détouré : zoom/dézoom à l'apparition (image 1), puis rotation lente de ROT[0] à ROT[1] sur tout le carton
const POP = [0, 0.25, 0.62, 1.15, 1.08, 1.03, 1.0];
const ROT = [-4.5, 4.5];
const EMOJI = '"Segoe UI Emoji", "Noto Color Emoji", "Apple Color Emoji", sans-serif';
// Hors série : DA Kebab (papier qui bouge, sticker détouré, textes rouges) comme Marcello — type de resto / nom / ville
const TitleCard: React.FC = () => {
  const f = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const sc = f < POP.length ? POP[f] : 1;
  const rot = interpolate(f, [1, durationInFrames], ROT, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <PaperFlip>
      <AbsoluteFill style={{alignItems: 'center', paddingTop: 300, gap: 70}}>
        <Img src={staticFile('img/sticker_pitaya.png')} style={{width: 660, transform: `scale(${sc}) rotate(${rot}deg)`}} />
        <div style={{textAlign: 'center', color: STYLE.red}}>
          <div style={{fontFamily: 'Arial, sans-serif', fontSize: 62, lineHeight: 1.3}}>Thaï street food :</div>
          <div style={{fontFamily: SLAB, fontWeight: 800, fontSize: 140, lineHeight: 1.05}}>Pitaya</div>
          <div style={{fontFamily: SLAB, fontWeight: 800, fontSize: 72, lineHeight: 1.1}}>Toulouse</div>
        </div>
      </AbsoluteFill>
    </PaperFlip>
  );
};

// ------------------------------------------------------------------ carton résultat (DA §5 : papier, écriture rouge) + classement cumulé
const ResultCard: React.FC<{name: string; note: string; ranking: string[][]}> = ({name, note, ranking}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const pop = (t: number) => spring({frame: f - F(t), fps, config: {damping: 10, stiffness: 180}});
  const pNote = pop(0.35), pRank = pop(1.4);
  // léger zoom continu : le carton ne reste jamais figé entre deux apparitions (contrôle arrêts sur image)
  const z = 1 + 0.03 * f / Math.max(1, useVideoConfig().durationInFrames);
  return (
    <PaperFlip>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', gap: 30, transform: `scale(${z})`}}>
        <div style={{fontFamily: STYLE.script, fontSize: 150, color: STYLE.red, transform: 'rotate(-3deg)'}}>{name}</div>
        <div style={{fontFamily: STYLE.script, fontSize: 190, color: STYLE.red, transform: `scale(${pNote}) rotate(-2deg)`}}>
          {note}<span style={{fontSize: 110}}> / 10</span>
        </div>
        <div style={{marginTop: 70, opacity: Math.min(1, pRank * 1.5), transform: `translateY(${(1 - pRank) * 40}px)`,
          display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
          <div style={{fontFamily: SLAB, fontWeight: 800, fontSize: 64, color: STYLE.red}}>
            Classement <span style={{fontFamily: EMOJI}}>🎄</span>
          </div>
          {ranking.map(([rk, n, s]) => (
            <div key={rk} style={{fontFamily: STYLE.script, fontSize: 80, color: '#222'}}>
              {rk} : {n} <span style={{color: STYLE.red}}>{s}/10</span>
            </div>
          ))}
        </div>
      </AbsoluteFill>
    </PaperFlip>
  );
};

// ------------------------------------------------------------------ titres « surnoms » (DA §6, réf. Kebab)
// Sobre : blanc, contour noir fin (mesuré sur le Kebab publié), police type TikTok « Classique ».
// Chaque surnom a une entrée ET une sortie différentes des autres (animations simples type CapCut) :
//   in  : slide (glisse de la droite, italique + flou) | rise (monte en fondu) | type (machine à écrire)
//         | wipe (révélé de gauche à droite) | zoom (arrive de plus grand, flou → net)
//   out : slide (part à gauche) | rise (part vers le haut en fondu) | blur (se floute et disparaît)
//         | drop (descend en fondu) | shrink (rétrécit en fondu)
const NICK_IN = 8, NICK_OUT = 7;
const Nickname: React.FC<{lines: string[]; inAnim: string; outAnim: string}> = ({lines, inAnim, outAnim}) => {
  const f = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const e = (x: number) => 1 - Math.pow(1 - x, 3);
  const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const inLen = inAnim === 'type' ? 14 : inAnim === 'wipe' ? 10 : NICK_IN;
  const pi = e(interpolate(f, [0, inLen], [0, 1], cl));
  const po = interpolate(f, [durationInFrames - NICK_OUT, durationInFrames], [0, 1], cl);
  const q = po * po;
  let x = 0, y = 0, skew = 0, blur = 0, op = 1, sc = 1, clip: string | undefined;
  if (inAnim === 'slide') { x += (1 - pi) * 520; skew -= (1 - pi) * 14; blur += (1 - pi) * 8; }
  if (inAnim === 'rise') { y += (1 - pi) * 70; op *= pi; }
  if (inAnim === 'wipe') { clip = `inset(-20px ${(1 - pi) * 100}% -20px -20px)`; }
  if (inAnim === 'zoom') { sc *= 1 + (1 - pi) * 0.35; blur += (1 - pi) * 10; op *= pi; }
  if (outAnim === 'slide') { x -= q * 620; }
  if (outAnim === 'rise') { y -= po * 45; op *= 1 - po; }
  if (outAnim === 'blur') { blur += po * 12; op *= 1 - po; }
  if (outAnim === 'drop') { y += po * 50; op *= 1 - po; }
  if (outAnim === 'shrink') { sc *= 1 - po * 0.3; op *= 1 - po; }
  // machine à écrire : lettres révélées une à une sur les 2 lignes
  const total = lines.join('').length;
  const shown = inAnim === 'type' ? Math.floor(interpolate(f, [0, inLen], [0, total], cl)) : total;
  let used = 0;
  return (
    <div style={{position: 'absolute', top: STYLE.titleTop, left: 0, right: 0, textAlign: 'center', opacity: op, clipPath: clip,
      transform: `translate(${x}px, ${y}px) skewX(${skew}deg) scale(${sc})`, filter: blur > 0.2 ? `blur(${blur}px)` : undefined}}>
      {lines.map((l, i) => {
        const n = Math.max(0, Math.min(l.length, shown - used)); used += l.length;
        return (
          <div key={i} style={{fontFamily: TIKTOK, fontWeight: 700, fontSize: STYLE.titleSize, lineHeight: 1.1, color: '#fff',
            textShadow: OUTLINE(4)}}>
            {l.slice(0, n)}<span style={{opacity: 0}}>{l.slice(n)}</span>
          </div>
        );
      })}
    </div>
  );
};

// ------------------------------------------------------------------ sous-titres : 1 ligne, ≤ 4 mots, mots clés jaunes
const Sub: React.FC<{words: string[]; hl: number[]; emoji: string}> = ({words, hl, emoji}) => {
  // pas d'animation (Harry v3 : pas de zoom/dézoom) ; estimation de largeur -> réduction si la ligne dépasse (jamais de retour à la ligne)
  const est = words.reduce((acc, w, k) => acc + (w.length * 0.56 + 0.3) * STYLE.subSize * (hl.includes(k) ? STYLE.subHlScale : 1), 0);
  const fit = Math.min(1, STYLE.subMaxWidth / est);
  return (
    <div style={{position: 'absolute', top: STYLE.subTop, left: 0, right: 0, display: 'flex', flexDirection: 'column',
      alignItems: 'center', transform: `scale(${fit})`, transformOrigin: 'center top'}}>
      <div style={{whiteSpace: 'nowrap', fontFamily: STYLE.subFont, fontWeight: STYLE.subWeight, fontSize: STYLE.subSize,
        lineHeight: 1.2, color: '#fff', textShadow: OUTLINE(3.2), display: 'flex', alignItems: 'baseline', gap: '0.26em'}}>
        {words.map((w, k) => (
          <span key={k} style={hl.includes(k) ? {color: STYLE.hlColor, fontSize: STYLE.subSize * STYLE.subHlScale} : undefined}>{w}</span>
        ))}
      </div>
      {emoji ? <div style={{fontSize: 76, lineHeight: 1.1, marginTop: 6}}>{emoji}</div> : null}
    </div>
  );
};

// ------------------------------------------------------------------ plans : 'bw' = noir et blanc ; 'freeze' = arrêt sur image N&B après 0,35 s
const Shot: React.FC<{v: any}> = ({v}) => {
  const f = useCurrentFrame();
  const vid = <OffthreadVideo src={staticFile(v.src)} trimBefore={F(v.in)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />;
  if (v.fx === 'freeze') {
    const k = F(0.35);
    const on = f >= k;
    const g = interpolate(f, [k, k + 4], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return <AbsoluteFill style={{filter: `grayscale(${g}) contrast(${1 + 0.15 * g})`, transform: `scale(${on ? 1.06 + 0.002 * (f - k) : 1})`}}>
      {on ? <Freeze frame={k}>{vid}</Freeze> : vid}
      <AbsoluteFill style={{background: '#fff', opacity: interpolate(f, [k, k + 3], [0.7, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}} />
    </AbsoluteFill>;
  }
  return <AbsoluteFill style={v.fx === 'bw' ? {filter: 'grayscale(1) contrast(1.1) brightness(0.9)'} : undefined}>{vid}</AbsoluteFill>;
};

// ------------------------------------------------------------------ carte profil Instagram (DJ) : glisse du bas, style appli
const IgCard: React.FC<{o: any}> = ({o}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 14, stiffness: 170}});
  const out = interpolate(f, [durationInFrames - 5, durationInFrames], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', paddingTop: o.slot ? 690 : 290, opacity: out}}>
      <div style={{width: 900, zoom: 0.72, background: '#fff', borderRadius: 40, padding: '40px 44px', boxShadow: '0 30px 80px rgba(0,0,0,0.5)',
        transform: `translateY(${(1 - s) * 900}px) rotate(${(1 - s) * 6}deg)`, fontFamily: TIKTOK, color: '#000'}}>
        <div style={{fontWeight: 800, fontSize: 44, marginBottom: 26}}>{o.user}</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 40}}>
          <div style={{width: 210, height: 210, borderRadius: '50%', padding: 8, flexShrink: 0,
            background: 'conic-gradient(#feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75)'}}>
            <div style={{width: '100%', height: '100%', borderRadius: '50%', background: '#fff', padding: 6, boxSizing: 'border-box'}}>
              <Img src={staticFile(o.img)} style={{width: '100%', height: '100%', borderRadius: '50%', objectFit: 'cover'}} />
            </div>
          </div>
          <div>
            <div style={{fontWeight: 700, fontSize: 40}}>{o.name}</div>
            <div style={{fontSize: 34, marginTop: 8}}><b>{o.followers}</b> followers</div>
            <div style={{fontSize: 30, marginTop: 8, color: '#333'}}>{o.bio}</div>
          </div>
        </div>
        <div style={{marginTop: 30, height: 80, borderRadius: 18, background: '#0095F6', color: '#fff', fontWeight: 700, fontSize: 36,
          display: 'flex', alignItems: 'center', justifyContent: 'center'}}>Suivre</div>
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ étiquettes : partenaires (@…), prix, promos — pop sur papier blanc, texte rouge
const Tag: React.FC<{o: any}> = ({o}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 10, stiffness: 200}});
  const out = interpolate(f, [durationInFrames - 5, durationInFrames], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const lines: string[] = o.text.split('|');
  const big = o.style === 'price';
  return (
    <div style={{position: 'absolute', top: 300, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: out}}>
      <div style={{transform: `scale(${s}) rotate(${o.style === 'promo' ? -3 : -2}deg)`, background: '#fff', borderRadius: 28,
        padding: big ? '6px 50px' : '18px 40px', border: big ? `12px solid ${STYLE.red}` : undefined,
        boxShadow: '0 10px 30px rgba(0,0,0,0.35)', textAlign: 'center', color: STYLE.red, fontFamily: SLAB, fontWeight: 800}}>
        {lines.map((l, i) => <div key={i} style={{fontSize: big ? 170 : i === 0 ? (o.style === 'promo' ? 92 : 62) : 50, lineHeight: 1.15}}>{l}</div>)}
      </div>
    </div>
  );
};

export const Adresses10k: React.FC = () => {
  const e = edl as Edl;
  const ov = e.overlays as any[];
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {e.video.map((v, i) => (
        <Sequence key={`v${i}`} from={F(v.at)} durationInFrames={Math.max(1, F(v.at + v.dur) - F(v.at))} premountFor={20}>
          <Shot v={v} />
        </Sequence>
      ))}
      {ov.filter((o) => o.type === 'nickname').map((o, i) => (
        <Sequence key={`n${i}`} from={F(o.at)} durationInFrames={F(o.dur)}><Nickname lines={o.lines} inAnim={o.in} outAnim={o.out} /></Sequence>
      ))}
      {ov.filter((o) => o.type === 'insta').map((o, i) => (
        <Sequence key={`in${i}`} from={F(o.at)} durationInFrames={F(o.dur)}><InstaIntro hit={o.hit} /></Sequence>
      ))}
      {e.subs.map((s, i) => (
        <Sequence key={`s${i}`} from={F(s.at)} durationInFrames={Math.max(1, F(s.end) - F(s.at))}>
          <Sub words={s.words} hl={s.hl} emoji={s.emoji} />
        </Sequence>
      ))}
      {/* cartons plein écran au-dessus des sous-titres */}
      {ov.filter((o) => o.type === 'tag').map((o, i) => (
        <Sequence key={`g${i}`} from={F(o.at)} durationInFrames={Math.max(1, F(o.at + o.dur) - F(o.at))}><Tag o={o} /></Sequence>
      ))}
      {ov.filter((o) => o.type === 'ig').map((o, i) => (
        <Sequence key={`ig${i}`} from={F(o.at)} durationInFrames={Math.max(1, F(o.at + o.dur) - F(o.at))}><IgCard o={o} /></Sequence>
      ))}
      {ov.filter((o) => o.type === 'ticket').map((o, i) => (
        <Sequence key={`t${i}`} from={F(o.at)} durationInFrames={Math.max(1, F(o.at + o.dur) - F(o.at))}><Ticket n={o.n} text={o.text} /></Sequence>
      ))}
      {ov.filter((o) => o.type === 'title').map((o, i) => (
        <Sequence key={`o${i}`} from={F(o.at)} durationInFrames={F(o.at + o.dur) - F(o.at)}>
          <TitleCard />
        </Sequence>
      ))}
      {ov.filter((o) => o.type === 'result').map((o, i) => (
        <Sequence key={`r${i}`} from={F(o.at)} durationInFrames={F(o.at + o.dur) - F(o.at)}>
          <ResultCard name={o.name} note={o.note} ranking={o.ranking} />
        </Sequence>
      ))}
      {/* tout l'audio (VO, interviews, bruitages) = un seul mix à l'échantillon près (tools/mixdown.py) */}
      <Audio src={staticFile((e as any).mix)} />
    </AbsoluteFill>
  );
};
