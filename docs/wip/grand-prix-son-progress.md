# Chantier `grand-prix-son` — ambiance sonore du Grand Prix

## Reprendre ici

- **État** : PR 1 (unique) ouverte, relue (code-reviewer), tests verts ; NE PAS merger avant l'écoute de David.
- **Prochaine action** : David écoute les 6 sons (liens du message) ; remplacer ceux qui ne
  plaisent pas (candidats ci-dessous), puis merger.
- **En attente de David** : son écoute des sons.
- **Pièges** : pas de ffmpeg sur le Mac mini ; découpe en Python (`wave`) + `afconvert`
  (mp3 → wav → AAC m4a). L'espion du test reconnaît un son à la **durée** de son fichier : un
  fichier remplacé change `SOUND_DURATIONS` dans `e2e/verifs/grand-prix.spec.ts`.
- **Worktree** : `../ubumaths-wt-grand-prix-son`, branche `feat/grand-prix-son`.

## Phase 0 (validée par David le 2026-12-18)

Question : « est-ce qu'on pourrait ajouter une ambiance sonore au jeu du grand-prix ? par exemple
des hourras quand un cheval avance ? ». Proposé puis validé :

- Son au **tableau projeté seulement** ; téléphones muets.
- Compte à rebours : 3 bips, trompette sur « Partez ! ».
- Cheval qui avance : sabots courts et discrets (pas un hourra par foulée : bouillie à 30 élèves).
- Hourras : prise de tête, entrée dans le dernier quart ; au plus un toutes les 2 à 3 s.
- Arrivée : clameur + fanfare. Course arrêtée par le prof : pas de clameur. Onglet caché : silence.
- Bouton 🔊/🔇, réglage retenu.
- Réponses de David : **vrais enregistrements CC0**, **son actif par défaut**, **fond de foule**.

## Sons retenus (Freesound, CC0 vérifié sur chaque page le 2026-12-18)

| Fichier     | Source                                                               | Découpe                        |
| ----------- | -------------------------------------------------------------------- | ------------------------------ |
| depart.m4a  | 855457 « Real Trumpet Fanfare 1 »                                    | 0–5,3 s                        |
| fanfare.m4a | 855458 « Real Trumpet Fanfare 2 »                                    | 0–8,4 s                        |
| hourra.m4a  | 267249 « Crowd Cheer 1 » (BerlinGameScene)                           | 0,3–3,4 s                      |
| clameur.m4a | 852097 « Heavy Cheering from Students in a School Auditorium »       | entier, 9,9 s                  |
| fond.m4a    | 678541 « AF Crowd Cheer Natural Ending »                             | 1–27 s, bouclé en fondu de 2 s |
| sabots.m4a  | 392237 « Horse Galopp Race Pferderennen 02 » (vrai champ de courses) | entier, 6,4 s                  |

Candidats de rechange (tous CC0) : hourra 852097 (début), 651646, 393402 ; clameur 346689
(à partir de 4,5 s), 678541 ; fond 204950 (vrai champ de courses, mais haut-parleur et voix
anglaises), 381373 (murmure) ; sabots 197212 (noix de coco, bouclable), 684446 ; trompette
350428, 242207. Écartés : sons CC-BY (attribution), voix intelligibles (mineurs en classe).

## Fait

- `src/lib/grand-prix/race-sounds.ts` (+ 9 tests) : chef d'orchestre pur, réglage retenu.
- `src/lib/grand-prix/race-audio.ts` : lecteur Web Audio (déblocage au clic, fond en boucle,
  onglet caché = silence).
- Tableau projeté : bouton « Son » / « Son coupé », branchements départ, foulée, moments forts,
  arrivée.
- `e2e/verifs/grand-prix.spec.ts` : espion Web Audio, vert (ordi-chrome, 40 s).
- Doc : `docs/systeme/grand-prix.md` § Ambiance sonore.
- Relecture `code-reviewer` (Sonnet) : corrigés — stockage refusé qui empêchait le montage de la
  page (`browserStorage()`), bips et trompette joués après un arrêt pendant le compte à rebours
  (`cancelPending`), « Son coupé » qui laissait finir les sons en cours (gain maître), saturation
  à l'arrivée (limiteur), contexte Safari « interrupted » non repris.
