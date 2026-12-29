"""Top 10 2026 : grille rythmique -> extraction des plans (rushes en LECTURE SEULE) -> fond.mp4 + edl.json
Usage : python src/episodes/top10/build_plans.py   (saute les plans deja extraits a l'identique)"""
import json,math,os,subprocess
from concurrent.futures import ThreadPoolExecutor
G='D:/Harrison/Influencer/Guest-Lunch';OUT='public/rushes/top10';FPS=30
BEAT=7.10/12                       # 101,4 bpm mesure sur l'extrait
fr=lambda b: round(b*BEAT*FPS)
# --- hook : 15 plans en 4 temps, coupe a la double croche, le dernier tient 2 crans. (dossier/rush, tc, luminosite)
HOOK=[('ligot/02 RUSHES/20261103_210200',6.4,87),('dozzo/02 RUSHES/20260331_212023',5.3,85),('le_roll/02 RUSHES/20260129_211224',1.6,94),
('nachos/02 RUSHES/balma_gramont/20260409_202726',3.8,109),('les_thermes/02 RUSHES/20260413_205534',2.6,102),('o_ptit_garonnais/02 RUSHES/20260925_130735',1.1,109),
('viko_house/02 RUSHES/20260326_130512',2.1,104),('marrakech/02 RUSHES/20251130_132329',5.3,98),('master_sushi/02 RUSHES/20260411_124432',1.5,102),
('mangez_et_barrez_vous/02 RUSHES/20260610_203859',.3,112),('yujo_ramen/02 RUSHES/20251216_204404',0,105),('pizzeria_alexis/02 RUSHES/20260506_205600',2.0,81),
('le_detaillant/02 RUSHES/20260731_123915',2.9,123),('soclo/02 RUSHES/20260620_134244',5.9,116),('faiparla/02 RUSHES/20260113_194147',1.7,105)]
# --- decompte : n, nom (| = 2 lignes), phrase, [(rush, tc)]
R=lambda d,*p:[(f'{d}/02 RUSHES/{a}',t) for a,t in p]
TOP=[(10,'Mac Ankara','Meilleur kebab testé|en 2026',R('mac_ankara',('20261016_124446',.7),('20261016_124628',.2),('20261016_125148',10.75))),
(9,'Matsuya','Meilleur buffet|à volonté japonais',R('matsuya',('20260115_131337',.9),('20260115_141200',.5),('20260115_123347',6.7))),
(8,'Jeez','Des burgers dès 6,90 €',R('jeez',('20260216_195651',1.3),('20260216_195628',1.7),('20260216_200420',10.04))),
(7,'Le May','Menu dès 15 €,|bonne franquette',R('le_may_2',('20260315_210429',.7),('20260315_210155',1.6),('20260315_215414',13.4))),
(6,'Les Grands Buffets|de Narbonne','À faire une fois, avant que|ce soit 100 € par tête',R('buffet_de_narbonne',('20251125_210309',5.8),('20251125_204920',1.6),('20251125_222827',14.85))),
(5,'Marché Saint-Aubin','Go go go, tout y est génial',R('marche_st_aubin',('20251214_110520',.9),('20251214_111113',.7),('20251214_123656',1.6))),
(4,'Le Mami-Wata','Afrique et Antilles,|une vraie pépite cachée',R('mami_wata',('20260427_210543',26.4),('20260427_220526',3.0),('20260427_211510',7.1))),
(3,'Hop Seng','42 ans d’existence,|juste excellent',R('hop_seng',('20260127_210441',2.74),('20260127_210307',1.24),('20260127_210716',1.0))),
(2,'Joshore Road','Mon indien préféré',R('joshore_road',('20260423_204217',0),('20260423_211344',3.84),('20260423_204649',1.83))),
(1,'Bêp Chay','Meilleur végétarien testé|en 2026',R('bep_chay',('20260618_131301',0),('20260618_131405',.83),('20260618_133528',6.07)))]
RYTHME={1:[2,2,3]}   # en temps ; TOUS les restos = 3 plans 2/1,5/1,5 (Harry V6), sauf le n°1 : 7 temps
plans=[];lieux=[]
for i,(p,t,l) in enumerate(HOOK): plans.append(dict(id=f'H{i+1:02d}',src=p,tc=t,a=fr(i/4),b=fr((i+1)/4 if i<14 else 4),lum=l))
b=4
for n,nom,ph,sh in TOP:
    d=RYTHME.get(n,[2,1.5,1.5]);s=b
    for k,(p,t) in enumerate(sh): plans.append(dict(id=f'{n}{"ABCDE"[k]}',src=p,tc=t,a=fr(b),b=fr(b+d[k])));b+=d[k]
    lieux.append(dict(n=n,nom=nom.split('|'),phrase=ph.split('|'),a=fr(s),b=fr(b)))
TRANSPOSE={'le_may_2/02 RUSHES/20260315_210429'}
# recadrages (source 4K) pour degager les visages du texte fixe : largeur, hauteur, x, y
CADRE={'7C':(1350,2400,135,0),'6C':(1350,2400,0,300),'10C':(1512,2688,216,0),'2C':(1512,2688,432,0),'1C':(1566,2784,130,0)}
def ext(p):
    n=p['b']-p['a'];vf=('transpose=1,' if p['src'] in TRANSPOSE else '')+'fps=30,scale=1080:1920:flags=lanczos,setsar=1'
    if p['id'] in CADRE: vf+=',scale={}:{}:flags=lanczos,crop=1080:1920:{}:{}'.format(*CADRE[p['id']])
    if 'lum' in p:
        g=min(1.2,max(.85,math.log(p['lum']/255)/math.log(103/255)));vf+=f',eq=gamma={g:.3f}'
    o=f"{OUT}/plans/{p['id']}.mp4";key=f"{p['src']}|{p['tc']}|{n}|{vf}"
    if os.path.exists(o) and os.path.exists(o+'.key') and open(o+'.key').read()==key: return
    r=subprocess.run(['ffmpeg','-v','error','-y','-hwaccel','d3d11va','-ss',str(p['tc']),'-i',f"{G}/{p['src']}.mp4",'-an','-vf',vf+',format=yuv420p','-frames:v',str(n),
      '-c:v','libx264','-preset','veryfast','-crf','13','-threads','3','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','15360',o],capture_output=True,text=True)
    c=subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip().strip(',')
    if r.returncode or c!=str(n): print('PROBLEME',p['id'],'images',c,'/',n,r.stderr[:200])
    else: open(o+'.key','w').write(key)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: list(ex.map(ext,plans))
    open(f'{OUT}/liste.txt','w').write(''.join(f"file 'plans/{p['id']}.mp4'\n" for p in plans))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',f'{OUT}/liste.txt','-c','copy',f'{OUT}/fond.mp4'],check=True)
    json.dump(dict(fps=FPS,frames=fr(b),hook=fr(4),beat=BEAT,lieux=lieux,plans=plans),open('src/episodes/top10/edl.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print('images',fr(b),'duree %.2f s'%(fr(b)/30),'hook',fr(4))
