import React from 'react';
import {
  AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, spring, Easing,
  staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';
import {loadFont as loadSlab} from '@remotion/google-fonts/RobotoSlab';
import edl from './edl.json';

// Review face cam (Maison Pillon) : un seul rush 4K, « zoom jump cuts », push lents, punchs et gros plans recadrés
const {fontFamily: TIKTOK} = loadFont('normal', {weights: ['600', '700', '800'], subsets: ['latin', 'latin-ext']});
const {fontFamily: SLAB} = loadSlab('normal', {weights: ['500', '800'], subsets: ['latin']});

export const STYLE = {
  subFont: TIKTOK, subWeight: 700, subSize: 64, subHlScale: 1.16,
  subTop: 1190, subMaxWidth: 780, hlColor: '#F0FF00',
  titleTop: 250, titleSize: 84, red: '#C8102E',
  punchFrames: 4,          // durée du zoom sec (images)
};

const W = 1080, H = 1920;
const F = (s: number) => Math.round(s * edl.fps);
export const PILLON_FRAMES = F(edl.duration);
const EMOJI = '"Noto Color Emoji", "Segoe UI Emoji", "Apple Color Emoji", sans-serif';

const OUTLINE = (px: number) => {
  const d: string[] = [];
  for (let a = 0; a < 16; a++) {
    const r = (a / 16) * Math.PI * 2;
    d.push(`${(Math.cos(r) * px).toFixed(1)}px ${(Math.sin(r) * px).toFixed(1)}px 0 #000`);
  }
  return d.join(', ') + ', 0 4px 10px rgba(0,0,0,0.45)';
};

// ------------------------------------------------------------------ plan recadré : zoom z0 -> z1 (+ punch), point (fx, fy) ramené en (0,5 ; ty)
type Clip = {src: string; in: number; at: number; dur: number; z0: number; z1: number; fx: number; fy: number; ty: number;
  frame?: string; punch?: number[]; shake?: number; tr?: string};
const Framed: React.FC<{c: Clip}> = ({c}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, F(c.dur));
  const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  // zoom progressif continu sur une phrase (frame 'P') = linéaire (pas d'à-coup aux coupes) ; sinon doux
  let s = interpolate(f, [0, n], [c.z0, c.z1], {...cl, easing: c.frame === 'P' ? undefined : Easing.inOut(Easing.quad)});
  if (c.punch) {
    const p0 = F(c.punch[0]);
    s *= interpolate(f, [p0, p0 + STYLE.punchFrames], [1, c.punch[1]], {...cl, easing: Easing.out(Easing.cubic)});
  }
  let dx = 0, dy = 0, blur = 0, rot = 0;
  if (c.tr === 'whip') {               // whip pan : arrive de la droite, flou de mouvement, 7 images
    const p = Easing.out(Easing.cubic)(interpolate(f, [0, 7], [0, 1], cl));
    s *= 1 + (1 - p) * 0.6; dx = (1 - p) * W * 0.45; blur = (1 - p) * 30;   // V2 : zoom + glissé SANS bord noir (le décalage reste dans l'image agrandie)
  }
  if (c.shake !== undefined) {         // secousse sur la réaction (amortie, 9 images)
    const k = f - F(c.shake);
    if (k >= 0 && k < 9) { const amp = (1 - k / 9) * 18; dx += Math.sin(k * 2.7) * amp; dy += Math.cos(k * 3.3) * amp * 0.7; rot = Math.sin(k * 2.1) * (1 - k / 9) * 1.2; }
  }
  s = Math.max(1, s);
  const tx = Math.min(0, Math.max(W * (1 - s), 0.5 * W - s * c.fx * W + dx));
  const ty = Math.min(0, Math.max(H * (1 - s), c.ty * H - s * c.fy * H + dy));
  const flash = c.tr === 'flash' ? interpolate(f, [0, 5], [0.95, 0], cl) : 0;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <div style={{position: 'absolute', width: W, height: H, transformOrigin: '0 0',
        transform: `translate(${tx}px, ${ty}px) scale(${s}) rotate(${rot}deg)`, filter: blur > 0.3 ? `blur(${blur}px)` : undefined}}>
        <OffthreadVideo src={staticFile(c.src)} trimBefore={F(c.in)} muted style={{width: W, height: H, objectFit: 'cover'}} />
      </div>
      {flash > 0 ? <AbsoluteFill style={{background: '#fff', opacity: flash}} /> : null}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ chapitres : une animation différente chacun (type, pop, slide, stamp)
const Chapter: React.FC<{text: string; anim: string}> = ({text, anim}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const out = interpolate(f, [durationInFrames - 6, durationInFrames], [0, 1], cl);
  let shown = text, sc = 1, x = 0, rot = -3, op = 1 - out, blur = 0;
  if (anim === 'type') shown = text.slice(0, Math.floor(interpolate(f, [0, 14], [1, text.length], cl)));
  if (anim === 'pop') sc = spring({frame: f, fps, config: {damping: 8, stiffness: 220}});
  if (anim === 'slide') { const p = Easing.out(Easing.cubic)(interpolate(f, [0, 8], [0, 1], cl)); x = -(1 - p) * 700; blur = (1 - p) * 14; }
  if (anim === 'stamp') { const p = Easing.out(Easing.back(2.2))(interpolate(f, [0, 7], [0, 1], cl)); sc = 2.4 - 1.4 * p; op *= Math.min(1, f / 3); rot = -6; }
  if (out > 0) { sc *= 1 - out * 0.25; x += anim === 'slide' ? out * 700 : 0; }
  return (
    <div style={{position: 'absolute', top: 300, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: op}}>
      <div style={{background: anim === 'stamp' ? STYLE.red : '#fff', color: anim === 'stamp' ? '#fff' : '#111', borderRadius: 20, padding: '8px 34px',
        fontFamily: TIKTOK, fontWeight: 800, fontSize: 78, lineHeight: 1.15, whiteSpace: 'pre', boxShadow: '0 8px 24px rgba(0,0,0,0.35)',
        transform: `translateX(${x}px) scale(${sc}) rotate(${rot}deg)`, filter: blur > 0.3 ? `blur(${blur}px)` : undefined}}>
        {shown}<span style={{opacity: 0}}>{text.slice(shown.length)}</span>
      </div>
    </div>
  );
};


// ------------------------------------------------------------------ enseigne (V3) : carte crème, lettres espacées, filets, entrée douce
const Brand: React.FC<{lines: string[]; sub?: string}> = ({lines, sub}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const inn = spring({frame: f, fps, config: {damping: 16, stiffness: 140}});
  const out = interpolate(f, [durationInFrames - 7, durationInFrames], [0, 1], cl);
  const rule = interpolate(f, [4, 16], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const subOp = interpolate(f, [10, 18], [0, 1], cl);
  return (
    <div style={{position: 'absolute', top: 840, left: 0, right: 0, display: 'flex', justifyContent: 'center',
      opacity: (1 - out) * Math.min(1, inn * 1.4), transform: `translateY(${(1 - inn) * 40 - out * 20}px)`}}>
      <div style={{background: '#FBF5EA', color: '#2B1D12', borderRadius: 10, padding: '26px 56px 22px', textAlign: 'center',
        boxShadow: '0 14px 36px rgba(0,0,0,0.35)', border: '3px solid #2B1D12', outline: '2px solid #FBF5EA', outlineOffset: -12}}>
        {lines.map((l, i) => (
          <div key={i} style={{fontFamily: SLAB, fontWeight: i ? 800 : 500, fontSize: i ? 104 : 46, letterSpacing: i ? 10 : 22,
            lineHeight: 1.05, marginLeft: i ? 10 : 22}}>{l}</div>
        ))}
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, marginTop: 10}}>
          <div style={{height: 3, width: 90 * rule, background: '#B8862F'}} />
          <div style={{fontFamily: TIKTOK, fontWeight: 700, fontSize: 34, letterSpacing: 4, color: '#B8862F', opacity: subOp}}>{sub}</div>
          <div style={{height: 3, width: 90 * rule, background: '#B8862F'}} />
        </div>
      </div>
    </div>
  );
};
// ------------------------------------------------------------------ hook « POV » (DA §14 : texte noir gras, boîtes blanches arrondies, présent dès l'image 1, sortie en fondu)
const Pov: React.FC<{lines: string[]}> = ({lines}) => {
  const f = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const op = interpolate(f, [durationInFrames - 6, durationInFrames], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 260, left: 0, right: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 0, opacity: op}}>
      {lines.map((l, i) => (
        <div key={i} style={{background: '#fff', color: '#111', fontFamily: TIKTOK, fontWeight: 800, fontSize: 70, lineHeight: 1.18,
          padding: '4px 26px', borderRadius: 22, marginTop: i ? -6 : 0}}>{l}</div>
      ))}
    </div>
  );
};

// ------------------------------------------------------------------ nom du lieu (DA §14, style Matsuya : blanc gras contour noir + gros emoji)
const Name: React.FC<{lines: string[]; emoji: string}> = ({lines, emoji}) => {
  const f = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const pi = Easing.out(Easing.cubic)(interpolate(f, [0, 9], [0, 1], cl));
  const po = interpolate(f, [durationInFrames - 7, durationInFrames], [0, 1], cl);
  return (
    <div style={{position: 'absolute', top: STYLE.titleTop, left: 0, right: 0, textAlign: 'center',
      clipPath: `inset(-40px ${(1 - pi) * 100}% -40px -40px)`, opacity: 1 - po, transform: `translateY(${-po * 45}px)`}}>
      {lines.map((l, i) => (
        <div key={i} style={{fontFamily: TIKTOK, fontWeight: 800, fontSize: STYLE.titleSize, lineHeight: 1.1, color: '#fff', textShadow: OUTLINE(4)}}>
          {l} <span style={{fontFamily: EMOJI, textShadow: 'none'}}>{emoji}</span></div>
      ))}
    </div>
  );
};

// ------------------------------------------------------------------ prix (DA §13 : texte rouge slab, gros, penché, pop) sur pavé blanc
const Price: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const p = spring({frame: f, fps, config: {damping: 9, stiffness: 200}});
  const po = interpolate(f, [durationInFrames - 6, durationInFrames], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 330, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: '#fff', borderRadius: 26, padding: '6px 44px', boxShadow: '0 10px 30px rgba(0,0,0,0.35)',
        transform: `rotate(-5deg) scale(${p * (1 - po * 0.4)})`, opacity: 1 - po}}>
        <div style={{fontFamily: SLAB, fontWeight: 800, fontSize: 150, color: STYLE.red, lineHeight: 1.1}}>{text}</div>
      </div>
    </div>
  );
};

// ------------------------------------------------------------------ sous-titres : 1 ligne, ≤ 4 mots, mots clés jaunes, sans animation
const Sub: React.FC<{words: string[]; hl: number[]; emoji: string; pop?: boolean}> = ({words, hl, emoji, pop}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const ps = pop ? 0.55 + 0.45 * spring({frame: f, fps, config: {damping: 7, stiffness: 260}}) : 1;
  const est = words.reduce((acc, w, k) => acc + (w.length * 0.56 + 0.3) * STYLE.subSize * (hl.includes(k) ? STYLE.subHlScale : 1), 0);
  const fit = Math.min(1, STYLE.subMaxWidth / est);
  return (
    <div style={{position: 'absolute', top: STYLE.subTop, left: 0, right: 0, display: 'flex', flexDirection: 'column',
      alignItems: 'center', transform: `scale(${fit * ps})`, transformOrigin: 'center top'}}>
      <div style={{whiteSpace: 'nowrap', fontFamily: STYLE.subFont, fontWeight: STYLE.subWeight, fontSize: STYLE.subSize,
        lineHeight: 1.2, color: '#fff', textShadow: OUTLINE(3.2), display: 'flex', alignItems: 'baseline', gap: '0.26em'}}>
        {words.map((w, k) => (
          <span key={k} style={hl.includes(k) ? {color: STYLE.hlColor, fontSize: STYLE.subSize * STYLE.subHlScale} : undefined}>{w}</span>
        ))}
      </div>
      {emoji ? <div style={{fontFamily: EMOJI, fontSize: 76, lineHeight: 1.1, marginTop: 6}}>{emoji}</div> : null}
    </div>
  );
};

export const Pillon: React.FC = () => {
  const e = edl as any;
  const span = (at: number, dur: number) => ({from: F(at), durationInFrames: Math.max(1, F(at + dur) - F(at))});
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {e.video.map((v: Clip, i: number) => (
        <Sequence key={`v${i}`} {...span(v.at, v.dur + 2 / edl.fps)} premountFor={20}><Framed c={v} /></Sequence>
      ))}
      {e.inserts.map((v: Clip, i: number) => (
        <Sequence key={`b${i}`} {...span(v.at, v.dur)} premountFor={20}><Framed c={v} /></Sequence>
      ))}
      {e.subs.map((s: any, i: number) => (
        <Sequence key={`s${i}`} {...span(s.at, s.end - s.at)}><Sub words={s.words} hl={s.hl} emoji={s.emoji} pop={s.pop} /></Sequence>
      ))}
      {e.overlays.map((o: any, i: number) => (
        <Sequence key={`o${i}`} {...span(o.at, o.dur)}>
          {o.type === 'pov' ? <Pov lines={o.lines} /> : o.type === 'name' ? <Name lines={o.lines} emoji={o.emoji} />
            : o.type === 'brand' ? <Brand lines={o.lines} sub={o.sub} />
            : o.type === 'chapter' ? <Chapter text={o.text} anim={o.anim} /> : <Price text={o.text} />}
        </Sequence>
      ))}
      <Audio src={staticFile(e.mix)} />
    </AbsoluteFill>
  );
};
