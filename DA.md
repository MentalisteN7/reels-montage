# Direction Artistique — Reels

> Statuts : 🟡 observé par Claude (à valider) · ✅ validé · ✏️ corrigé
> Référence analysée : « Mac Ankara » — Episode 2, *Meilleur Kebab de Toulouse* (57 s)
> Planches : `docs/ref/sheet0-3.jpg` (1 image par plan, numérotés 0→47), `docs/ref/hisheet.jpg`

## 1. Format technique
- 🟡 1080×1920 (9:16), 29.97 fps, H.264 ~20 Mb/s, AAC 48 kHz stéréo
- ✏️ Durée cible : **60 s – 90 s** (réf. Mac Ankara : 57 s)
- 🟡 Tourné au smartphone, à la main (pas de stabilisateur visible)
- ✅ Rushes à 60/120/240 fps (le téléphone change seul de cadence) : **toujours traités à vitesse réelle, conformés en 30 fps. Pas de ralenti.**

## 2. Concept / série
- ✅ Page Instagram/TikTok **@guestlunch** : je (Harry, « l'influenceur en carton ») mange avec des amis.
  **Je décris le resto, ce sont les invités qui notent.**
- ✅ Notes sur **cartons** façon *Un dîner presque parfait* (feuille blanche, note au feutre)
- ✅ « Meilleur Kebab de Toulouse » = nouvelle série *dans* Guest Lunch (épisodes numérotés, classement cumulé).
  La réf. analysée est un épisode spécial de cette série.
- 🟡 Ton : humour, surnoms pour chaque invité (« Goose le bulldog », « Erwan le rugbyman », « Ulrich le runner fou »)

## 3. Structure (timecodes de la réf.)
| Bloc | TC | Contenu | Plans |
|---|---|---|---|
| Hook | 0:00–0:03 | ✅ **5 plans dans les 3 premières secondes**, belles images qui donnent envie (voir §4bis) | ~0,5 s/plan |
| Carton titre | 0:01.6–0:02.8 | « Episode N » + « Meilleur Kebab de Toulouse » | ~1,2 s |
| Dégustation | 0:02.8–0:12 | Bouchées, gros plans food, réactions | 0,5–1 s/plan |
| Présentation lieu | 0:12–0:21 | Façade, carte Google Maps en overlay, intérieur, menu/prix | 1–2 s/plan |
| Avis invités | 0:21–0:44 | Face cam devant la façade (micro-cravate à la main) + B-roll de leur assiette/bouchée | plans longs 1,5–7 s |
| Carton résultat | 0:44–0:45 | Note du lieu + classement cumulé | ~1 s |
| Outro | 0:45–0:57 | Retour sur moi qui mange (✏️ dernier plan = premier plan : hasard, pas une règle) | |

## 4. Rythme
- 🟡 48 plans / 57 s → **~1,2 s par plan en moyenne**
- 🟡 (13/11/2026, `docs/stats/ANALYSE_TYPES_RYTHME.md`) Sur 16 Reels : plus c'est découpé, plus ça marche (Spearman −0,51). Top 3 du compte à **1,2–1,3 s/plan** ; ≥ 40k vues : médiane 1,39 s/plan, < 40k : 1,71. Cible proposée **1,0–1,3 s/plan**, ≥ 4 plans dans les 3 premières secondes
- 🟡 Hook ultra rapide (0,43 s/plan), parties « avis » beaucoup plus posées
- ✅ Coupes franches uniquement — pas de transitions
- ✅ Pas de zoom dans la réf. Autorisé mais **très très peu** (ponctuel, pour souligner une réaction ou un détail)

## 4bis. Pourquoi le hook marche (plans 0→3 de la réf.)
- 🟡 **Un visage d'abord** (plan 0) : Harry regard caméra, yeux grands ouverts, kebab tenu près du visage → connexion + promesse
- 🟡 **Matière / texture** (plan 1) : main qui ouvre le pain, viande et sauce débordantes, très serré → « food porn »
- 🟡 **Vue d'ensemble / abondance** (plan 2) : plongée verticale sur toute la table → on comprend la quantité et le contexte
- 🟡 **Action** (plan 3) : grosse bouchée en très gros plan → mouvement + envie
- 🟡 Règles qui en découlent : varier l'échelle à chaque plan (visage → macro → plongée → bouchée), toujours **une main ou une bouche en action**, nourriture qui remplit le cadre, couleurs chaudes (frites, sauce, fromage)
- 🟡 La voix off commence dès la 1re frame avec la promesse : « Je cherche le meilleur kebab de Toulouse… »

## 5. Cartons (titre & résultat)
- 🟡 Fond : texture **papier blanc froissé** plein écran
- ✅ **Série Kebab : garder cette DA et l'améliorer. Autres séries : innover (nouvelle DA à proposer).**
- ✅ À recréer moi-même (texture papier, typos, détourage)
- ✏️ (v4, d'après la réf. Kebab image par image) **Animation du carton titre** : ~36 images (1,2 s). Papier : la texture reste **12 images, puis son reflet miroir 12 images**, et ainsi de suite (pas de tremblement). Plat détouré : apparaît à l'image 1 avec un **zoom/dézoom** (petit → trop gros → taille finale en ~6 images), puis **rotation lente** sur tout le carton (Harry : « de -45° à 45° » ; mesuré dans la réf. ≈ -4,5° → +4,5° — à confirmer). Textes rouges fixes, sans animation. **Son « pop »** à l'apparition du plat (pas de whoosh). ✏️ (v7) **Utiliser le pop d'Harry** : `D:\Harrison\Influencer\sound_effects\pop.mp4` (copié en `public/sfx/pop_harry.wav`), posé au début du carton / de la carte Maps, niveau d'origine
- ✏️ **Carton titre de présentation = la DA Kebab pour tous les épisodes** (Marcello v2 → v3) : papier froissé **qui bouge** (stop-motion, la feuille change de pose toutes les 3 images), photo du plat **détourée en sticker** (liseré blanc) en haut, textes **rouges** en bas (petite ligne fine + nom du lieu en slab gras). Texture papier fournie par Harry : `public/img/paper.jpg`
- ✅ Hors série Kebab, carton titre **posé sur le mot de la voix off qui nomme le lieu** (ex. « On se retrouve chez *Marcello* ») → pas besoin de voix off dédiée
- ✅ Carton résultat sans voix off : les notes des invités apparaissent une à une (SFX) puis la moyenne — **validé (« TOP ! », Marcello v1)**
- ✏️ (Noël ép. 3 V2, 12/12 — Harry : « ça ne doit pas se reproduire ») **ZONE SÛRE Insta/TikTok pour TOUT carton plein écran (titre, résultat, Maps) et tout texte** (1080×1920) :
  - marges **≥ 90 px à gauche et à droite** (x 90 → 990) ; rien au-dessus de **y 220** (en-tête Insta, onglets TikTok) ; rien sous **y 1440** (pseudo, légende, musique) ;
  - **entre y 800 et 1700 : rien au-delà de x 900** (colonne j'aime / commentaire / partage) → un texte centré dans cette bande fait **≤ 720 px de large** ;
  - **nom trop long → 2 lignes** (« Les Mecs / au Camion ») plutôt que de déborder ou de rapetisser (cf. §14) ; réduire le sticker si besoin pour tenir en hauteur ;
  - **contrôle obligatoire avant chaque rendu** : `npx remotion still <Compo> carton.png --frame=<N>` sur chaque carton puis `python tools/zone_sure.py carton.png` → doit dire OK.
- 🟡 Titre : photo de l'assiette **détourée façon sticker** (liseré blanc) en haut + texte centré en bas
  - « Episode 2 » : rouge, sans-serif fin
  - « Meilleur Kebab de Toulouse » : rouge (~#D0021B), **serif slab gras**, 2 lignes
  - Animation : l'assiette semble se révéler de gauche à droite (wipe) — *incertain*
- 🟡 Résultat : même papier, **police script/manuscrite rouge** : « Mac Ankara 8 / 10 », puis « 1er : … 8/10 / 2ème : Délices d'Orient 6/10 »

## 6. Overlays
- ✅ Carte **Google Maps** incrustée sur un plan de rue — **à garder**
  - ✏️ Format = **carte compacte : nom du lieu + ligne de note** (« 4,4 ★★★★★ (398) »), fond blanc, comme dans la réf. Kebab (« Le Regal d'Orient 4,5 ★ (2 566) »). Pas la photo de la fiche.
  - ✏️ **Petite** : ~55 % de la largeur (600 px sur 1080), en haut (~15 %), comme la réf. Kebab — la v2 à 880 px était trop grosse
  - ✅ Ajouter des **bruitages** d'apparition (pop-up, etc.) ; ✅ animation d'apparition « pop » (ressort) validée
  - ✅ C'est moi (Claude) qui vais chercher la capture
- ✅ **Titres « surnoms »** en haut de l'écran (~13 % de la hauteur), texte blanc sur 2 lignes, ombre douce, pas de fond
  - ✏️ (v4) **Sobre, rien d'extravagant** : police type TikTok « Classique » semi-grasse, blanc, ombre légère
  - ✏️ (v5) **Contour noir** autour des lettres (Harry « surligne en noir les bordures ») — mesuré sur le Kebab publié : trait fin ≈ 4 px en 1080p, police grasse (~700), ~76 px
  - ✏️ (v5) **Jamais deux fois la même entrée ni la même sortie dans une vidéo** (v4 : Guigui avait la même entrée que Harry). Harry utilise les animations texte de **CapCut** (simples) : glissé, montée, machine à écrire, balayage, zoom / sortie glissée, vers le haut, flou, vers le bas, rétrécit
  - ✏️ **Chaque surnom a une entrée/sortie différente** (réf. Kebab : glissé depuis la droite en italique + flou → sortie glissée à gauche ; montée en fondu → sortie vers le haut en fondu) — ~8 images d'entrée, ~7 de sortie, ~2,7 s à l'écran
  - ✏️ **Démarre dès que la personne est annoncée** (Harry : dès le début de « Sinon moi c'est Harry », Top 3 v6) (mot de la VO « … avec *Guigui* »), pas au début de son interview
  - ✅ Harry dit souvent les surnoms en voix off ; à décider **au cas par cas** (Marcello : oubliés en VO)
  - Fiche prénoms / surnoms / visages : `docs/invites/`
  - Harry : « L'influenceur / en carton » sur **Harry à l'image** (il mange face cam) quand il se présente
  - Invités : « Le bouledogue / & / Sa sœur », « Le Rugbyman / & / L'expert » au moment où on présente l'invité
  - Animation : entrée rapide (glissé depuis la droite avec flou de mouvement, ~4 images) ou fondu + flou ; ~2,5-3 s à l'écran
- ✅ **Harry à l'image** : quand la VO dit « moi c'est Harry », montrer **Harry** (selfie / face cam), jamais un invité. Harry filme : ses selfies sont reconnaissables (rush face caméra frontale).
- ✅ Sous-titres : **oui** — voir §6bis

## 6bis. Sous-titres
- ✏️ (v4) **Aucune animation** sur les sous-titres (pas de zoom/dézoom) : juste l'affichage, mots clés en jaune
- ✏️ Police : **TikTok Sans** (la police « Classique » de TikTok, libre, Google Fonts), graisse ~700, **blanc avec fin contour noir** + légère ombre
- ✏️ (v5) **Mot(s) clé(s) en jaune exact #F0FF00** (RGB 240,255,0, jaune-vert citron, mesuré au pixel sur le Kebab publié ; la v4 en #FFF200 tirait vers l'orange), **un peu plus gros** que les petits mots (« **Palais** de **justice** », « **L'influenceur** en **carton** ») — 1 ou 2 mots par apparition
- ✏️ **4 mots max, UNE seule ligne par apparition** (jamais 2 lignes)
- ✏️ **Découpe cohérente avec le sens de la phrase**, pas seulement le rythme : « Les meilleures pizzas » / « de Toulouse », jamais « Les meilleures pizzas de » / « Toulouse ». Ne jamais finir une apparition sur un petit mot (de, les, à, et, une…).
- ✅ Placement **hors des zones d'UI TikTok/Insta** : centré, vers ~62 % de la hauteur, largeur max ~75 %
- ✅ **Emojis uniquement pendant les 5 premières secondes**, ✏️ **en fin de phrase, sur une ligne à part** (sous le texte), pas sur la même ligne
- ✅ Rien n'est figé : style amené à évoluer, garder ça paramétrable
- ✅ Paroles des invités : **corriger les fautes** dans les sous-titres (ne pas transcrire mot à mot les erreurs)

## 7. Image / étalonnage
- ✅ Look naturel, pas de LUT marquée, ciel couvert, couleurs telles que sorties du téléphone
- 🟡 Gros plans food très serrés, souvent plongée ; visages proches en grand-angle

## 8. Son
- ✅ **Pas de musique**
- ✅ **Voix off de Harry enregistrée à part**, posée sur les rushes ; puis passages où les invités parlent face cam (son direct, micro-cravate)
- ✏️ (v5) **Pluie / bruit de fond** (Marcello, passage de Meg) : c'était la pluie, pas un défaut de traitement. Dans Premiere, Harry applique le préréglage **Essential Sound « Dialogue »** (Restauration + Clarté) sur toutes les paroles → piste pour la suite : réduction de bruit douce sur les interviews tournées dehors, à valider à l'oreille
- ✏️ (v4) **Qualité du son des interviews** : garder la qualité d'origine, juste **monter le volume sans saturer** (pas de traitement « amélioration »). Les micro-cravates sont déjà très forts au tournage (crêtes à 0 dB) → mixage depuis les fichiers originaux, gain fixe, limiteur à -1 dB
- ✏️ Pas de whoosh sur le carton titre (bruit bizarre) → pop
- ✅ Audio continu, **aucun blanc — priorité n°1 du dynamisme**
  - ✏️ **Fin de phrase coupée 1-2 images avant la fin du mot** : on comprend le mot mais on raccourcit la dernière syllabe (« restau-rant » : la syllabe dure 3-4 images, en garder 2)
  - ✏️ **Aucun silence entre les phrases de VO** (on enchaîne directement)
  - ✏️ Invités : **couper les « euh », hésitations et silences** dans les interviews
  - ✏️ Pour cacher ces coupes : **plan de plat / B-roll par-dessus** (on n'entend que la voix) — déjà bien fait, à systématiser
  - ✏️ (v3) **Rogner encore quelques images à gauche et à droite de chaque coupe** pour accélérer la parole : attaque prise au ras, fin raccourcie de ~2 images. Limite constatée : à ~2,7 images on mange les mots courts de fin (« dix », « neuf ») → **les notes des invités ne sont presque pas rognées**
- ✅ Bruitages (SFX) sur les overlays (pop-up Google Maps…) — banques libres de droits (Mixkit…), Harry n'a pas de banque perso
- ✅ **L'ordre des phrases de la voix off est intouchable.** On choisit la meilleure prise de chaque phrase, on peut resserrer les silences, jamais réordonner.
- ✅ Son direct des rushes (réactions à table) : en général non (mauvais son) ; seulement s'il est propre et s'intègre bien.
- ✅ Les blagues de la voix off restent telles quelles (ex. « les meilleures pizzas de Toulouse se trouvent à Toulouse », « ami d'enfance depuis un an »).
- ✅ Harry ne teste que des restos à Toulouse.
- Transcription : `tools/transcribe.py` (faster-whisper medium, FR, timestamps par mot) — voir `docs/ref/macankara.words.json`

### Script de la réf. (pattern de narration)
1. Promesse : « Je cherche le meilleur kebab de Toulouse et pour ce 2e épisode je teste le meilleur selon vous. »
2. Signature : « Moi c'est Harry, l'influenceur en carton, et je m'engage à… »
3. Lieu + localisation : « Rendez-vous chez Mac Ankara à 2 min du Capitole. »
4. Déco / prix avec une vanne
5. Invité n°1 présenté avec un surnom → il décrit son plat → montre son carton → justifie la note
6. Invité n°2 idem
7. Moyenne + classement : « On termine avec une moyenne de 8/10, il prend la tête de la compétition. »
8. Sortie : « À bientôt pour le prochain kebab. »

## 9. À ne jamais faire
- (à compléter)

## 10. Patterns du compte @guestlunch (analyse en cours : 2 Reels / 16)
Réfs : Mac Ankara (57 s, 48 plans, ~1,2 s/plan) · La Côte de Bœuf (63 s, 41 plans, ~1,5 s/plan, `docs/ref/cote/`)
- 🟡 **Phrase d'accroche qui interpelle le spectateur au « tu »** et cible un besoin : « Si t'es fauché mais que t'adores la bonne viande, j'ai trouvé le resto idéal pour toi. »
- 🟡 **Signature fixe à ~3-5 s** : « Moi c'est Harry, l'influenceur en carton, et je… »
- ✅ **« PAS CHER » + viande = ce qui a le mieux marché** (confirmé par Harry)
- 🟡 Hook visuel Côte de Bœuf : plongée table pleine → **flammes du grill** (mouvement + chaleur) → dessert à la cuillère (texture) → invité qui mange. Toujours 5 plans / 3 s
- 🟡 Présentation lieu : extérieur (enseigne, rue), entrée, déco intérieure, ardoise/menu + **prix toujours dits**
- 🟡 Invités récurrents avec surnom (Goose le bulldog, Erwan le rugbyman…) — interviewés **devant la façade**, micro-cravate, carton de note
- ✏️ Pendant qu'un invité décrit son plat → **B-roll du BON plat qu'il nomme** (synchro parole/image). Vérifier chaque insert (planche plan + sous-titre) : pas de pizza mortadelle quand on parle de la tartufata
- ✏️ **Début d'interview** : « Alors moi j'ai pris un… » → on voit l'invité (~0,6 s, titre surnom) puis **le plat apparaît sur le mot du plat**, ensuite on **jongle** : plat → description (gros plan) → invité qui parle → invité qui mange → …
- 🟡 (v6, mesuré sur les 84 projets Premiere d'Harry) **Le visage de l'invité domine** : le B-roll ne couvre que ~23 % du temps d'interview (2–3 inserts de ~1,2–1,5 s par invité, sur les plats nommés) et **~76 % des coupes internes restent en jump cut visible** — on ne cache pas chaque coupe. Pas de prise face cam > ~4 s sans insert
- 🟡 (v6) **Accroche** : glisser un **teaser du carton de note** (invité qui brandit son 10) dans les 5 premières secondes (Jeez, Le Roll)
- 🟡 (v6) **Présentation d'Harry** : jump cuts du même rush de bouchée (sourire → bouchée → mâche → satisfait), ~0,8 s chacun (Les Thermes)
- Référence complète : `docs/montage_harry/COMMENT_HARRY_MONTE.md`
- 🟡 On **garde les moments drôles** (carton « 999 », « Merci pour cette blague »)
- 🟡 Fin avec **appel à l'engagement** (« si vous aimez ce personnage je le réinviterai », débat en commentaires)
- 🟡 La Côte de Bœuf : pas de carton titre, pas de sous-titres (cartons = nouveauté série Kebab)

## 11. Ce qui sépare les Reels qui marchent des autres (16 Reels analysés, 8 avec stats)
> n petit → tendances, pas des lois. Données : `docs/stats/`, analyses : `docs/analyses/`

| Reel | Vues | Save % | Plan moyen | Plans < 3 s | 1re phrase |
|---|---|---|---|---|---|
| Le Jeez | 226 k | 2,14 | 1,30 s | 4 | « Les burgers **les moins chers** de Toulouse, **tu devineras jamais** combien on a payé… » |
| Côte de Bœuf | 76 k | 1,52 | 1,54 s | 5 | « Si **t'es fauché** mais que t'adores la bonne viande… » |
| Les Thermes | 45 k | 1,57 | 1,75 s | 3 | « Les célèbres **nouilles de 2 mètres**… reviennent enfin » |
| Le Roll | 39 k | 2,30 | 1,39 s | 4 | « Des brioches gourmandes… à tester de toute urgence » |
| Maison du Curry | 25 k | 0,36 | **2,78 s** | 2 | « POV, tu juges les restos avec les copains… peut-être le meilleur indien » |
| Joshore Road | 17 k | 2,18 | 1,41 s | 3 | « Ce resto m'a fait redécouvrir la gastronomie indienne… » |
| Le May 2 | 15 k | 0,64 | 1,57 s | 3 | « Je vous ai négocié un bon plan… » |
| Bouillon Capitole | 12 k | 0,11 | **2,05 s** | 2 | « Quelle note pour ce plat ! » |

### Règles tirées
1. 🟡 **De la nourriture dans le cadre dès la 1re frame.** Bouchée, table pleine, plat qui déborde.
   Contre-exemples : Bouillon (2,7 s de place du Capitole avant le 1er plat → le pire score), Bep Chay (invité + façade d'abord).
2. 🟡 **1re phrase = prix bas / bon plan OU élément spectaculaire, avec une promesse ou une énigme** (« tu devineras jamais combien »).
   Une phrase sortie d'une interview (« Quelle note pour ce plat ») ne fonctionne pas comme hook.
3. 🟡 **Le top coupe plus vite** : ~1,3-1,5 s/plan, ≥ 4 plans dans les 3 premières secondes. Le moins bon est à 2 s/plan.
4. 🟡 **Abondance** : plongée sur une table remplie (Jeez, Côte de Bœuf, Joshore, Le May) = image de hook récurrente.
5. 🟡 **Le spectaculaire filmé en action** (nouilles de 2 m, flammes du grill) remplace le prix quand il n'y en a pas.
6. 🟡 Les Reels en dessous ont souvent un hook « description » (gastronomie, ambiance) sans prix ni promesse.
7. 🟡 Le Mood : ouvrir sur une **capture d'un média** (La Dépêche) = preuve sociale + prix (5 €) — piste à tester (pas de stats).

## 12. Vidéos « divers » (ni Guest Lunch ni test solo) — Aligofest, nov. 2026
- ✅ **Orthographe voulue : « toulousaign »** (toujours, dans « Fier d'être *toulousaign* »)
- ✏️ (10K v4) **Orthographe voulue : « copaign »** (« mon *copaign* », « tague le ou la copaign ») — même logique que « toulousaign »
- ✅ Carton titre (DA Kebab) pour présenter l'événement, même hors série
- ✅ Pas de surnom à l'écran pour les amis (Gouz, Marie) ; seulement Harry « L'influenceur en carton »
- ✅ Défi chiffré (« manger 5 assiettes ») → **compteur d'assiettes** à l'écran ; la VO est **interrompue par le son direct** des « Et d'une ! / Et de deux ! » face cam
- 🟡 Scores finaux en texte sur le dernier plan (pas de carton), **la vidéo finit sur la VO**, pas sur un bruitage
- 🟡 Son direct d'ambiance (foule, fanfare / peña baiona) sous la VO, très bas, quand il est propre
- ✅ Voix off : Harry répète une phrase quand il la rate → **toujours la dernière prise**
- ✏️ (v2) Compteur : **pas affiché en permanence** → il apparaît juste autour de chaque « Et de N » et disparaît peu après ; icônes = **l'assiette aligot-saucisse du carton titre** (pas des ronds)
- ✏️ (v2) **Ne jamais manger la fin d'un mot** en resserrant (« compèt », « attaqu », « direc », « a(vec) ») : la coupe se fait après la queue du mot, même si la vidéo s'allonge un peu
- ✏️ (v2) **Ce qu'on dit = ce qu'on voit** : chaque élément cité en VO (beer pong, cookies, peña…) doit apparaître à l'image sur son mot ; montrer l'**action** (foule portée pendant la peña) plutôt que juste les musiciens
- ✏️ (v2) Accroche : ouvrir sur le **plan le plus spectaculaire du lieu** (le cuisinier qui mélange l'aligot géant), assez long pour être lu (≥ 1,2 s) — un plan caché par le carton titre ne compte pas
- ✏️ (v2) Plans où Harry joue la comédie : prendre **à partir du moment où il joue**, jamais l'attente avant
- ✅ Harry aime les moments vrais où il galère (souffle à la 4e assiette) → les garder, en son direct
- ✏️ (v3) **Jamais deux plans du même rush à la suite** (coupe puis retour sur le même plan = bizarre, ex. présentation « Sinon moi c'est Harry ») → alterner avec un autre rush
- ✏️ (v3) Accroche : plans de **durée régulière** (~0,8 s chacun), pas un long puis des courts ; **Harry qui croque la saucisse dès l'accroche** (et dans sa présentation)
- ✏️ (v3) Musique sous droits (peña baiona…) : ne pas l'intégrer au montage → Harry l'ajoute dans l'app à la publication

### Halloween Mercure Compans (solo, nov. 2026) — corrections d'Harry (V7 validée le 18/11/2026)
- ✏️ **Vérifier l'orientation de chaque rush** avant de monter : certains sont filmés en paysage ou ont une métadonnée de rotation fausse (image couchée ou écrasée) → les redresser dans le proxy (`transpose`), jamais d'image couchée à l'écran
- ✏️ **Le surnom d'Harry s'adapte au déguisement / thème** : « *Le vampire en carton* » à Halloween (Harry réenregistre la phrase de présentation ; la nouvelle prise est dans le même dossier VO, ex. `Audio 1_1.wav`)
- ✏️ **Présentation d'Harry** : un plan où il **fait une grimace / joue la comédie**, puis un plan où il **mange un truc sympa**
- ✏️ Phrase générale sur le lieu (« ils ont métamorphosé l'hôtel… ») : **ne pas rester sur une seule séquence** → enchaîner vite les plats les plus marquants (ici des plats sanglants), même rythme que le reste
- ✏️ « C'était vraiment excellent » → montrer **Harry qui mime qu'il se régale**, idéalement jusqu'à son oui de la tête
- ✏️ Chaque plat cité doit être **le plat exact** (« 10 sushis » = le sushi, « patates douces » = Harry qui mange la patate douce)
- ✏️ Pour un jugement sur un ensemble (« les desserts étaient visuellement horribles ») → **une vue d'ensemble** (milieu du rush qui balaie le buffet), pas une assiette
- ✏️ (v5) **Jamais d'arrêt sur image** : un plan ne doit jamais dépasser la fin de son rush (build_edl refuse désormais, et la relecture lance `freezedetect`)
- ✏️ (v5) Un nouvel enregistrement de VO peut aussi contenir **plusieurs prises** (« Bref moi c'est… » ratée puis la bonne) → même règle, la dernière complète
- ✏️ (v5) **Écouter le son de chaque rush et en évaluer le potentiel**, même si Harry ne met jamais le son de ses vidéos : un son direct fort (poupée de l'escape game qui s'allume) peut passer sous la VO ou seul ~1 s
- ✏️ (v5) Plans où Harry joue la comédie : **couper avant qu'il sorte de son personnage** (fin de rush = il reprend une tête normale, ça se voit) → décaler l'entrée plus tôt plutôt que d'aller au bout du rush
- ✏️ (v5) Quand la VO parle des plats, **montrer au moins une fois Harry en train d'en manger un**
- ✏️ (v5) **Pas deux fois la même séquence** à quelques secondes d'écart (mains de l'escape game à 0:20 et 0:23) → prendre un autre rush

## Questions ouvertes
- Analyse du compte @guestlunch (bloquée : Instagram refuse l'accès automatisé)

## 13. Annonce « Soirée 10K » (nov. 2026) — choix SPÉCIFIQUES à cette vidéo (pas des règles globales)
- ✅ Vidéo d'annonce : but = que les gens retiennent **date, lieu, prix** et viennent (les vidéos « com » font ~5k vues, ce n'est pas un problème de montage)
- ✅ Pas de voix off séparée : Harry parle face cam (son direct). On garde la dernière prise, on retire les bavardages avec la personne qui filme
- ✅ **Musique épique** cette fois (exception au « pas de musique ») : libre de droits (Mixkit « I Won't Surrender »), forte sur l'intro et le récap, basse sous la parole
- ✏️ (v3) Page Insta @guestlunch recréée avec compteur 0 → 10 000 : **pas au début** → posée sur « pour fêter mes 10 000 abonnés », le compteur touche 10 000 sur le mot. **Pas de rushes/flash de Reels sur cette phrase**
- ✏️ (v3) **Respecter l'ordre de tournage des rushes** (Harry les enregistre dans l'ordre). 2 versions : A ouvre sur « soirée exceptionnelle », B sur « Moi c'est Harry, l'influenceur en carton »
- ✏️ (v3) **Trop de pops** → seulement sur les moments forts (date, tampon 10 €, récap) ; ding sur 10 000, bruit de papier sur le calendrier
- ✏️ (v3) Vérifier **qui est à l'image** sur chaque B-roll (Antho sur « boissons maison » → remplacé par Harry qui boit)
- ✏️ (v3) « Note ça dans ton agenda » → **animation de calendrier** (le 10 entouré au feutre)
- ✏️ (v3) Texte du récap dans les **zones sûres TikTok/Insta** (x 80–900, y 220–1400 sur 1080×1920)
- ✏️ (v7) Surveiller les **éléments parasites** qui entrent dans le cadre (vélo sur « officiellement ») → couvrir/décaler (compteur Insta lancé plus tôt)
- ✏️ (v4) **Jamais de rush qui « attend le signal »** : quand Harry marche vers la caméra, l'image commence quand il marche déjà (pas statique). S'il parle avant, on décale l'image tant qu'il est loin (lèvres illisibles), puis on resynchronise derrière un B-roll
- ✏️ (v4) Le plan où le téléphone se relève sur la place (« lieu exceptionnel ») : **non** → rester sur Harry qui parle
- ✅ (v4) Voix « clarifiée » : « le son est bien »
- ✏️ (v7) **Popups d'info : DA v1 (texte ROUGE slab, gros, penché, effet pop + bruit) mais fond BLANC au lieu du papier** (le papier seulement pour le carton final). Variante papier transparent « pas mal », retour d'Harry à venir. (v6 : le look sobre façon POV et l'entrée en fondu = mal compris, abandonnés)
- ✏️ (v7) **Quand une popup affiche l'info, on RETIRE le sous-titre qui la répète** (Jeudi 10 décembre, L'Annexe Saint-Georges, tapas/boissons, 10 €) — pas l'inverse → ✏️ (v8) **finalement sous-titres remis partout**, sauf « Jeudi 10 décembre » (1re séquence)
- ✏️ (v8) **Look retenu : papier transparent** pour les popups ; **la 1re popup (date) en fond blanc plein**
- ✏️ (v8) **Sous-titres : toujours une majuscule au début de chaque apparition** (règle générale, s'applique aux autres vidéos)
- ✏️ (v8) **Apparition d'un prix : bruit d'argent** (pièces, Mixkit « Clinking coins ») au lieu du pop → ✏️ (v9) trop « cash » : **son « Coin » de jeu vidéo, discret** (Mixkit « Winning a coin, video game » → `public/sfx/coin_2069.mp3`, vol 0,45)
- ✏️ (v10) **SON DE PRIX VALIDÉ ✅ : Pixabay « Cashier "ka-ching" sound effect » (u_byub5wd934, n°129698)** → `public/sfx/kaching.wav` (blanc de 0,19 s retiré pour tomber pile sur l'apparition du prix), vol 0,9. Harry le compare au « Money Chakin » de CapCut. Le « Coin » de jeu vidéo et les pièces réalistes = refusés. **À réutiliser à chaque apparition d'un prix.**
  ⚠️ Sur Pixabay, ne pas déduire le fichier d'un clic « play » dans une liste (mauvaises correspondances) : prendre l'URL de téléchargement de la page du son (`?filename=...-<n°>.mp3`)
- ✏️ (v6) Récap : police des 3 premières lignes « pas jolie » (Arial + Roboto Slab) → Playfair Display (à valider)
- ✏️ (v5) Antho = le gars à la casquette beige de la vidéo Annexe n°2 ; ne pas présenter des gens comme « en couple » sans savoir
- 🟡 (v3) Harry trouve qu'il n'articule pas assez → voix « clarifiée » (EQ de présence, débruitage léger, compression) — avant/après à valider
- ✏️ **Pas de carte Google Maps avec la note pour l'Annexe Saint-Georges** (note pas assez bonne) → simple étiquette du lieu. Décision propre à cette vidéo : la carte Maps reste la règle ailleurs (§6)
- 🟡 Étiquettes papier rouges pour chaque info (date, lieu, tapas, tampon « 10 € », jeu concours) + carton récap plein écran à la fin (à capturer) — « top » (v2) ; ✏️ « Places limitées » sans « sans résa »

## 14. Habillage de vidéos déjà montées par Harry (nov. 2026) — top 3 restos date, repas d'avion Avianca
- ✅ Harry monte lui-même dans Premiere ; Claude ajoute seulement sous-titres + surnom (+ noms des restos) → `src/episodes/soustitres/`
- ✅ Sous-titres masqués sur ses cartons papier plein écran (le carton dit déjà la même chose) — Avianca V2 validée
- ✏️ (Top 3 v3) **DA « hook » d'Harry** (Reel « POV: Top 3 des resto si tu viens d'arriver à Toulouse », 222 K vues) : texte **noir gras sur boîtes blanches arrondies**, une boîte par ligne qui épouse la ligne, centré en haut, **sans animation d'apparition** (présent dès la 1re image, v4), disparition en fondu OK. Utilisée pour le **hook** (« POV: Top 3 des resto / pour les dates ») ET les **noms des restos** à la place des cartes Google Maps
- ✏️ (Top 3 v5-v6) **Noms des restos = DA du Reel « Matsuya » d'Harry** (pas les boîtes blanches, réservées au hook) : gros texte **blanc gras à contour noir** + ombre, sans fond, en haut (~13 %) ; dessous **2 GROS emojis** (le plat + le drapeau, aussi gros que le texte, police Noto Color Emoji pour que les drapeaux s'affichent)
- ✏️ (Top 3 v6) **Même taille de police pour tous les noms de restos** ; nom trop long → **2 lignes** (ex. « Frankie / La Nuit ») plutôt que de réduire. Toujours rester dans la **zone sûre** : ≥ 90 px de marge à gauche/droite (1080p), rien sous les boutons TikTok/Insta (droite, bas d'écran)
- ❌ (Top 3 v7-v8, 26/11/2026) Captures Google Maps testées (sous le titre, puis à la place du titre) → **Harry garde la V6** : titre Matsuya + 2 emojis, sans capture Maps. Le code sait encore afficher une capture (5e élément de `restos` dans build_subs.py) si on veut la réessayer
- ✏️ (Top 3 v6) **Pas de son** sur l'apparition des noms de restos (le pop = non)
- ✏️ (Top 3 v6) **Chaque nom de resto a une entrée/sortie différente**, comme les surnoms (vient d'en bas → part en haut, zoom → rétrécit, balayage → descend…)
- ✏️ (Top 3 v6) **Le surnom d'Harry s'affiche dès « Sinon moi c'est Harry »** (dès le début de la phrase de présentation, pas sur le mot « Harry »)

## 15. Format « Guest Interview » — logo animé (nov. 2026)
- ✅ Logo = salière Guest Lunch (`grain_de_sel_noir.svg`, calques saliere/corps/bouchon/trous + grain-1..7), trait **#1F2A44** (le SVG source est en noir #000000 → à corriger)
- ✅ Animation : salière droite → bascule à -128° avec léger dépassement → secousse → grains 1 à 7 qui tombent (gravité) → finit exactement sur le logo, puis fixe. Pas de boucle
- ✅ (v2) **Rythme « douce »** retenu (~1,65 s), la variante punchy (~1,1 s) est écartée
- ✏️ (v2) **Pas de pastille blanche : fond 100 % transparent**. Lisibilité sur fond sombre assurée par un **fin halo clair** autour du trait (✅ validé par Harry)
- ✏️ (v2) **Taille ×1,5** : dessin du logo ≈ 225 px de haut (1080×1920), en haut à droite, marge droite 90 px, haut 280 px (sous l'interface Insta/TikTok)
- 🟡 Version mini (0,5 s : secousse + 1 grain) à chaque question ; version titre « Guest Interview » (grand logo + texte TikTok Sans 800) en début de vidéo
- ✏️ (v3, 26/11, bible Guest Interview) **Logo NOIR** (#141414, plus bleu marine) **sur pastille ronde crème** (#F2E8D5) en haut à droite (la v2 sans pastille reste dispo). Pastille 250 px, marge droite 50, haut 190
- ✅ (v3, confirmé 26/11) Logo noir sur pastille crème. ✏️ **Pas de logo en permanence en haut à droite** (« je ne le veux pas tout le temps ») : seulement sur le carton titre et l'écran de fin
- 🟡 (v3) Version **« la salière se redresse »** pour la fin = l'ouverture à l'envers (grains qui remontent, contre-secousse, se remet droite avec un petit rebond, ~1,9 s) : `etatRedresse`, compositions `Logo-noir`, `Logo-noir-mini`, `Logo-noir-redresse`, `Logo-noir-demo`
- Code : `src/logo/GuestLogo.tsx` ; exports transparents dans `out/logo/` (ProRes 4444 `.mov` pour Premiere, WebM VP9 alpha), `Logo-fixe.png` pour le reste de la vidéo

## 16. Format « Guest Interview » — pilote Pizzeria d'Alexis (26/11/2026)
> Format à part : **ne change rien aux règles des formats habituels**. Source de vérité = la bible (doc « Guest Interview : la bible du format »).
- ~~🟡 DA brasserie : crème #F2E8D5~~ (remplacée en V5 par bordeaux/rose, voir plus bas), noir #141414, accent rouge tomate #D9452B (bordeaux #7B1E2B en plan B) ; Cormorant Garamond italique (titres), Montserrat ExtraBold (questions, sous-titres), Courier Prime (ticket de l'addition)
- 🟡 Questions = **bons de commande** crème (« BON N° 01 / QUESTION 1 ») qui arrivent au centre avec un « ding », puis filent sur un rail à tickets en haut à gauche ; restent pendant toute la réponse
- 🟡 Questions : **la vraie voix de Harry** quand elle s'entend sur le rush (ici oui, +3 dB) ; texte du ticket raccourci par rapport à la question dite (à valider)
- ✏️ (V2) Sous-titres : blanc contour noir, ~62 % de la hauteur. **Pas de karaoké** (surligner chaque mot dit = refusé) : comme d'habitude, **un seul mot surligné, le plus important** (pavé crème, texte noir), et pas dans chaque sous-titre. Pas de sous-titres sur les questions (le ticket suffit)
- ✏️ (V2) **Ticket « L'addition » retiré** (« l'idée est bonne mais j'aime pas »), avec sa couleur et sa mention de note. Fin = grande salière qui se redresse + Harry : « Quelle question tu veux que je pose au prochain restaurant ? » (remplace le teaser « le mois prochain… »)
- ✅ Hook retenu pour le pilote : **« Le meilleur passage »** (« Alexis, c'est mon prénom… pizzeria d'Alexis ! »)
- ✅ « chercher loin » confirmé à l'oreille par Harry
- 🟡 Texte des tickets raccourci par rapport à la question dite : pas de remarque de Harry (gardé)
- ✅ Musique : **« You Got Jazz »** (Diego Nava, Mixkit) retenue, calée pour que **l'accord final tombe sur l'écran de fin** ; franche à l'ouverture, discrète sous les réponses, quasi coupée au moment sincère (« on met notre cœur »)
- 🟡 Voix off provisoire = synthèse Windows (« Paul »), à remplacer par Harry
- ✏️ (V3, 27/11) Ne pas répéter le hook dans le corps : la question/réponse du hook (« d'où vient le nom ») est retirée du corps
- ✏️ (V3) Retirer les répliques inutiles (« Allez, viens ») et le grain de sel « Joyeux anniversaire en retard »
- ✏️ (V3) Phrase-concept : **« Une fois par mois, j'interroge un resto »**
- ✏️ (V3) **Présentation de Harry** après le titre : « Sinon, moi c'est Harry, l'influenceur en carton, et j'interview les restaurants pour connaître leur histoire » sur des plans de lui en train de manger (montrer Harry ou ses amis qui mangent = autorisé dans ce format)
- ✏️ (V3) Montrer le plat nommé (la Stella = pizza en étoile) ; pas de trait/annotation dessinée (« fait maison » retiré)
- ✅ (V3) Un ami peut faire un « big up » au patron en fin d'épisode (Gouz : « gros big up à Alexis le patron »)
- 🟡 (V3) Mot surligné : 2 versions à comparer — pavé crème + texte blanc contour noir / jaune Guest Lunch #F0FF00
- ✏️ (V4, 27/11) Laisser la VO finir avant de changer de plan (carton titre allongé) ; couper les blancs de fin de phrase dans l'interview
- ✏️ (V5, 01/12) **Nouvelle DA : fini le crème.** Fonds (cartons titre/fin, tickets, pavés) **bordeaux #5E1A24** ; **rose poudré #E8CFC8** pour la salière et une partie du texte (le reste en blanc)
- ✏️ (V5) Logo-texte « GUEST INTERVIEW » dans le style du logo Guest Lunch : « GUEST » lettres dessinées en arc (Londrina Solid), « INTERVIEW » capitales hautes et étroites (Six Caps) — approximations Google Fonts, à confirmer
- ✏️ (V5) Phrase-concept en **DM Serif Display italique**
- ✅ (V6, 01/12) Mot surligné : **le jaune Guest Lunch #F0FF00** (version pavé blanc abandonnée)
- ✏️ (V6) « GUEST » comme sur le **tee-shirt Guest Lunch** : lettres hautes et serrées, arc doux, T penché à droite (pas un arc marqué)
- ✏️ (V6) Lisibilité : le contraste rose/bordeaux est bon (8,6:1), le problème venait des **traits trop fins** → « INTERVIEW » en League Gothic (au lieu de Six Caps), salière plus épaisse, rose éclairci #F3E0DA, tickets avec liseré rose + ombre plus marquée
- ✅ (V6, 18/12) Carton titre et écran de fin **inversés** : bordeaux #5E1A24 sur blanc rosé #F7EFEC (tickets restent bordeaux)

## 17. Série « Meilleur stand du marché de Noël » (format Kebab, déc. 2026) — retours V1 épisode 1 (Trempé)
- ✏️ (V1, 03/12) **Hook = 100 % bouffe** : pas de plan d'ambiance du marché (enseigne, foule) dans le hook. Les plats déjà testés, au moment le plus gourmand (langue tirée, fromage qui dégouline, pain dans la soupe). Les belles images du marché vont plus loin dans la vidéo.
- ✏️ (V1→V2) **Carton titre de la série** : en haut **« Meilleur stand 🎄 / du marché de Noël »** (le sapin à côté de « Meilleur stand »), puis le sticker du plat, et **SOUS le sticker : le nom du stand** (script rouge) **puis « Épisode N » (rouge aussi)** (V3). Le nom du stand doit toujours être écrit.
- ✏️ (V2) Hook de la série : le hot dog (langue tirée) en 1er plan ; prendre les plans « fromage qui dégouline » au moment où ça coule le plus.
- ✏️ (V2) Aucune image parasite entre un carton et le plan suivant : vérifier image par image l'entrée ET la sortie des cartons.
- ✏️ (V1) **Ka-ching** : un seul par vidéo, sur le 1er prix, **volume baissé** (0,45 au lieu de 0,9). Pas de ka-ching sur chaque prix quand ils s'enchaînent. *(nuance §13 : là c'était 1 prix isolé)*
- ✏️ (V1) **Carton résultat** : pas de cloche sur « premier du classement » (garder papier + ding).
- ✏️ (V1) Un plan prix (panneau) ne doit pas traîner : sur une phrase d'avis (« malgré le prix… »), montrer des plans où on mange / les soupes, pas le panneau.
- ✏️ (V1) Réactions face cam : prendre le moment de la réaction (« Ahhh » de plaisir), pas le début du rush.
- ✏️ (ép. 2, V1→V2, 04/12) **Hook d'un épisode** : 1er plan = un bel plan d'ambiance (le grand sapin 203353) demandé par Harry, puis la bouffe ; **on peut réutiliser les plus belles images du hook de l'épisode précédent** (soupe, galette) dans le hook de la série.
- ✏️ (ép. 2) **Plan = l'action en entier** : un hochement de tête, un geste de la main « c'est bon », un pouce sucé doivent être vus **jusqu'au bout** → ne pas couper la réaction, allonger le plan, quitte à démarrer plus tard dans le rush. Pas de plan où la main bouge sans raison (le retirer et allonger les autres).
- ✏️ (ép. 2) Sur la phrase qui parle d'un plat (« la sauce… »), montrer la preuve à l'image (sauce autour de la bouche), et sur la présentation d'un plat : Harry qui le présente (langue sortie).
- ✏️ (ép. 2) **Sticker** : détourage propre, aucun bout de barquette/carton ; partir de l'image où le plat est le plus complet (Harry choisit l'image si besoin). Vérifier les **rushes filmés à l'envers** (les retourner).
- ✏️ (ép. 2 V3, 04/12) **POV de la série** : « POV: Meilleur stand / du marché de Noël 🎄 » en haut pendant tout le hook, **DA hook d'Harry** (texte noir gras, boîtes blanches arrondies, présent dès la 1re image, sortie en fondu — §14). À mettre dans chaque épisode de la série.
- ✏️ (ép. 2 V3, rappel §14) **Surnom dès le début de « Moi c'est Harry »**, pas sur le mot « influenceur » (oubli en V2).
- ✏️ (ép. 2) « Présentation » (« Moi c'est Harry ») : ne pas laisser le plan face cam trop long ; Harry qui montre le plat, puis la fin du plan face cam sous le surnom.
- ✏️ (ép. 3 V1→V3, 12/12) **La vidéo se termine avec la voix off, coupée AVANT la fin du dernier mot** (« moiii » : on retire ~4 images de la fin du son, mesurée à l'énergie) : rien après, pas de carton résultat qui traîne → classement qui apparaît plus tôt (≈ 0,5 s après la note).
- ✏️ (ép. 3 V1→V3) Sur « à partir de X € », le **prix doit être lisible à l'image** : garder le rush du panneau qui correspond (pas un autre panneau qui « ne veut rien dire ») et **décaler le point d'entrée** de quelques images pour que le prix soit à l'écran pendant le sous-titre.
- ✏️ (ép. 3 V2) Rappel §12 oublié en V1 : **« toulousaign »** toujours (relire les orthographes voulues de la DA avant d'écrire les sous-titres).
- ✏️ (ép. 3 V1) Flash après le carton titre : le plan placé SOUS le carton doit être celui qui continue après (sinon 0,1 s d'un autre plan = « ça flip »).

## 18. Test solo resto « Pitaya » (topokkis, déc. 2026)
- ✏️ (V1→V2, 06/12) Ne pas finir sur un plan « les 2 plats tenus face cam » : la fin peut rester sur le dernier sujet (gorgée de goyave → rire sur « À bientôt »).
- ✏️ (V2→V3, 08/12, demande transmise par Harry) **Ordre d'un test de resto partenaire : les plats mis en avant D'ABORD** (accroche → anecdote/invitation → plats), les à-côtés (ailes, boisson) après, présentés comme « en dessert ». Pas de séquence sur l’entrée (soupe/bouillon) quand elle n’est pas demandée : **aucun plan où on voit la soupe** dans le hook.
- ✏️ (V3) Dans le hook, sur « 2 nouveaux plats », un plan où l'on ne voit **que les 2 plats** (rien d'autre sur la table).
- ✏️ (V3) **Pas de carton titre sur fond papier froissé** dans cette vidéo (retiré à la demande d'Harry). *(À confirmer pour les prochains tests solo : à garder ou non ?)*
- ✏️ (V3) Quand on réagence : plans d'une phrase de VO inchangée = **gardés tels quels**, on ne remonte que là où la VO change.
- ✏️ (V3→V4, 09/12) **Pas de plan où Harry parle face cam sans raison sous une VO** (« on me voit parler ») : sur une phrase sur un plat, montrer l’action (bouchée, aile sucée, os ressorti propre).

## 19. Recap « Soirée 10K » (déc. 2026) — 1er recap d'événement, sans voix off, musique forte
- ✅ (11/12) Accroche texte : **« Soirée d'un influenceur toulousain »**. Chiffre de participants : **60 personnes**.
- ✅ **Ne nommer personne** à l'écran (ni invités, ni gagnants). Pas de « gagnant principal ».
- ✏️ **Pas de format suspense « qui va gagner ? »** : « tout le monde s'en fout de qui va gagner ». Le tirage = de l'énergie (cris, rires, câlin), pas un enjeu.
- ✅ Les invités ne savent pas qui gagne, mais **les réactions** comptent : rire de la gagnante (PXL_…213220551), câlin (PXL_…212235844), foule (PXL_…213313755).
- ✅ La pancarte bois « 10000 » est un **trophée** offert à Harry ; le gâteau « 10K » aussi est un cadeau reçu.
- ✏️ Imprimante photobooth : utiliser **le tout début de la sortie, quand seul « Guest night 10K » est visible** (avant les têtes).
- ✅ Plan 20261210_211612 (selfie allongés) : **démarrer au milieu du mouvement, couper avant le gros mouvement suivant** (≈ 0,25 → 3,5 s).
- ✅ Format « notes de la soirée » (ouverture « 666 », lu « six six six ») = **pour une prochaine vidéo**, pas pour ce recap.
- ✅ Les 2 vidéos Pixel à l'envers sont utilisables, retournées.
- ✏️ (11/12, 2e retour) **Musiques refusées** : « Tu danses pas tu bois pas » (La Traine, Meryl, Wiils) et « Flower In A Hurricane » (Justice…).
- ✅ **Idée d'Harry pour une 2e version : hook en mots-chocs calés sur la musique** (« Repas à 10 € + 10 cadeaux à gagner + 60 participants + photobooth + DJ »), puis récap de la soirée.
- ✏️ L'effet **« pellicule photobooth »** (arrêt sur image → photo à cadre blanc) va **dans le corps** de la vidéo, **pas dans le hook**.
- ✅ Format **« heure par heure »** (horloge tirée de l'heure des fichiers, backstage → fête) = **pour une future vidéo**.
- ✏️ (11/12, retours V1) **Titres : plus de zoom / dézoom à l'apparition** (« c'est lourd »). Varier : certains **sans animation** (la ligne apparaît d'un coup sur le temps), d'autres avec une animation douce (montée derrière un cache, glissé, lettres qui se resserrent, flou → net).
- ✅ **L'effet photo (arrêt sur image → photo cadre blanc « Guest night 10K ») : « génial »**. À réutiliser.
- ✅ **Finir sur Harry avec le trophée 10K** (PXL_…211503663, fin du rush, face caméra).
- ✅ **Les flashs/animations entre les rushes de la rafale : « top »**.
- ✏️ **Pas d'horaires à l'écran** (18h25, 20h14, 00h13…). **Pas de salle vide** au début ni à la fin (l'avant/après vide → plein est abandonné).
- ✏️ Cadeaux : préférer le rush des **sacs sous le grand sapin illuminé** (20261210_183005) au petit sapin intérieur (184216).
- ✏️ Textes : **un par un, pas d'accumulation** (sauf le hook mots-chocs de la vidéo 2, qui est son idée).
- ✏️ Vidéo 2 : **pas de bruits d'apparition** des textes (pop, caisse enregistreuse) = hors sujet.
- ✏️ (12/12) **Pas de bruitages** (déclencheur photo, whoosh) : « j’aime pas la plupart » → tous retirés. Garder seulement musique + son direct très bas.
- ✏️ Vidéo 3 POV : **rejetée** (« j'aime pas du tout ») → remplacée par la DA du template CapCut **« Event highlight »** : intro 3 bandes horizontales + titre jaune gras / signature manuscrite, transitions lumière orange (pellicule brûlée), zoom flou, carte 3D, plans plus longs, image chaude.
- ✅ Musiques à tester : **Come On Eileen** (Dexys Midnight Runners) et **Love Is All** (Roger Glover, Butterfly Ball — à confirmer que c'est bien celle-là).
- ✏️ (12/12, retours V2) **On garde 2 vidéos, toutes les deux postées → elles doivent être différentes** : vidéo 1 « rafale » (précise) et vidéo « Event highlight » (belles animations). La vidéo « mots-chocs » est abandonnée (son hook du mec qui encaisse : « nul »).
- ✏️ **Cadence Guest Lunch classique** : les plans étaient trop longs. Viser ~1 s/plan dans le corps, rien de plus de 2 temps sauf la fin.
- ✏️ Titre « Soirée d'un influenceur toulousain » : **une animation, mais le titre apparaît d'un coup en entier** (pas ligne par ligne).
- ✅ Infos à afficher **une par une, chacune sur son plan** (jamais empilées sur la même image) : 60 personnes · 2 DJ · 1 photobooth · + de 10 cadeaux à gagner · « Des rires et des rencontres » · fin « À quand la prochaine ? ».
- ✅ Montrer la **bande photobooth qui sort de l'imprimante** (20261210_203424) — bien en fin de hook ; et la **carte bordeaux « Repas offert »** (backstage 20261210_175059, à la sortie de la plastifieuse).
- ✏️ Plan de la serveuse qui sert (195655) : très court. Remise de lot de loin (PXL_…355859) : « aucun intérêt ».
- ✏️ (12/12, V3) **Invitation « Repas offert » : utiliser le selfie d'Harry avec la carte (backstage 20261210_175305, ~1,4–3 s)**, pas la plastifieuse (175059 : « nul »). Plan PXL_…617928 (invitée qui rit) : « nul ».
- ✅ **Fou rire d'Harry en coupant le gâteau (20261210_221604 ~8,4 s) : « top »** → dans la vidéo 1.
- ✏️ Hook : écrire **« toulousaign »** (orthographe voulue par Harry).
- ✅ Vidéo 1 (rafale, Come On Eileen) **validée le 12/12**. ✏️ Love Is All refusée pour la vidéo 2 : « trop orientée amour, gnangnan » → même style (pop-rock 70s festive) mais sans paroles d’amour.
- ✅ Vidéo 2 (Event highlight + mur de photos) **validée le 12/12 sur Mr. Blue Sky** (ELO). Dancing in the Moonlight non retenue.

## 20. Soirée 10K « rien ne s'est passé comme prévu » (VO, 15/12/2026)
- ✏️ Pas de noir et blanc sur les plans d'Harry ni du DJ (V1 → retiré). L'arrêt sur image N&B du hook reste.
- ✏️ Cartes profil Insta (partenaires cités ensemble) : plus petites, empilées pour qu'on voie les 2 en même temps.
- ✏️ La vidéo s'arrête quand la VO s'arrête (pas de queue musicale sur le dernier plan).
- ✅ Plan « Harry bosse sur l'ordi » (sweat Jordan, B173759) : top, à réutiliser pour « peu dormi » / préparation.
- ✅ Sons du hook (V3 validée 15/12) : 2 bruitages type CapCut isolés du TikTok de réf. (KEONII) avec Demucs → `public/sfx/hook_son1.wav` (impact sourd, image 0) + `hook_son2.wav` (gros son, sur la chute « et rien ne s'est passé comme prévu » + arrêt sur image). Méthode réutilisable : capturer l'audio de la vidéo de réf., `demucs --two-stems=vocals`, corréler les `no_vocals` de 2 vidéos du même créateur.
- ✅ V3 validée 15/12/2026 (68 s, 1,31 s/plan, musique Mixkit « Feeling Happy » baissée sous la voix).

## 21. Stories (remerciements partenaires, cadeaux, gagnants — soirée 10K, 17/12/2026)
- ✅ DA validée : carton papier blanc, « MERCI » en slab rouge, nom en noir (TikTok Sans), sticker jaune pour les promos.
- ✏️ Une story = **1 seul plan**, pas de montage compliqué (« c'est des stories »). Prendre le rush **en entier** quand il est court. Arrêt sur image : accepté sur le photobooth, refusé sur les cadeaux (« c'est nul ») → l'éviter par défaut.
- ✏️ **Pas de @ écrit** (non cliquable) : écrire le nom en clair, Harry pose le sticker Mention dans Insta.
- ✏️ Pas de capture de profil Insta, pas d'animation d'apparition des textes : affichés, c'est tout.
- ✏️ Photos de gagnants : nettes, au bon moment (vrai câlin), cadeau visible ; jamais d'identification des gagnants.
- ✅ Vidéo gagnants = enchaînement des remises de cadeaux, finir sur Harry qui montre l'invitation plastifiée Guest Lunch (son du rush coupé, remplacé par une cloche).
- ✅ Toutes les stories validées et sur OneDrive (`Reels guestlunch\Stories 10K\`) le 17/12/2026.

## 22. Review face cam « Maison Pillon » (flan, 19/12/2026) — 1er montage d'une review face caméra
- ✅ (19/12, demande d'Harry) **Format review face cam = exception au « très très peu de zoom » (§4)** : Harry demande des animations de cadrage (zoom, dézoom, progressif ou non), comme sur YouTube.
- 🟡 Pratique retenue (recherche web 19/12 : « zoom jump cuts », punch-ins, B-roll recadré ; et la limite connue : zoomer en permanence fatigue) :
  - un seul rush en son direct, **tous les blancs et hésitations coupés** (jump cuts) ;
  - **à chaque coupe, le cadrage change** (large 1,0 / moyen 1,28 / serré 1,6, visage ramené à 36 % de la hauteur, au-dessus des sous-titres) ;
  - **push lent** sur certaines phrases, **zoom sec** (4 images) sur les mots forts (« super bon », « 4,20 € », « très copieux ») ;
  - **gros plans du flan recadrés dans la 4K** en B-roll (dessus caramélisé, crème, pâte), sans perte de netteté ;
  - accroche : la question de la fin (« Meilleur flan de Toulouse ? ») sur un gros plan du flan + texte POV en boîtes blanches (§14).
- 🟡 La source 4K (2160×3840) sert directement d'image (`171912_4k.mp4`) pour zoomer jusqu'à ×2 sans perte.

## 22. Adresses pépites 10K (VO + réponses d'abonnés, 19/12/2026)
- ✏️ Début de vidéo : pas de « euh » d'attaque ; blancs entre phrases VO resserrés de 1-2 images (« le début est lent »).
- ✏️ Un plan B-roll ne reste pas > ~1,5 s sous la VO (« trop lent, tu t'endors ») : couper sur les mots.
- ✏️ Réponses à une question : étiquette « bon de commande » avec la question, comme Guest Interview (+ ding).
- ✏️ Faire entendre Harry poser la question (son direct) avant les réponses, quand la VO l'annonce (« pour demander… »).
- ✏️ « Travailler sans relâche » = plan de Harry derrière son ordinateur (backstage 20261209_173759).
- ✏️ Pas de plan de guacamole / sauce en gros plan peu appétissant.
- ✏️ (V1→V2, 19/12) **Durée : plutôt ~1 min 30 que 1 min** pour ce format review.
- ✏️ (V2) **Ne JAMAIS couper un mot** : découpe au mot (du début du 1er mot à la fin d'énergie du dernier), et **vérification obligatoire** : retranscrire le son monté et le comparer aux sous-titres avant d'envoyer (V1 : « fondant », « caramélisé » sous-titrés mais coupés). Attention aux **reprises dans une phrase** (« c'est presque un… c'est presque un fondant ») : garder la prise complète.
- ✏️ (V2) Retirer tout « euh » / bout de mot en tout début de vidéo.
- ✏️ (V2) **Hook : peu d'animation** (« trop d'animation, on n'arrive pas à suivre ») → plans fixes, coupes franches.
- ✏️ (V2) **Les actions doivent se voir** : la cuillère qui entre dans la bouche, l'action de sentir avant « odeur très vanillée » ; sur une phrase sensorielle, **pas d'animation**, juste l'action.
- ✏️ (V2) **Varier les transitions**, pas que des zooms secs : zoom **progressif** avant ET arrière sur une phrase, whip pan flouté (+ whoosh) entre parties, flash sur le verdict, secousse sur une réaction forte.
- ✏️ (V2) **Plus de bruitages** (pas seulement le ka-ching) : whoosh/sweep sur les transitions, pop sur les textes, clavier sur le texte machine à écrire, ding/étincelle sur « super bon », impact sourd sur le hook et le verdict, boing/trombone sur les vannes. Sources : Mixkit (`public/sfx/mixkit/`).
- ✏️ (V2) **Animations de texte bienvenues « parfois »** : chapitres (crème / dessus / pâte / verdict) avec une animation différente chacun (machine à écrire, pop, glissé flouté, tampon), quelques sous-titres forts en apparition « pop ».
- ✅ (V2) Garder « Putain » tel quel (sous-titre compris). Pas de surnom « influenceur en carton » quand Harry ne se présente pas. Prix 4,20 € confirmé. « fondant » : c'est bien le mot dit.
- ✏️ Étiquette question : affichée **tant qu'ils répondent** (reste sur le rail jusqu'à la fin de la réponse), **couleurs inversées** (fond crème, texte bordeaux), sur **chaque** question.

## 23. Carrousels Instagram — récap 2026 (29/12/2026)
- Format : 1080×1350 (4:5), texte à ≥ 90 px des bords (l'aperçu 3:4 de la grille du profil coupe ~34 px de chaque côté).
- ✏️ (V1→V2) **La photo occupe toute l'image** : pas de carte rétrécie, pas de fond flou, pas de noir inutilisé. Texte en bas, sur un léger dégradé sombre.
- ✏️ (V1→V2) **Sujet centré** : zoomer un peu puis décaler pour le remettre au milieu.
- ✅ Style de texte (référence @jolidjotv) : gros mois en dégradé d'une couleur tirée de la photo, titres blancs condensés (Anton), mot-clé dans la couleur du mois, note manuscrite (Caveat Brush).
- ✏️ Choix de photos : vues globales de table, plats découverts et centrés.

## 24. Reel « Mes résolutions 2026 » (29/12/2026)
- ✏️ **RÈGLE GLOBALE : Harry est seul derrière Guest Lunch → textes à la 1re personne du singulier** (« Mes résolutions », « je », accords au singulier). Jamais « nos / notre / nous » pour parler du compte. « On » reste possible seulement quand il parle vraiment de lui avec ses potes.
- ✏️ **Texte sur images qui défilent vite : mettre un fond derrière** (étiquette sombre), le simple contour ne suffit pas.
- ✏️ **Pas de défilé d'extraits en ouverture dans ce Reel** (retiré à la demande d'Harry) : il commence directement sur la main qui écrit, avec « Mes résolutions 2026 » dans le même style film que les autres titres (Playfair blanc, fond sombre translucide, fondu doux, pas de jaune), puis la 1re résolution sur la même prise.
- ✏️ **Fin = photo de la bande en costume** : photo entière, pleine largeur, sur la même image floutée (demandé par Harry pour cette photo horizontale), zoom très lent, texte sous la photo.
- Deux styles de texte, un par monde : **résolutions = Playfair « film »** ; **réalité = TikTok Sans sur étiquette sombre**.
- ✏️ Résolution / réalité, version finale des retours (V4) : **pas de son des vidéos** (« c'est nul ») ; Strauss sur la main qui écrit, **musique détendue sur les extraits**, fondu enchaîné court entre les deux, les deux à niveau égal. ✅ Musique détendue : Mixkit 808 (jazz doux).
- ✏️ **La musique doit s'entendre dès la 1re image** : entrer directement sur une note forte, pas sur une intro grave ou lente (inaudible au téléphone).
- ✏️ **Pas de surnom « Le Gothique » dans ce Reel, et jamais d'arrêt sur image** (refusés par Harry).
- ✏️ Fin en deux temps : « On garde les mêmes » sur la main (Playfair), puis « Et on recommence » sur la photo.
- ✅ Ambiance bougie + Strauss (*Ainsi parlait Zarathoustra*), mains non recadrées. Titres des résolutions en Playfair Display. V6 validée le 29/12/2026.
- ✏️ (V7 validée, 31/12) Ordre : Mieux m'habiller, **Faire un régime** (hot-dog la langue dehors), Cuisiner maison, Mâcher, **Arrêter les glaces**, Soulever de la fonte, Petite portion, Moins critique, **Voir la vie en rose (avant-dernière)**, Rencontrer du monde. Le titre doit nommer ce qu'on voit (« les glaces » plutôt que « le sucre »).

## 0. Règle de travail absolue
- ✅ **Ne jamais dépasser la consommation max** (Harry ne veut surtout pas payer de surplus). Près de la limite : s'arrêter, livrer ce qui est prêt et le dire.

- ✏️ (Adresses 10K V4) Pas de blanc/silence total avant la chute : la musique se coupe mais la réponse enchaîne directement. Étiquette question aussi sur la dernière réponse.
- ✏️ (V2→V3, 19/12) **Durée cible review : 1 min 29** (V2 à 1 min 42 jugée trop longue).
- ✏️ (V3) **Priorité aux cuts de la voix plutôt qu'aux animations** : « globalement mal coupé, beaucoup de silence ; je préfère moins d'animation et de meilleurs cuts ». Couper les « euh », les mots de remplissage (« écoutez », « enfin », bout de « Toulousain ») et démarrer directement sur la phrase utile (« On va tester ça », « Donc… »).
- ✏️ (V3) Accroche : démarrer directement sur la phrase forte (« On dit que c'est le meilleur… »), sans « euh » ; laisser respirer la chute (« c'est rose » +2 images).
- ✏️ (V3) **Pas d'image incohérente avec la parole** (emballage pendant « vu le prix ») ; pas de bout de plan d'1-2 images après un insert (cuillère dans le flan) ; deux animations trop rapprochées = à retirer.
- ✏️ (V3) Montrer le produit assez longtemps : « il ressemble à ça / il est très joli » → rester zoomé sur le flan.
- ✏️ (V3) **Nom de l'enseigne : affichage soigné** (carte crème, lettres espacées, filets) et ne pas faire entendre le nom deux fois.
- ✏️ (V3) Couper les phrases inutiles (« Ok on va le goûter, c'est parti ») ; pas de bruitage sur le verdict.
- ✅ (V3) Carte d'enseigne « MAISON / PILLON / Toulouse » (crème, lettres espacées, filets dorés) : **design validé** ; ✏️ la placer **au centre de l'écran**, pas sur la tête.
- ✏️ (V3→V4) Chapitre affiché **au moment où Harry en parle** (« par la crème »), pas avant.
- ✏️ (V4) Éviter les enchaînements rapides (coupes + secousse + whip + carton + insert en 2 s) : un seul effet à la fois. Bruitage « whoosh cinéma » (whoosh_cine) pas aimé.
- ✏️ (V4→V5, 24/12) **Jamais d'insert d'Harry en train de parler sur une autre phrase** (on lit « onctueux » sur ses lèvres pendant « Capitole ») : un insert = plan sans parole (produit, mains) ou le vrai plan synchro.
- ✏️ (V5) Pas de pause dans une phrase d'accroche (« le meilleur … de la ville rose ») ; pas de mot avalé en fin (« à ça ») ni de bout de mot en début (« -couter ») ; un mot entendu mais qu'on ne voit pas dire (« je crois », bouche fermée) = à couper.
- ✅ (V5) **Zoom sur le « hmmm »** de dégustation (« très… hmmm… vanillée ») : idée d'Harry.
- 🟡 (V5) Essai d'une **musique douce de fond** (idée d'Harry) : « You Got Jazz » (Mixkit), très basse sous la voix, un peu plus présente pendant les actions. À valider.
- ✅ (V6, 24/12) Musique de fond pour la review : **Mixkit n°808 (jazz doux, « Smooth Like Jazz » probable)**, très basse sous la voix. « You Got Jazz » refusée ici. ✏️ Ne jamais retirer une phrase-clé (« de chez Maison Pillon ») pour régler un doublon : chercher d'où vient le doublon.

## Top 10 des restos 2026 (sans VO)
- ✏️ (V2, 29/12/2026) **Les textes ne bougent JAMAIS d'un plan à l'autre** (« c'est destiné à être lu par des gens ») : numéro + nom du resto **centrés en haut**, commentaire **centré en bas**. Si un visage gêne, on change ou recadre le plan, pas le texte.
- ✏️ (V2) Pas de version sans musique (« c'est nul ») ; vouloir ~33 s du morceau d'origine plutôt qu'une boucle de 10 s.
- ✏️ (V3) Choix des plans d'un best-of : **reprendre d'abord les plans du hook de la vidéo d'origine** (déjà validés), dont ceux où Harry mange ou réagit. ✏️ (V4) Garder **les séquences du hook dans leur ordre, sans en sauter** ni ajouter un plan pris plus loin dans la vidéo.
- ✏️ (V3) Titre écrit lettre par lettre : **bruit de machine à écrire**, pas de son montant.
- ✏️ (V6) **Même rythme pour chaque resto : 3 extraits**, mêmes durées (1,2 / 0,9 / 0,9 s) ; seul le n°1 dure un peu plus longtemps (4,1 s).
