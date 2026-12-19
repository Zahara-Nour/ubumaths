# Chantier `grand-prix-son-arrivee` — un « ding » quand un élève arrive

## Reprendre ici

- **État** : chantier ouvert le 2026-12-19. Hennissement refusé par David (« je préfère un ding
  de départ CC0 ») ; cinq dings CC0 envoyés à l'écoute ; phase 0 proposée ; rien codé.
- **Prochaine action** : attendre le choix du ding et la validation de la phase 0, puis tests du
  chef d'orchestre (`race-sounds.ts`), fichier `static/sounds/grand-prix/arrivee.m4a`,
  branchement dans `race-board-show.svelte.ts` (vrai tableau et démo).
- **En attente de David** : quel ding (1 à 5) ; phase 0 ci-dessous.
- **Pièges** : le son vit dans le module commun `race-board-show.svelte.ts` (vrai tableau et
  `/dev/grand-prix-demo`). Espion des sons des tests à l'écran : `e2e/verifs/helpers/sons-grand-prix.ts`
  reconnaît un son à la durée de son fichier (durée à ajouter). `test:verifs` : `--project=ordi-chrome`.
- **Worktree** : `../ubumaths-wt-grand-prix-son-arrivee`, branche `feat/grand-prix-son-arrivee`.

## Sources (Freesound, CC0 vérifié sur chaque page le 2026-12-19)

Hennissement « horse's whinny » (Kubuzz, 347036) : **refusé par David**.

Dings envoyés à l'écoute (découpe : depuis l'attaque, 1,6 s, fondu de sortie 0,45 s, mono, crête
−1 dBFS, AAC 64 kbit/s) :

| N°  | Fichier envoyé       | Source                                                   |
| --- | -------------------- | -------------------------------------------------------- |
| 1   | sonnette de comptoir | 879808 « Service Bell Ding » (Qvantor)                   |
| 2   | ding d'ascenseur     | 879807 « Elevator Ding » (Qvantor)                       |
| 3   | clochette            | 611113 « bell ding 1.wav » (5ro4, clochette de dressage) |
| 4   | verre qui tinte      | 255156 « Bell ding » (jmayoff, fourchette sur un verre)  |
| 5   | cloche               | 486088 « Bell. » (SamsterBirdies)                        |

Pas pris : 333696 « Thin bell ding 1 » (déjà l'étoile du Czar).

## Phase 0 (proposée)

1. **Quand** : un cavalier de plus dans la salle d'attente (annonce ou relecture), au tableau
   projeté seulement ; rien pour les cavaliers déjà là à l'ouverture de la page.
2. **Espacement** : au plus un ding toutes les 1,5 s (30 élèves qui arrivent ensemble ne
   font pas une bouillie).
3. Son coupé : rien. Même réglage « Son » qu'aujourd'hui.
4. La démonstration l'a aussi (module commun).

## Fait

(rien encore)
