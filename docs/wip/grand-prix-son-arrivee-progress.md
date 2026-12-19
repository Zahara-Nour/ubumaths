# Chantier `grand-prix-son-arrivee` — un hennissement quand un élève arrive

## Reprendre ici

- **État** : chantier ouvert le 2026-12-19, à la demande de David (« oui avec a » : un
  hennissement enregistré, CC0). Deux découpes envoyées à David ; phase 0 proposée ; rien codé.
- **Prochaine action** : attendre le choix de la découpe et la validation de la phase 0, puis
  tests du chef d'orchestre (`race-sounds.ts`), fichier `static/sounds/grand-prix/hennissement.m4a`,
  branchement dans `race-board-show.svelte.ts` (vrai tableau et démo).
- **En attente de David** : découpe longue (2,25 s) ou courte (1,3 s) ; phase 0 ci-dessous.
- **Pièges** : le son vit dans le module commun `race-board-show.svelte.ts` (vrai tableau et
  `/dev/grand-prix-demo`). Espion des sons des tests à l'écran : `e2e/verifs/helpers/sons-grand-prix.ts`
  reconnaît un son à la durée de son fichier (durée à ajouter). `test:verifs` : `--project=ordi-chrome`.
- **Worktree** : `../ubumaths-wt-grand-prix-son-arrivee`, branche `feat/grand-prix-son-arrivee`.

## Source

« horse's whinny », Kubuzz, https://freesound.org/s/347036/ — Creative Commons 0, vérifié sur sa
page le 2026-12-19. Hennissement net entre 1,2 et 3,3 s. Découpes : long 1,15–3,40 s (fondu de
sortie 0,5 s), court 1,15–2,45 s (fondu 0,35 s) ; mono, crête −1 dBFS, AAC 64 kbit/s.
Écarté : 538438 (bruno.auzet, CC0) : hennissement noyé dans la charrette.

## Phase 0 (proposée)

1. **Quand** : un cavalier de plus dans la salle d'attente (annonce ou relecture), au tableau
   projeté seulement ; rien pour les cavaliers déjà là à l'ouverture de la page.
2. **Espacement** : au plus un hennissement toutes les 1,5 s (30 élèves qui arrivent ensemble ne
   font pas une bouillie).
3. Son coupé : rien. Même réglage « Son » qu'aujourd'hui.
4. La démonstration l'a aussi (module commun).

## Fait

(rien encore)
