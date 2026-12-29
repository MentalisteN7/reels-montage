import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';
import {loadFont as loadSerif} from '@remotion/google-fonts/PlayfairDisplay';

// « Mes résolutions 2026 » — images préparées par build.py. Rendu MUET : le son est ajouté ensuite (public/mix/resolutions_<musique>.wav)
const {fontFamily: TIKTOK} = loadFont('normal', {weights: ['800'], subsets: ['latin', 'latin-ext']});
const {fontFamily: SERIF} = loadSerif('normal', {weights: ['500'], subsets: ['latin', 'latin-ext']});
export const STYLE = {introSize: 100, introTop: 232, titreSize: 84, titreTop: 320, zoom: 0.05, fond: 'rgba(0,0,0,.80)', fondTitre: 'rgba(0,0,0,.50)'};
const INTRO = 48, RES = 45, REEL = 51, FIN = 90;
const TITRES: string[][] = [['Manger plus léger'], ['Mieux m’habiller'], ['Voir la vie en rose'], ['Cuisiner maison'], ['Mâcher', 'avant d’avaler'],
  ['Arrêter le sucre'], ['Soulever de la fonte'], ['Prendre une', 'petite portion'], ['Être moins critique'], ['Rencontrer du monde']];
const COUPES: Record<number, number[]> = {4: [13, 13, 13, 12], 5: [11, 10, 10, 10, 10], 6: [26, 25]};
const TEXTES: Record<number, {l: string[]; top: number; size: number}> = {9: {l: ['Celle-là, je l’ai tenue.'], top: 300, size: 74}};
export const RESOLUTIONS_FRAMES = INTRO + TITRES.length * (RES + REEL) + RES + FIN;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const V: React.FC<{src: string}> = ({src}) => <OffthreadVideo muted src={staticFile(`rushes/resolutions/${src}.mp4`)} style={{width: '100%', height: '100%'}} />;

// texte DA (TikTok Sans) sur fond sombre, une étiquette par ligne (lisibilité, retour d'Harry du 29/12)
const Etiq: React.FC<{lignes: string[]; top: number; size: number}> = ({lignes, top, size}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', top, width: 1080, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: interpolate(f, [0, 4], [0, 1], cl)}}>
      {lignes.map((l) => <div key={l} style={{fontFamily: TIKTOK, fontWeight: 800, fontSize: size, lineHeight: 1.22, color: '#fff', background: STYLE.fond, padding: '0 26px', borderRadius: 18, whiteSpace: 'nowrap'}}>{l}</div>)}
    </div>
  );
};

// titre façon générique de film (Playfair), fondu doux ; out = image où il a fini de disparaître
const Titre: React.FC<{l: string[]; top: number; size: number; in0?: number; out?: number}> = ({l, top, size, in0 = 1, out}) => {
  const f = useCurrentFrame();
  const e = {...cl, easing: Easing.inOut(Easing.quad)};
  const o = interpolate(f, [in0, in0 + 11], [0, 1], e) * (out ? interpolate(f, [out - 8, out], [1, 0], e) : 1);
  return (
    <div style={{position: 'absolute', top, width: 1080, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div style={{fontFamily: SERIF, fontWeight: 500, fontSize: size, lineHeight: 1.18, color: '#fff', textAlign: 'center', whiteSpace: 'nowrap', background: STYLE.fondTitre, padding: '10px 30px 20px', borderRadius: 14}}>
        {l.map((x) => <div key={x}>{x}</div>)}
      </div>
    </div>
  );
};

// i = 0 : même prise pour l'ouverture « Mes résolutions 2026 » puis la 1re résolution
const Resolution: React.FC<{i: number; titre?: string[]}> = ({i, titre}) => {
  const f = useCurrentFrame();
  const avant = i === 0 ? INTRO : 0, t = titre ?? TITRES[i];
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${1 + STYLE.zoom * f / RES})`}}><V src={`main_${i + 1}`} /></AbsoluteFill>
      {i === 0 && <Titre l={['Mes résolutions', '2026']} top={STYLE.introTop} size={STYLE.introSize} in0={-4} out={INTRO} />}
      <Sequence from={avant}><Titre l={t} top={STYLE.titreTop - (t.length - 1) * 65} size={STYLE.titreSize} /></Sequence>
    </AbsoluteFill>
  );
};

const Realite: React.FC<{i: number}> = ({i}) => {
  let at = 0;
  return (
    <AbsoluteFill>
      {(COUPES[i] ?? [REEL]).map((d, j) => { const a = at; at += d; return <Sequence key={j} from={a} durationInFrames={d}><V src={`reel_${i + 1}_${j + 1}`} /></Sequence>; })}
      {TEXTES[i] && <Sequence from={0}><Etiq lignes={TEXTES[i].l} top={TEXTES[i].top} size={TEXTES[i].size} /></Sequence>}
    </AbsoluteFill>
  );
};

// photo de fin : entière, pleine largeur, sur la même photo floutée en plein écran ; zoom avant très lent
const Fin: React.FC = () => {
  const f = useCurrentFrame();
  const src = staticFile('rushes/resolutions/fin.jpg');
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <Img src={src} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(38px) brightness(.62)', transform: `scale(${1.15 + 0.05 * f / FIN})`}} />
      <Img src={src} style={{position: 'absolute', left: 0, top: 440, width: 1080, height: 810, transform: `scale(${1 + 0.05 * f / FIN})`, boxShadow: '0 12px 60px rgba(0,0,0,.45)'}} />
      <Etiq lignes={['Et on recommence']} top={1310} size={72} />
    </AbsoluteFill>
  );
};

export const Resolutions: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    {TITRES.map((_, i) => {
      const a = INTRO + i * (RES + REEL);
      return (
        <React.Fragment key={i}>
          <Sequence from={i ? a : 0} durationInFrames={i ? RES : INTRO + RES}><Resolution i={i} /></Sequence>
          <Sequence from={a + RES} durationInFrames={REEL}><Realite i={i} /></Sequence>
        </React.Fragment>
      );
    })}
    <Sequence from={INTRO + TITRES.length * (RES + REEL)} durationInFrames={RES}><Resolution i={10} titre={['On garde les mêmes']} /></Sequence>
    <Sequence from={INTRO + TITRES.length * (RES + REEL) + RES} durationInFrames={FIN}><Fin /></Sequence>
  </AbsoluteFill>
);
