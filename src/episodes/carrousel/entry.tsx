// Carrousel récap 2026 (13 slides 1080×1350) + image fixe du compteur « 10 000 ».
// Rendu : python src/episodes/carrousel/rendre.py
import React from 'react';
import {AbsoluteFill, Composition, Img, Still, registerRoot, staticFile} from 'remotion';
import {loadFont as loadAnton} from '@remotion/google-fonts/Anton';
import {loadFont as loadNote} from '@remotion/google-fonts/CaveatBrush';
import {InstaIntro} from '../10k/Annonce10k';

const {fontFamily: TITRE} = loadAnton('normal', {weights: ['400'], subsets: ['latin', 'latin-ext']});
const {fontFamily: NOTE} = loadNote('normal', {weights: ['400'], subsets: ['latin', 'latin-ext']});

// style paramétrable : photo plein cadre, texte ancré en bas (marge 90 px)
const S = {mois: 132, titre: 52, note: 48, ombre: '0 3px 12px rgba(0,0,0,.85)'};

// y = haut du cadre dans la photo (fraction) ; z = zoom ; cx = centre du sujet en largeur (fraction) ; h = hauteur de la photo pour 1080 de large
// c = [clair, foncé] du mois, tirés de la photo ; *mot* = mot dans la couleur du mois
type Slide = {f: string; mois: string; t: string[]; n?: string[]; y: number; z?: number; cx?: number; c: [string, string]; h?: number};
const N = '\u00a0';
const SL: Slide[] = [
  {f: '01_janvier', mois: 'Janvier', t: ['Les Grands Buffets de *Narbonne*'], n: ['On démarre un régime'], y: .27, c: ['#FF8A7A', '#E8203A'], h: 2021},
  {f: '02_fevrier', mois: 'Février', t: [`*Hop Seng*${N}: chinois`, 'merveilleuse découverte culinaire'], y: .12, c: ['#FFD98A', '#F0A020']},
  {f: '03_mars', mois: 'Mars', t: [`*Le May*${N}: j’ai négocié`, 'des réductions pour vous'], n: ['Je devrais limiter les restos là...', 'Le régime ne se passe pas comme prévu'], y: .01, c: ['#FFE07A', '#F5B400']},
  {f: '04_avril', mois: 'Avril', t: ['Testé un *ciné resto*'], y: .03, c: ['#FFB067', '#FF5A14']},
  {f: '05_mai', mois: 'Mai', t: [`*Joshore Road*${N}: le meilleur`, 'indien de Toulouse'], n: ['Lui, c’est une exception'], y: .215, c: ['#FFCB7D', '#E98A1F']},
  {f: '06_juin', mois: 'Juin', t: ['J’ai testé un resto en *Argentine*'], n: ['C’est les vacances, on profite'], y: .185, c: ['#F3DE93', '#CFA436']},
  {f: '07_juillet', mois: 'Juillet', t: ['Les Fêtes de *Bayonne*'], n: ['Sans commentaire...'], y: .165, z: 1.06, cx: .53, c: ['#FF7B7B', '#E3142F']},
  {f: '08_aout', mois: 'Août', t: [`*Bêp Chay*${N}: meilleur resto`, 'végétarien, un vrai banger'], y: .175, c: ['#D9F08A', '#8DBB2E']},
  {f: '09_septembre', mois: 'Septembre', t: [`Vous êtes *10${N}000*${N}!`], n: ['MERCIII'], y: 0, c: ['#FF7B8E', '#C8102E'], h: 1350},
  {f: '10_octobre', mois: 'Octobre', t: [`Je lance ma série${N}: le meilleur *kebab*`, `de Toulouse. Et je cherche encore${N}!`], n: ['Oupsi, pas la meilleure série pour un régime'], y: .07, c: ['#A9D4FF', '#4C93DB']},
  {f: '11_novembre', mois: 'Novembre', t: [`*Barricot* version Halloween${N}:`, 'expérience géniale'], n: ['Ça valait les kilos pris'], y: .28, c: ['#FF8466', '#F02A12']},
  {f: '12_decembre', mois: 'Décembre', t: ['Ma soirée des *10K*,', 'au-delà de mes espérances'], n: ['Top, j’ai rien mangé à cette soirée'], y: .28, z: 1.12, cx: .46, c: ['#FFC9A0', '#EE8A4A']},
];
const src = (f: string) => staticFile(`carrousel/${f}.png`);
const degrade = (c: [string, string]): React.CSSProperties => ({
  background: `linear-gradient(180deg, ${c[0]} 12%, ${c[1]} 88%)`, WebkitBackgroundClip: 'text', color: 'transparent',
});
const Ligne: React.FC<{t: string; c: string}> = ({t, c}) => (
  <div style={{whiteSpace: 'nowrap'}}>{t.split('*').map((p, i) => <span key={i} style={{color: i % 2 ? c : '#fff'}}>{p}</span>)}</div>
);

const SlideMois: React.FC<{i: number}> = ({i}) => {
  const s = SL[i]; const w = 1080 * (s.z ?? 1); const H = (s.h ?? 1920) * w / 1080;
  const left = Math.min(0, Math.max(1080 - w, 540 - (s.cx ?? .5) * w)); const top = Math.min(0, Math.max(1350 - H, -s.y * H));
  return (
    <AbsoluteFill style={{background: '#111', overflow: 'hidden'}}>
      <Img src={src(s.f)} style={{position: 'absolute', left, top, width: w}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 58%, rgba(0,0,0,.55) 75%, rgba(0,0,0,.82) 100%)'}} />
      <div style={{position: 'absolute', left: 90, right: 90, bottom: 102, textAlign: 'center', fontFamily: TITRE, textTransform: 'uppercase'}}>
        <div style={{filter: 'drop-shadow(0 5px 10px rgba(0,0,0,.75))', fontSize: S.mois, lineHeight: 1.14}}>
          <span style={{...degrade(s.c), padding: '0 8px'}}>{s.mois}</span>
        </div>
        <div style={{fontSize: S.titre, lineHeight: 1.18, letterSpacing: .5, textShadow: S.ombre}}>{s.t.map((l) => <Ligne key={l} t={l} c={s.c[0]} />)}</div>
        {s.n ? <div style={{fontFamily: NOTE, textTransform: 'none', fontSize: S.note, lineHeight: 1.05, marginTop: 6, color: '#FFF6E3', transform: 'rotate(-1.5deg)', textShadow: S.ombre, whiteSpace: 'nowrap'}}>{s.n.map((l) => <div key={l}>{l}</div>)}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// Couverture : placement choisi par Harry (homard en haut, Bayonne en bas)
const G: [string, number, number, number][] = [ // fichier, largeur affichée, décalage x, décalage y
  ['01_janvier', 560, -13, -283], ['10_octobre', 545, 0, -30], ['07_juillet', 560, -23, 0], ['11_novembre', 560, 0, -190],
];
const Couverture: React.FC<{o: string; f: string}> = ({o, f: fin}) => (
  <AbsoluteFill style={{background: '#000'}}>
    {G.map(([f, w, x, y], i) => (
      <div key={f} style={{position: 'absolute', left: (i % 2) * 543, top: i < 2 ? 0 : 678, width: 537, height: 672, overflow: 'hidden'}}>
        <Img src={src(f)} style={{position: 'absolute', left: x, top: y, width: w}} />
      </div>
    ))}
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 36%, rgba(0,0,0,.72) 45%, rgba(0,0,0,.72) 57%, rgba(0,0,0,0) 66%, rgba(0,0,0,0) 80%, rgba(0,0,0,.8) 96%)'}} />
    <div style={{position: 'absolute', left: 90, right: 90, top: 562, textAlign: 'center', fontFamily: TITRE, textTransform: 'uppercase', filter: 'drop-shadow(0 6px 12px rgba(0,0,0,.8))'}}>
      <div style={{fontSize: 118, lineHeight: 1.12, color: '#fff'}}>{o}J’ai rien fait</div>
      <div style={{fontSize: 118, lineHeight: 1.12}}><span style={degrade(['#FFE98A', '#F2A900'])}>cette année{fin}</span></div>
    </div>
    <div style={{position: 'absolute', left: 90, right: 90, bottom: 90, textAlign: 'center', fontFamily: NOTE, fontSize: 84, lineHeight: 1, color: '#fff', textShadow: S.ombre}}>alors que...</div>
  </AbsoluteFill>
);

const Compteur: React.FC = () => <InstaIntro hit={2} />;
registerRoot(() => (
  <>
    <Composition id="Compteur10k" component={Compteur} durationInFrames={9000} fps={30} width={1080} height={1350} />
    <Still id="couverture" component={Couverture} defaultProps={{o: '«\u00a0', f: '\u00a0»'}} width={1080} height={1350} />
    {SL.map((s, i) => <Still key={s.f} id={s.f.slice(3)} component={SlideMois} defaultProps={{i}} width={1080} height={1350} />)}
  </>
));
