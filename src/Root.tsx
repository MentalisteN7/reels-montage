import React from 'react';
import {Composition, AbsoluteFill, useCurrentFrame, interpolate} from 'remotion';
import {Marcello, MARCELLO_FRAMES} from './episodes/marcello/Marcello';
import {Aligofest, ALIGOFEST_FRAMES} from './episodes/aligofest/Aligofest';
import {Halloween, HALLOWEEN_FRAMES} from './episodes/halloween/Halloween';
import {NoelTrempe, NOEL_TREMPE_FRAMES} from './episodes/noel_trempe/NoelTrempe';
import {NoelPapinette, NOEL_PAPINETTE_FRAMES} from './episodes/noel_papinette/NoelPapinette';
import {NoelCamion, NOEL_CAMION_FRAMES} from './episodes/noel_camion/NoelCamion';
import {Pitaya, PITAYA_FRAMES} from './episodes/pitaya/Pitaya';
import {Pillon, PILLON_FRAMES} from './episodes/pillon/Pillon';
import {SousTitres, framesOf, EDLS} from './episodes/soustitres/SousTitres';
import {LogoNoir, LogoNoirMini, LogoNoirRedresse, LogoNoirDemo, DEMO_NOIR_FRAMES, REDRESSE_FRAMES, LogoAnim, LogoMini, LogoFixe, LogoTitre, LogoApercu, RYTHMES, TENUE, MINI_FRAMES, TITRE_FRAMES, APERCU_FRAMES} from './logo/GuestLogo';
import {Alexis, framesOf as alexisFrames} from './episodes/alexis/Alexis';
import {Recap10k, recapFrames, RECAP_KEYS} from './episodes/recap10k/Recap10k';
import {Soiree10k, SOIREE10K_FRAMES} from './episodes/soiree10k/Soiree10k';
import {Top10, TOP10_FRAMES} from './episodes/top10/Top10';
import {Adresses10k, ADRESSES10K_FRAMES} from './episodes/adresses10k/Adresses10k';
import {Story10k, STORY_IDS, storyFrames, Gagnants10k} from './episodes/stories10k/Stories10k';
import {Resolutions, RESOLUTIONS_FRAMES} from './episodes/resolutions/Resolutions';
import {Annonce10k,ANNONCE10K_A_FRAMES, ANNONCE10K_B_FRAMES} from './episodes/10k/Annonce10k';

const Test: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#f2f0ec', justifyContent: 'center', alignItems: 'center'}}>
      <div style={{color: '#d0021b', fontSize: 90, fontWeight: 800, opacity: interpolate(f, [0, 15], [0, 1])}}>
        Test Remotion
      </div>
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <>
    <Composition id="Resolutions" component={Resolutions} durationInFrames={RESOLUTIONS_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Test" component={Test} durationInFrames={30} fps={30} width={1080} height={1920} />
    <Composition id="Marcello" component={Marcello} durationInFrames={MARCELLO_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Aligofest" component={Aligofest} durationInFrames={ALIGOFEST_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Halloween" component={Halloween} durationInFrames={HALLOWEEN_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="NoelTrempe" component={NoelTrempe} durationInFrames={NOEL_TREMPE_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="NoelPapinette" component={NoelPapinette} durationInFrames={NOEL_PAPINETTE_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="NoelCamion" component={NoelCamion} durationInFrames={NOEL_CAMION_FRAMES} fps={30} width={1080} height={1920} />
    {STORY_IDS.map((id) => <Composition key={id} id={`Story10k-${id}`} component={Story10k} defaultProps={{id}} durationInFrames={storyFrames(id)} fps={30} width={1080} height={1920} />)}
    <Composition id="Story10k-gagnants-photos" component={Gagnants10k} durationInFrames={30} fps={30} width={1080} height={1920} />
    <Composition id="Top10" component={Top10} defaultProps={{textesSeuls: false}} durationInFrames={TOP10_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Adresses10k" component={Adresses10k} durationInFrames={ADRESSES10K_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Soiree10k" component={Soiree10k} durationInFrames={SOIREE10K_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Pitaya" component={Pitaya} durationInFrames={PITAYA_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Pillon" component={Pillon} durationInFrames={PILLON_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Annonce10kA" component={Annonce10k} defaultProps={{v: 'A' as const}} durationInFrames={ANNONCE10K_A_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Annonce10kA-transp" component={Annonce10k} defaultProps={{v: 'A' as const, look: 'transp' as const}} durationInFrames={ANNONCE10K_A_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Annonce10kB" component={Annonce10k} defaultProps={{v: 'B' as const}} durationInFrames={ANNONCE10K_B_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="AlexisB-jaune" component={Alexis} defaultProps={{v: 'B', accent: 'tomate' as const, hlStyle: 'jaune' as const}} durationInFrames={alexisFrames('B')} fps={30} width={1080} height={1920} />
    <Composition id="AlexisB-jaune-inverse" component={Alexis} defaultProps={{v: 'B', accent: 'tomate' as const, hlStyle: 'jaune' as const, carton: 'inverse' as const}} durationInFrames={alexisFrames('B')} fps={30} width={1080} height={1920} />
    {(['douce', 'punchy'] as const).map((r) => (
      <React.Fragment key={r}>
        <Composition id={`Logo-${r}`} component={LogoAnim} defaultProps={{rythme: r}} durationInFrames={RYTHMES[r].duree + TENUE} fps={30} width={1080} height={1920} />
        <Composition id={`LogoTitre-${r}`} component={LogoTitre} defaultProps={{rythme: r}} durationInFrames={TITRE_FRAMES} fps={30} width={1080} height={1920} />
      </React.Fragment>
    ))}
    <Composition id="Logo-mini" component={LogoMini} durationInFrames={MINI_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Logo-fixe" component={LogoFixe} durationInFrames={1} fps={30} width={1080} height={1920} />
    <Composition id="Logo-noir" component={LogoNoir} durationInFrames={RYTHMES.douce.duree + TENUE} fps={30} width={1080} height={1920} />
    <Composition id="Logo-noir-mini" component={LogoNoirMini} durationInFrames={MINI_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Logo-noir-redresse" component={LogoNoirRedresse} durationInFrames={REDRESSE_FRAMES + TENUE} fps={30} width={1080} height={1920} />
    <Composition id="Logo-noir-demo" component={LogoNoirDemo} durationInFrames={DEMO_NOIR_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Logo-apercu" component={LogoApercu} durationInFrames={APERCU_FRAMES} fps={30} width={1080} height={1920} />
    {RECAP_KEYS.map((v) => (
      <Composition key={v} id={`Recap10k${v}`} component={Recap10k} defaultProps={{v}} durationInFrames={recapFrames(v)} fps={30} width={1080} height={1920} />
    ))}
    {Object.keys(EDLS).map((ep) => (
      <Composition key={ep} id={`ST-${ep}`} component={SousTitres} defaultProps={{ep}} durationInFrames={framesOf(ep)}
        fps={EDLS[ep].fps} width={1080} height={1920} />
    ))}
  </>
);
