import React from 'react';
import {
  AbsoluteFill, Audio, Freeze, OffthreadVideo, Sequence, interpolate, spring, Easing,
  staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';
import {loadFont as loadScript} from '@remotion/google-fonts/MrDafoe';
import AE from './edl_AE.json';
import CL from './edl_CL.json';
import CM from './edl_CM.json';
import CB from './edl_CB.json';

const {fontFamily: TIKTOK} = loadFont('normal', {weights: ['700', '800', '900'], subsets: ['latin', 'latin-ext']});
const {fontFamily: SCRIPT} = loadScript();

// ------------------------------------------------------------------ style (cf. DA §19)
//  V2 : plus de zoom/dézoom sur les titres (trop lourd, Harry) -> A sans animation, B montée derrière un cache
//  + glissé, C « Event highlight » (lettres qui se resserrent + signature manuscrite)
export const STYLE = {
  font: TIKTOK, script: SCRIPT, hl: '#F0FF00', hookSize: 104, hookTop: 330, stackTop: 820,
};
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const EDLS: Record<string, any> = {AE, CL, CM, CB};
export const RECAP_KEYS = Object.keys(EDLS);
export const recapFrames = (v: string) => EDLS[v].frames as number;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const OUT = Easing.out(Easing.cubic);

const OUTLINE = (px: number) => {
  const d: string[] = [];
  for (let a = 0; a < 16; a++) {
    const r = (a / 16) * Math.PI * 2;
    d.push(`${(Math.cos(r) * px).toFixed(1)}px ${(Math.sin(r) * px).toFixed(1)}px 0 #000`);
  }
  return d.join(', ') + ', 0 6px 14px rgba(0,0,0,0.5)';
};
const Rich: React.FC<{t: string}> = ({t}) => (
  <>{t.split(/(\*[^*]+\*)/).map((p, i) => p.startsWith('*')
    ? <span key={i} style={{color: STYLE.hl}}>{p.slice(1, -1)}</span> : <span key={i}>{p}</span>)}</>
);

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Shot = any;

const Vid: React.FC<{src: string; inF: number; speed?: number}> = ({src, inF, speed = 1}) => (
  <OffthreadVideo src={staticFile(src)} startFrom={inF} playbackRate={speed} muted
    style={{width: '100%', height: '100%', objectFit: 'cover'}} />
);

// intro C : 3 bandes horizontales qui se dévoilent l'une après l'autre (balayage gauche -> droite)
const Bands: React.FC<{s: Shot}> = ({s}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {s.bands.map((b: Shot, i: number) => {
        const k = f - b.at;
        if (k < 0) return null;
        const w = interpolate(k, [0, 6], [0, 100], {...cl, easing: OUT});
        return (
          <div key={i} style={{position: 'absolute', left: 0, top: i * 640, width: 1080, height: 640, overflow: 'hidden',
            clipPath: `inset(0 ${100 - w}% 0 0)`}}>
            <div style={{position: 'absolute', left: 0, top: -640, width: 1080, height: 1920,
              transform: `${b.flip ? 'rotate(180deg) ' : ''}scale(${1.04 + 0.04 * (k / 60)})`}}>
              <Sequence from={b.at}><Vid src={b.src} inF={b.inF} /></Sequence>
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

const Clip: React.FC<{s: Shot; outWhip: boolean}> = ({s, outWhip}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (s.code === 'BANDS') return <Bands s={s} />;
  const playF = s.dur - s.hold;
  const flipT = s.flip ? 'rotate(180deg) ' : '';
  const fx: string[] = s.fx;
  const k = f - s.pre;                     // images depuis la coupe « musicale »
  const punch = fx.includes('punch') ? interpolate(k, [0, 6], [1.12, 1], {...cl, easing: OUT}) : 1;
  const drift = 1 + 0.03 * (f / Math.max(1, s.dur));
  // zoom flou : entrée (flou + zoom qui se pose) / sortie (le plan précédent s'envole)
  let whipS = 1, blur = 0;
  if (fx.includes('whip') && k < 6) {
    const p = interpolate(k, [0, 6], [1, 0], {...cl, easing: OUT});
    whipS += 0.35 * p; blur = 22 * p;
  }
  if (outWhip && s.dur - f <= 4) {
    const p = interpolate(s.dur - f, [0, 4], [1, 0], cl);
    whipS += 0.3 * p; blur = Math.max(blur, 22 * p);
  }
  const video = <Vid src={s.src} inF={s.inF} speed={s.speed} />;
  const frozen = s.hold && f >= playF;
  const base = (
    <AbsoluteFill style={{transform: `${flipT}scale(${punch * drift * whipS})`, filter: blur ? `blur(${blur.toFixed(1)}px)` : undefined}}>
      {frozen ? <Freeze frame={playF - 1}>{video}</Freeze> : video}
    </AbsoluteFill>
  );
  const flashA = fx.includes('flashbig') ? interpolate(k, [0, 7], [0.95, 0], cl)
    : fx.includes('flash') ? interpolate(k, [0, 3], [0.35, 0], cl) : 0;
  // effet photo : à l'arrêt, l'image devient une photo à cadre blanc posée sur un fond flouté
  let photo: React.ReactNode = null;
  if (frozen && fx.includes('photo')) {
    const q = f - playF;
    const sp = spring({frame: q, fps, config: {damping: 13, stiffness: 170}});
    const sc = interpolate(sp, [0, 1], [1, 0.74]);
    const rot = interpolate(sp, [0, 1], [0, s.inF % 2 ? -5 : 4]);
    const shutter = interpolate(q, [0, 2, 5], [1, 0.9, 0], cl);
    photo = (
      <AbsoluteFill>
        <AbsoluteFill style={{filter: 'blur(26px) brightness(0.55)', transform: `${flipT}scale(1.15)`}}>
          <Freeze frame={playF - 1}>{video}</Freeze>
        </AbsoluteFill>
        <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', top: -180 * sp}}>
          <div style={{width: 1080 * sc, height: 1920 * sc * 0.86, background: '#fff', padding: 26 * sc, paddingBottom: 150 * sc,
            boxSizing: 'content-box', transform: `rotate(${rot}deg)`, boxShadow: '0 24px 60px rgba(0,0,0,0.55)', position: 'relative'}}>
            <div style={{width: '100%', height: '100%', overflow: 'hidden', position: 'relative'}}>
              <AbsoluteFill style={{transform: `${flipT}`, top: -1920 * sc * 0.07, height: 1920 * sc}}>
                <Freeze frame={playF - 1}>{video}</Freeze>
              </AbsoluteFill>
            </div>
            <div style={{position: 'absolute', bottom: 30 * sc, left: 0, right: 0, textAlign: 'center', fontFamily: 'Georgia, serif',
              fontStyle: 'italic', fontSize: 62 * sc, color: '#b0182c'}}>Guest night 10K</div>
          </div>
        </AbsoluteFill>
        <AbsoluteFill style={{background: '#fff', opacity: shutter}} />
      </AbsoluteFill>
    );
  }
  // C fin : « mur de photos » — les moments de la soirée tombent en polaroïds, puis le trophée se pose dessus
  if (frozen && fx.includes('pile')) {
    const q = f - playF;
    const POS = [[-300, -420, -11], [290, -470, 9], [-320, 260, 8], [310, 200, -10], [-20, -600, 4], [20, 520, -5]];
    const drop = (at: number, i: number) => {
      const sp = spring({frame: q - at, fps, config: {damping: 15, stiffness: 160}});
      return {sp, y: interpolate(sp, [0, 1], [-1500, 0]), r: POS[i % 6][2] * (0.4 + 0.6 * sp)};
    };
    const pol = (child: React.ReactNode, w: number, key: string, x: number, y: number, r: number, cap?: string) => (
      <AbsoluteFill key={key} style={{justifyContent: 'center', alignItems: 'center'}}>
        <div style={{width: w, height: w * 1.5, background: '#fff', padding: w * 0.04, paddingBottom: w * 0.2, boxSizing: 'content-box',
          transform: `translate(${x}px, ${y}px) rotate(${r}deg)`, boxShadow: '0 20px 50px rgba(0,0,0,0.6)', position: 'relative'}}>
          <div style={{width: w, height: w * 1.5, overflow: 'hidden', position: 'relative'}}>{child}</div>
          {cap ? <div style={{position: 'absolute', bottom: w * 0.05, left: 0, right: 0, textAlign: 'center', fontFamily: 'Georgia, serif',
            fontStyle: 'italic', fontSize: w * 0.075, color: '#b0182c'}}>{cap}</div> : null}
        </div>
      </AbsoluteFill>
    );
    const tr = drop(s.trophyAt, 0);
    const wall = 1 + 0.06 * q / Math.max(1, s.hold);     // le mur continue de bouger jusqu'à la dernière image
    return (
      <AbsoluteFill style={{background: '#000', overflow: 'hidden', transform: `scale(${wall})`}}>
        <AbsoluteFill style={{filter: 'blur(26px) brightness(0.5)', transform: `${flipT}scale(1.15)`}}>
          <Freeze frame={playF - 1}>{video}</Freeze>
        </AbsoluteFill>
        {s.pile.map((p: Shot, i: number) => {
          if (q < p.at) return null;
          const d = drop(p.at, i);
          return pol(<AbsoluteFill style={{transform: p.flip ? 'rotate(180deg)' : undefined}}>
            <Freeze frame={0}><Vid src={p.src} inF={p.inF} /></Freeze></AbsoluteFill>, 380, 'p' + i, POS[i][0], POS[i][1] + d.y, d.r);
        })}
        {q >= s.trophyAt ? pol(<AbsoluteFill style={{transform: flipT || undefined}}><Freeze frame={playF - 1}>{video}</Freeze></AbsoluteFill>,
          640, 'trophy', 0, -170 + tr.y, -3 * tr.sp, 'Guest night 10K') : null}
        {q >= s.trophyAt ? <AbsoluteFill style={{background: '#fff', opacity: interpolate(q - s.trophyAt, [0, 2, 5], [0.8, 0.6, 0], cl)}} /> : null}
      </AbsoluteFill>
    );
  }
  // entrées par-dessus le plan précédent : carte 3D / poussée du bas
  let wrap: React.CSSProperties = {};
  if (s.pre && f < s.pre + 1) {
    const p = interpolate(f, [0, s.pre], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    if (fx.includes('card')) {
      wrap = {transform: `perspective(1800px) rotateY(${(1 - p) * 75}deg) scale(${0.6 + 0.4 * p})`,
        boxShadow: '0 30px 80px rgba(0,0,0,0.6)', borderRadius: (1 - p) * 40};
    } else if (fx.includes('push')) {
      wrap = {transform: `translateY(${(1 - p) * 100}%)`};
    }
  }
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden', ...wrap}}>
      {base}
      {photo}
      {flashA ? <AbsoluteFill style={{background: '#fff', opacity: flashA}} /> : null}
    </AbsoluteFill>
  );
};

// lumière orange « pellicule brûlée » centrée sur une coupe (template Event highlight)
const Leak: React.FC = () => {
  const f = useCurrentFrame();          // 0 = 10 images avant la coupe
  const k = f - 10;
  const a = interpolate(k, [-10, -2, 0, 3, 14], [0, 0.75, 1, 0.8, 0], cl);
  const x = interpolate(k, [-10, 14], [-20, 120], cl);
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: a, pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: `radial-gradient(ellipse 70% 55% at ${x}% 55%, rgba(255,214,150,1) 0%, rgba(255,140,40,0.95) 30%, rgba(230,60,20,0.7) 55%, rgba(120,0,0,0) 80%)`}} />
      <AbsoluteFill style={{background: `radial-gradient(circle at ${100 - x * 0.6}% 20%, rgba(255,90,40,0.8) 0%, rgba(255,90,40,0) 45%)`}} />
    </AbsoluteFill>
  );
};

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Txt = any;
const TextLayer: React.FC<{t: Txt}> = ({t}) => {
  const f = useCurrentFrame();
  const base: React.CSSProperties = {position: 'absolute', left: 40, right: 40, textAlign: 'center', fontFamily: STYLE.font,
    color: '#fff', textShadow: OUTLINE(6), fontWeight: 900, lineHeight: 1.08, textTransform: 'uppercase'};
  if (t.kind === 'plain') {
    // A : aucune animation, chaque ligne apparaît d'un coup sur son temps
    return <div style={{...base, top: STYLE.hookTop, fontSize: STYLE.hookSize}}>
      {t.lines.map((l: Txt, i: number) => <div key={i} style={{visibility: f >= l.at ? 'visible' : 'hidden'}}><Rich t={l.text} /></div>)}
    </div>;
  }
  if (t.kind === 'slam') {
    // 1 : le titre entier apparaît d'un coup, avec un impact (éclat blanc + petite secousse), sans zoom
    const glow = interpolate(f, [0, 9], [1, 0], cl);
    const y = interpolate(f, [0, 2, 4, 6, 8], [-22, 12, -6, 2, 0], cl);
    return <div style={{...base, top: STYLE.hookTop, fontSize: STYLE.hookSize, transform: `translateY(${y}px)`,
      textShadow: `${OUTLINE(6)}, 0 0 ${60 * glow}px rgba(255,255,255,${glow})`}}>
      {t.lines.map((l: Txt, i: number) => <div key={i}><Rich t={l.text} /></div>)}
    </div>;
  }
  if (t.kind === 'low') {
    // 1 fin : sous la photo du trophée, sans animation
    return <div style={{...base, top: 1520, fontSize: 84}}>
      {t.lines.map((l: Txt, i: number) => <div key={i}><Rich t={l.text} /></div>)}
    </div>;
  }
  if (t.kind === 'title') {
    // B : chaque ligne monte de derrière un cache invisible
    return <div style={{...base, top: STYLE.hookTop, fontSize: 78}}>
      {t.lines.map((l: Txt, i: number) => {
        const y = interpolate(f - i * 3, [0, 7], [110, 0], {...cl, easing: OUT});
        return <div key={i} style={{overflow: 'hidden', paddingTop: 10, paddingBottom: 12, marginTop: -10}}>
          <div style={{transform: `translateY(${y}%)`}}><Rich t={l.text} /></div></div>;
      })}
    </div>;
  }
  if (t.kind === 'stack') {
    // B : les lignes s'empilent en glissant depuis la gauche (pas de zoom)
    const shown = t.lines.filter((l: Txt) => f >= l.at);
    return <div style={{...base, top: STYLE.stackTop}}>
      {shown.map((l: Txt, i: number) => {
        const last = i === shown.length - 1;
        const x = interpolate(f - l.at, [0, 5], [-70, 0], {...cl, easing: OUT});
        const o = interpolate(f - l.at, [0, 3], [0, 1], cl);
        return <div key={i} style={{fontSize: last ? 68 : 58, color: last ? STYLE.hl : '#fff', marginBottom: 8,
          transform: `translateX(${x}px)`, opacity: o}}>{l.text}</div>;
      })}
    </div>;
  }
  const out = interpolate(f, [t.dur - 6, t.dur], [1, 0], cl);
  if (t.kind === 'event' || t.kind === 'eventlow') {
    // C : façon « EVENT Highlight » — gros mot jaune dont les lettres se resserrent + signature manuscrite
    const p = interpolate(f, [0, 12], [0, 1], {...cl, easing: OUT});
    const q = interpolate(f, [6, 18], [0, 1], {...cl, easing: OUT});
    const soft = '0 4px 18px rgba(0,0,0,0.55)';
    return <div style={{position: 'absolute', left: 0, right: 0, top: t.kind === 'eventlow' ? 1460 : 800, textAlign: 'center', opacity: out}}>
      <div style={{fontFamily: STYLE.font, fontWeight: 900, fontSize: 132, color: STYLE.hl, letterSpacing: `${0.02 + 0.35 * (1 - p)}em`,
        opacity: p, textShadow: soft, lineHeight: 1}}>{t.lines[0].text}</div>
      <div style={{fontFamily: STYLE.script, fontSize: 120, color: '#fff', marginTop: -38, opacity: q, textShadow: soft,
        filter: `blur(${(1 - q) * 8}px)`}}>{t.lines[1].text}</div>
    </div>;
  }
  // C single : un seul texte à la fois, apparaît en fondu net (flou -> net), sans zoom
  const p = interpolate(f, [0, 8], [0, 1], {...cl, easing: OUT});
  return <div style={{...base, top: 1180, fontSize: 84, opacity: p * out, filter: `blur(${(1 - p) * 10}px)`, textShadow: OUTLINE(5)}}>
    {t.lines.map((l: Txt, i: number) => <div key={i}><Rich t={l.text} /></div>)}
  </div>;
};

export const Recap10k: React.FC<{v: string}> = ({v}) => {
  const e = EDLS[v];
  const shots: Shot[] = e.shots;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={e.grade ? {filter: 'contrast(1.08) saturate(1.12) sepia(0.10)'} : {}}>
        {shots.map((s, i) => (
          <Sequence key={i} from={s.frm} durationInFrames={s.dur}>
            <Clip s={s} outWhip={!!shots[i + 1]?.fx.includes('whip')} />
          </Sequence>
        ))}
        {e.grade ? <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 100%)'}} /> : null}
      </AbsoluteFill>
      {shots.map((s, i) => s.fx.includes('leak') ? (
        <Sequence key={'l' + i} from={s.frm - 10} durationInFrames={26}><Leak /></Sequence>
      ) : null)}
      {e.texts.map((t: Txt, i: number) => (
        <Sequence key={'t' + i} from={t.frm} durationInFrames={t.dur}><TextLayer t={t} /></Sequence>
      ))}
      <Audio src={staticFile(e.mix)} />
    </AbsoluteFill>
  );
};
