# Chantier `grand-prix-son-arrivee` — un « ding » quand un élève arrive

## Reprendre ici

- **État** : phase 0 validée par David le 2026-12-19 (« je te suis » : son 6, sabots au pas ;
  1,5 s d'écart ; son coupé = rien ; démo aussi). Codé, testé, vérifié à l'écran.
- **Prochaine action** : PR ouverte (revue `code-reviewer` : aucun bug ; corrigé : pas de son sur
  une course abandonnée) ; merger à la CI verte, puis archiver ce journal.
- **En attente de David** : rien.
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

Sons « hippiques » courts (David : « d'autres bruits courts qui font penser aux courses ») :

| N°  | Fichier envoyé | Source                                             | Découpe            |
| --- | -------------- | -------------------------------------------------- | ------------------ |
| 6   | sabots au pas  | 581833 « SFX - Horse - Walk » (MrFizzywig, tasses) | 2,80–3,80 s, 3 pas |
| 7   | clic de langue | 175678 « Tongue Click » (SaundKlyp)                | 4,72–5,17 s        |
| 8   | ébrouement     | 479792 « R23-49-Horse Breathing » (craigsmith)     | 19,10–20,10 s      |

Sonneries électriques (David : « la cloche/sonnette/alarme qui marque le début d'une course »),
1,2 s chacune, fondu de sortie 0,4 s :

| N°  | Fichier envoyé        | Source                                                         |
| --- | --------------------- | -------------------------------------------------------------- |
| 9   | sonnerie d'usine      | 189782 « Bell, Factory, Break » (dnewtonjr, cloche électrique) |
| 10  | sonnerie d'école      | 403459 « Modern School Bell » (BennettFilmTeacher)             |
| 11  | sonnerie électronique | 378394 « School bell » (compte supprimé, CC0)                  |

Écartés : 435735 (NonCommercial), 106831 (NonCommercial), 11171 (Attribution).

Cherchés sans trouver de CC0 : fer à cheval, cloche d'hippodrome, ouverture des stalles, grelots
de harnais. Écartés : 479682 (galop, trop proche des sabots de la course), 549882 (calèche dans
la rue).

Pas pris : 333696 « Thin bell ding 1 » (déjà l'étoile du Czar).

## Phase 0 (validée le 2026-12-19, son 6)

1. **Quand** : un cavalier de plus dans la salle d'attente (annonce ou relecture), au tableau
   projeté seulement ; rien pour les cavaliers déjà là à l'ouverture de la page.
2. **Espacement** : au plus un ding toutes les 1,5 s (30 élèves qui arrivent ensemble ne
   font pas une bouillie).
3. Son coupé : rien. Même réglage « Son » qu'aujourd'hui.
4. La démonstration l'a aussi (module commun).

## Fait

- `static/sounds/grand-prix/arrivee.m4a` (son 6), `CREDITS.txt`.
- `race-sounds.ts` : `joined()`, `ARRIVAL_GAP_MS` (+2 tests) ; `race-audio.ts` : fichier, gain 0,5 ;
  `race-board-show.svelte.ts` : `joined()` (+1 test).
- Vrai tableau : annonce `rider_joined` en attente, et cavaliers découverts par une relecture (un
  seul son). Démo : chaque arrivée.
- À l'écran : `grand-prix.spec.ts` (le son est joué, sans clic sur le tableau après le
  lancement), `grand-prix-demo.spec.ts` (2 à 6 sons pour 25 élèves en 6 s) : verts.
