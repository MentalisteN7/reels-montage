import React from 'react';
import {AbsoluteFill, Freeze, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';
import {loadFont as loadSlab} from '@remotion/google-fonts/RobotoSlab';
import data from './stories.json';

// Stories de remerciement soirée 10K — même DA que le Reel soiree10k (papier blanc, rouge slab, jaune, TikTok Sans)
const {fontFamily: TIKTOK} = loadFont('normal', {weights: ['600', '700', '800'], subsets: ['latin', 'latin-ext']});
const {fontFamily: SLAB} = loadSlab('normal', {weights: ['800'], subsets: ['latin']});
const EMOJI = '"Segoe UI Emoji", "Noto Color Emoji", "Apple Color Emoji", sans-serif';
const RED = '#C8102E';
const YELLOW = '#F0FF00';
const FPS = data.fps;
const F = (s: number) => Math.round(s * FPS);

type Clip = {src?: string; img?: string; in?: number; dur: number; hold?: number; vol?: number; subs?: [number, string][]};
type Story = {clips: Clip[]; card: {top: string; handle: string; line: string; bottom?: boolean; list?: string[][]}; promo?: string[]; ig?: boolean};
const STORIES = data.stories as unknown as Record<string, Story>;
export const STORY_IDS = Object.keys(STORIES);
export const storyFrames = (id: string) => STORIES[id].clips.reduce((a, c) => a + F(c.dur) + F(c.hold || 0), 0);

const OUTLINE = (px: number) => {
  const d: string[] = [];
  for (let a = 0; a < 16; a++) {
    const r = (a / 16) * Math.PI * 2;
    d.push(`${(Math.cos(r) * px).toFixed(1)}px ${(Math.sin(r) * px).toFixed(1)}px 0 #000`);
  }
  return d.join(', ') + ', 0 4px 10px rgba(0,0,0,0.45)';
};

// texte avec *mots* en jaune
const Hl: React.FC<{t: string; color?: string}> = ({t, color = YELLOW}) => (
  <>{t.split(/(\*[^*]+\*)/).map((p, i) => p.startsWith('*') ? <span key={i} style={{color}}>{p.slice(1, -1)}</span> : <span key={i}>{p}</span>)}</>
);

const Sub: React.FC<{text: string}> = ({text}) => (
  <div style={{position: 'absolute', top: 1190, left: 0, right: 0, textAlign: 'center', whiteSpace: 'nowrap', fontFamily: TIKTOK,
    fontWeight: 700, fontSize: 66, color: '#fff', textShadow: OUTLINE(3.2)}}><Hl t={text} /></div>
);

const Pop: React.FC<{children: React.ReactNode; delay?: number; rot?: number; style?: React.CSSProperties}> = ({children, delay = 0, rot = -2, style}) => {
  // Harry V2 : pas d'animation d'apparition, le texte est simplement affiché
  return <div style={{transform: `rotate(${rot}deg)`, ...style}}>{children}</div>;
};

// carton « MERCI » : papier blanc, slab rouge ; le @ en noir (Harry pose le sticker Mention dessus dans Insta)
const Card: React.FC<{c: Story['card']}> = ({c}) => (
  <div style={{position: 'absolute', top: c.bottom ? 1180 : 270, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
    <Pop>
      <div style={{background: '#fff', borderRadius: 32, padding: '22px 54px 26px', boxShadow: '0 14px 40px rgba(0,0,0,0.45)', textAlign: 'center'}}>
        <div style={{fontFamily: SLAB, fontWeight: 800, fontSize: c.list ? 104 : 132, lineHeight: 1, color: RED, letterSpacing: 2}}>{c.top}</div>
        {c.handle ? <div style={{fontFamily: TIKTOK, fontWeight: 800, fontSize: 58, marginTop: 14, color: '#111'}}>{c.handle}</div> : null}
        <div style={{fontFamily: TIKTOK, fontWeight: 600, fontSize: 44, marginTop: 6, color: '#333'}}>{c.line}</div>
        {(c.list || []).map(([n, t]) => (
          <div key={n} style={{fontFamily: TIKTOK, fontWeight: 700, fontSize: 44, lineHeight: 1.4, color: '#222', textAlign: 'left'}}>
            <span style={{fontFamily: SLAB, fontWeight: 800, color: RED, fontSize: 58}}>{n}</span> {t}</div>
        ))}
      </div>
    </Pop>
  </div>
);

const Promo: React.FC<{lines: string[]}> = ({lines}) => (
  <div style={{position: 'absolute', top: 690, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
    <Pop delay={10} rot={3}>
      <div style={{background: YELLOW, borderRadius: 26, padding: '18px 44px', boxShadow: '0 12px 34px rgba(0,0,0,0.45)', textAlign: 'center',
        fontFamily: SLAB, fontWeight: 800, color: '#111'}}>
        <div style={{fontSize: 64, lineHeight: 1.1}}>{lines[0]}</div>
        <div style={{fontSize: 44, lineHeight: 1.2, marginTop: 6}}>{lines[1]}</div>
        <div style={{fontSize: 72, lineHeight: 1.1, color: RED}}>{lines[2]}</div>
        <div style={{fontSize: 40, lineHeight: 1.2}}>{lines[3]}</div>
      </div>
    </Pop>
  </div>
);

// cartes profil Insta (mêmes que dans le Reel), empilées
const IG = [
  {user: '_rorenu_', name: 'RORĒNUU23', img: 'img/soiree10k/av_rorenu.jpg', followers: '949', bio: 'DJ chez @electronyx31'},
  {user: 'salemisnotfunny_aka_o2r', name: 'Salem/Odil 2 Rave', img: 'img/soiree10k/av_salem.jpg', followers: '253', bio: '🧠 Cerveau TDAH · MUSIKA'},
];
const IgCard: React.FC<{o: typeof IG[0]; top: number; delay: number}> = ({o, top, delay}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 14, stiffness: 170}});
  return (
    <div style={{position: 'absolute', top, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
      <div style={{width: 900, zoom: 0.8, background: '#fff', borderRadius: 40, padding: '40px 44px', boxShadow: '0 30px 80px rgba(0,0,0,0.5)',
        transform: `translateY(${(1 - s) * 1400}px) rotate(${(1 - s) * 6}deg)`, fontFamily: TIKTOK, color: '#000'}}>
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
            <div style={{fontSize: 30, marginTop: 8, color: '#333', fontFamily: `${TIKTOK}, ${EMOJI}`}}>{o.bio}</div>
          </div>
        </div>
        <div style={{marginTop: 30, height: 80, borderRadius: 18, background: '#0095F6', color: '#fff', fontWeight: 700, fontSize: 36,
          display: 'flex', alignItems: 'center', justifyContent: 'center'}}>Suivre</div>
      </div>
    </div>
  );
};

const ClipView: React.FC<{c: Clip}> = ({c}) => {
  const f = useCurrentFrame();
  if (c.img) {
    return <Img src={staticFile(c.img)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.04 + 0.0025 * f})`}} />;
  }
  return <OffthreadVideo src={staticFile(c.src!)} trimBefore={F(c.in!)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />;
};

export const Story10k: React.FC<{id: string}> = ({id}) => {
  const st = STORIES[id];
  let t = 0;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {st.clips.map((c, i) => {
        const from = t;
        t += F(c.dur) + F(c.hold || 0);
        return (
          <Sequence key={i} from={from} durationInFrames={F(c.dur) + F(c.hold || 0)}>
            <Sequence durationInFrames={F(c.dur)}><ClipView c={c} /></Sequence>
            {c.hold ? <Sequence from={F(c.dur)}><Freeze frame={F(c.dur) - 1}><ClipView c={c} /></Freeze></Sequence> : null}
            {(c.subs || []).map(([s, txt], k, arr) => (
              <Sequence key={k} from={F(s)} durationInFrames={F((arr[k + 1]?.[0] ?? c.dur) - s)}><Sub text={txt} /></Sequence>
            ))}
          </Sequence>
        );
      })}
      {/* léger dégradé haut pour la lisibilité */}
      <AbsoluteFill style={{background: 'linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0) 45%)'}} />
      {st.ig ? <>
        <IgCard o={IG[0]} top={270} delay={4} />
        <IgCard o={IG[1]} top={720} delay={14} />
      </> : null}
      <Card c={st.card} />
      {st.promo ? <Promo lines={st.promo} /> : null}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ images fixes
const Polaroid: React.FC<{img: string; pos?: string; cap: string[]; top: number; left: number; rot: number; delay: number}> = ({img, pos, cap, top, left, rot, delay}) => (
  <div style={{position: 'absolute', top, left}}>
    <Pop rot={rot} delay={delay}>
      <div style={{background: '#fff', padding: '18px 18px 14px', borderRadius: 10, boxShadow: '0 18px 50px rgba(0,0,0,0.6)', width: 460}}>
        <Img src={staticFile(img)} style={{width: 460, height: 300, objectFit: 'cover', objectPosition: pos || 'center', display: 'block'}} />
        <div style={{textAlign: 'center', fontFamily: SLAB, fontWeight: 800, color: RED, marginTop: 10}}>
          <div style={{fontSize: 54, lineHeight: 1.05}}>{cap[0]}</div>
          <div style={{fontSize: 30, lineHeight: 1.15, color: '#222', fontFamily: TIKTOK, fontWeight: 700}}>{cap[1]}</div>
        </div>
      </div>
    </Pop>
  </div>
);

const BgSapin: React.FC = () => (
  <>
    <Img src={staticFile('img/stories10k/g_sapin.jpg')} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover',
      filter: 'blur(14px) brightness(0.55) saturate(1.2)', transform: 'scale(1.1)'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 30%, rgba(0,0,0,0.55) 100%)'}} />
  </>
);

const Title: React.FC<{a: string; b: string}> = ({a, b}) => (
  <div style={{position: 'absolute', top: 260, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
    <Pop>
      <div style={{background: '#fff', borderRadius: 32, padding: '18px 50px 22px', boxShadow: '0 14px 40px rgba(0,0,0,0.5)', textAlign: 'center'}}>
        <div style={{fontFamily: SLAB, fontWeight: 800, fontSize: 104, lineHeight: 1, color: RED}}>{a}</div>
        <div style={{fontFamily: `${TIKTOK}, ${EMOJI}`, fontWeight: 700, fontSize: 46, marginTop: 8, color: '#222'}}>{b}</div>
      </div>
    </Pop>
  </div>
);

// V2 (Harry) : la vraie photo de tous les cadeaux (table : t-shirt, chocolats, invitations) plein écran, rien de compliqué
export const Cadeaux10k: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <Img src={staticFile('img/stories10k/g_table.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
    <AbsoluteFill style={{background: 'linear-gradient(rgba(0,0,0,0.3), rgba(0,0,0,0) 35%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.45))'}} />
    <Title a="LES CADEAUX" b="de la soirée 10K 🎁" />
    <div style={{position: 'absolute', top: 1170, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
      <Pop rot={2}>
        <div style={{background: '#fff', borderRadius: 28, padding: '22px 46px', boxShadow: '0 14px 40px rgba(0,0,0,0.5)', fontFamily: TIKTOK, fontWeight: 700, fontSize: 46, lineHeight: 1.45, color: '#222'}}>
          {[['6', 'invitations Guest Lunch'], ['4', 'boîtes de chocolats Cacao Fages'], ['3', 't-shirts offerts']].map(([n, t]) => (
            <div key={n}><span style={{fontFamily: SLAB, fontWeight: 800, color: RED, fontSize: 60}}>{n}</span> {t}</div>
          ))}
        </div>
      </Pop>
    </div>
  </AbsoluteFill>
);

const WIN = ['win1', 'win2', 'win3', 'win4', 'win5'];
export const Gagnants10k: React.FC = () => (
  <AbsoluteFill style={{background: '#1a0d06'}}>
    <BgSapin />
    <Title a="LES GAGNANTS" b="Bravo à vous 🎉" />
    <div style={{position: 'absolute', top: 540, left: 0, right: 0, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 22, padding: '0 60px'}}>
      {WIN.map((w, i) => (
        <div key={w} style={{background: '#fff', padding: 10, borderRadius: 8, boxShadow: '0 12px 30px rgba(0,0,0,0.55)',
          transform: `rotate(${[-3, 2, -1.5, 2.5, -2, 3][i]}deg)`}}>
          <Img src={staticFile(`img/stories10k/${w}.jpg`)} style={{width: 274, height: 470, objectFit: 'cover', display: 'block'}} />
        </div>
      ))}
    </div>
  </AbsoluteFill>
);
