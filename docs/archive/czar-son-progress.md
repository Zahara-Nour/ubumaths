# Chantier `czar-son` — ambiance sonore et effets de la Bataille contre le Czar

## Reprendre ici

- **État** : chantier **clos**. PR #4290 (sons validés par David le 2026-12-19, bouclier
  remplacé par « shield guard »). Journal archivé ; le durable est dans
  `docs/systeme/bataille-czar.md` § Ambiance sonore et effets.
- **En attente de David** : `pnpm deploy:prod`, à sa demande, pour que les classes l'entendent.
- **Pièges** : la fin au sablier vide arrive par `refresh()`, pas toujours par l'annonce
  `finished` ; un fichier son remplacé change `SOUND_DURATIONS` de `e2e/verifs/czar.spec.ts`
  (durées choisies distinctes d'au moins 0,08 s) ; lancer ce spec avec son chemin
  (`pnpm exec playwright test -c playwright.verifs.config.ts e2e/verifs/czar.spec.ts --project=ordi-chrome`),
  `pnpm test:verifs czar` lance toute la suite.
- **Worktree** : `../ubumaths-wt-czar-son`, branche `feat/czar-son`.

## Phase 0 (validée par David le 2026-12-19)

Demande : « comme pour le grand prix, je voudrais ajouter des effets sonores à la bataille contre
le czar, ou autres effets ». Modèle : chantier `grand-prix-son`
([journal](grand-prix-son-progress.md)).

Comme au Grand Prix : son au **tableau projeté seulement** (appareils des élèves muets), onglet
caché = silence, « Abandonner » = silence, vrais enregistrements **CC0**, aucune voix
intelligible.

| Moment                                 | Son                                                                              |
| -------------------------------------- | -------------------------------------------------------------------------------- |
| Un bouclier arrive (attente)           | « tchink » métallique, au plus un toutes les 0,4 s                               |
| Compte à rebours 3, 2, 1               | 3 coups de tambour                                                               |
| « En garde ! »                         | cor de guerre                                                                    |
| Pendant la bataille                    | fond : vent de neige + tambours lents en boucle                                  |
| Coup juste « −1 »                      | coup sourd sur une armure, au plus un toutes les 0,3 s                           |
| Coup « étoile »                        | tintement plus clair                                                             |
| Passage sous 25 % (furieux)            | tonnerre + grognement du Czar (une fois) ; fond plus fort, tambours plus rapides |
| « Dernière poignée » de PV             | roulement de tambour (une fois)                                                  |
| 15 dernières secondes du sablier       | tic-tac discret                                                                  |
| Victoire                               | fracas (le Czar tombe), clameur, fanfare                                         |
| Sablier vide / « Arrêter » avec des PV | **ricanement du Czar** (remplace le gong proposé d'abord)                        |

Réponses de David :

- **Un seul réglage « Son »** pour le Grand Prix et la bataille (le choix déjà retenu au Grand
  Prix vaut pour la bataille).
- Tic-tac sur les **15** dernières secondes, discret.
- Fond **vent + tambours lents**.
- Grognement quand il devient furieux : oui. Ricanement à la fin perdue : oui (« un ricanement me
  va très bien » ; la règle « jamais un écran d'échec » porte sur l'affichage, pas sur le son).
- Roulement de tambour pour la dernière poignée : oui.
- Effets à l'écran : **éclairs** au passage furieux (et de temps en temps ensuite), **sablier qui
  pulse** sur les 15 dernières secondes, **chute du Czar** et **flocons dorés** à la victoire ;
  rien de tout ça si l'ordinateur demande moins d'animations.

## Sons retenus (Freesound, CC0 vérifié sur chaque page le 2026-12-19)

| Fichier        | Source                                                                        | Découpe                        |
| -------------- | ----------------------------------------------------------------------------- | ------------------------------ |
| bouclier.m4a   | 370203 « shield guard » (choisi par David, le 1er « metal clink » grésillait) | 0–0,8 s                        |
| tambour.m4a    | 509528 « Alfaia Hit »                                                         | 0–1,4 s                        |
| cor.m4a        | 539956 « war horn »                                                           | entier, 4,36 s                 |
| coup.m4a       | 733887 « Sword Impact »                                                       | 0–0,5 s                        |
| etoile.m4a     | 333696 « Thin bell ding 1 »                                                   | 0–1,6 s                        |
| tonnerre.m4a   | 683421 « Short_Thunder_Mid »                                                  | 0–6 s                          |
| grognement.m4a | 171178 « MonsterGrowl »                                                       | 0,05–2,64 s                    |
| roulement.m4a  | 197763 « drum roll »                                                          | entier, 1,71 s                 |
| fracas.m4a     | 178202 « CrashingMetalObjects »                                               | 0–2,8 s                        |
| ricanement.m4a | 646307 « Evil Laugh_1 »                                                       | 0–2,4 s                        |
| vent.m4a       | 117136 « Wind\_\_Artic\_\_Cold »                                              | 2–30 s, bouclé en fondu de 2 s |
| tambours.m4a   | 274223 « War Drum Loop »                                                      | entier, bouclé en fondu 0,12 s |

Clameur et fanfare : celles du Grand Prix. Tic-tac synthétisé. Traitement : `ffmpeg` (installé le
2026-12-19 à la demande de David) pour décoder et encoder (AAC mono 64 kbit/s), script Python pour
découpe, fondus, crête à −1 dBFS, boucles. Candidats de rechange (CC0) : tambour 88601, 410149 ;
cor 512490, 402753 ; coup 616492, 556708 ; étoile 611113 ; tonnerre 581124, 744722 ; grognement
449820, 188949 ; roulement 77305, 201211 ; fracas 703248, 471192 ; ricanement 169826, 362330 ; vent
877972, 675701 ; tambours 342465, 328743.

## Fait

- `src/lib/czar/czar-sounds.ts` (+ 12 tests) : chef d'orchestre pur ; `isLastBreath` dans `display.ts`.
- `src/lib/czar/czar-audio.ts` : lecteur Web Audio (fond vent + tambours, calme ↔ furieux sans
  couper la boucle, tic-tac synthétisé).
- Tableau : bouton « Son » (clé `grand-prix-son` partagée), branchements attente, départ, coups,
  seuils (aussi par la relecture), tic-tac, fin (annonce, arrêt ou relecture, une fois).
- Effets : éclairs (furieux), sablier qui pulse (15 s), chute du Czar et flocons dorés (victoire).
- `e2e/verifs/czar.spec.ts` : espion Web Audio, nouveau test « sablier vide » ; 4 tests verts
  (ordi-chrome, 1,5 min). Captures vues : éclair, sablier rouge, chute et flocons.
- Doc : `docs/systeme/bataille-czar.md` § Ambiance sonore et effets, `grand-prix.md` (réglage commun).
- Relecture `code-reviewer` (Sonnet) : rien de bloquant. Corrigés : fin constatée par la relecture
  sonnée seulement si elle date de moins de 15 s ; « 3 » posé dès le départ (le fond ne
  démarrait et ne s'arrêtait plus pour rien) ; constante des 15 s dans `display.ts` ; flocons
  dorés limités à deux chutes. Acceptés : fin jamais sonnée depuis l'attente (annonces perdues),
  éclair sans tonnerre sur une page rechargée déjà furieuse, chute muette si on revient des
  questions.
