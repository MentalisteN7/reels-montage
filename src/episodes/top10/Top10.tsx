import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/google-fonts/TikTokSans';
import edl from './edl.json';

// Top 10 des restos 2026 : fond.mp4 (plans deja cales au temps) + textes. Son ajoute apres le rendu (build_audio.py).
const {fontFamily} = loadFont('normal', {weights: ['700', '800'], subsets: ['latin', 'latin-ext', 'vietnamese']});
export const TOP10_FRAMES = edl.frames;
const JAUNE = '#F0FF00';
const contour = (px: number) =>
  Array.from({length: 24}, (_, i) => {
    const r = (i / 24) * Math.PI * 2;
    return `${(Math.cos(r) * px).toFixed(1)}px ${(Math.sin(r) * px).toFixed(1)}px 0 #000`;
  }).join(', ') + ', 0 4px 12px rgba(0,0,0,0.5)';

// ---- hook : ecrit lettre par lettre (les lettres a venir gardent leur place, rien ne bouge)
const TITRE = ['Top 10', 'des restos', 'de l’année'];
const Titre: React.FC = () => {
  const f = useCurrentFrame();
  // 1 lettre toutes les 2 images (meme cadence que la machine a ecrire de build_audio.py)
  const visibles = Math.floor(f / 2) + 1;
  let k = 0;
  return (
    <div style={{position: 'absolute', left: 90, width: 810, top: 640, textAlign: 'center', fontFamily, fontWeight: 800, color: '#fff', lineHeight: 1.08}}>
      {TITRE.map((l, i) => (
        <div key={l} style={{fontSize: i === 0 ? 210 : 146, whiteSpace: 'pre', textShadow: contour(5)}}>
          {[...l].map((c, j) => {
            const vu = k++ < visibles;
            return <span key={j} style={{opacity: vu ? 1 : 0, color: i === 0 && j > 3 ? JAUNE : '#fff'}}>{c}</span>;
          })}
        </div>
      ))}
    </div>
  );
};

// Textes FIXES pendant tout le decompte (Harry, V2) : numero + nom centres en haut, commentaire centre en bas
const Lieu: React.FC<{l: (typeof edl.lieux)[number]}> = ({l}) => (
  <div style={{fontFamily, color: '#fff', textAlign: 'center', whiteSpace: 'nowrap'}}>
    <div style={{position: 'absolute', top: 226, left: 0, width: 1080}}>
      <div style={{fontSize: 180, fontWeight: 800, color: JAUNE, lineHeight: 0.84, letterSpacing: '-0.04em', textShadow: contour(5)}}>{l.n}</div>
      <div style={{fontSize: 80, fontWeight: 800, lineHeight: 1.04, marginTop: 6, textShadow: contour(4)}}>
        {l.nom.map((t) => <div key={t}>{t}</div>)}
      </div>
    </div>
    <div style={{position: 'absolute', bottom: 1920 - 1438, left: 0, width: 1080, fontSize: 55, fontWeight: 700, lineHeight: 1.14, textShadow: contour(3.5)}}>
      {l.phrase.map((t) => <div key={t}>{t}</div>)}
    </div>
  </div>
);

export const Top10: React.FC<{textesSeuls: boolean}> = ({textesSeuls}) => {
  const f = useCurrentFrame();
  const l = edl.lieux.find((x) => f >= x.a && f < x.b);
  return (
    <AbsoluteFill style={{background: textesSeuls ? '#d9d9d9' : '#000'}}>
      {textesSeuls ? null : <OffthreadVideo muted src={staticFile('rushes/top10/fond.mp4')} />}
      {f < edl.hook ? <Titre /> : null}
      {l ? <Lieu l={l} /> : null}
    </AbsoluteFill>
  );
};
