# Chantier `outil-robot-executer` : robot à exécuter, toucher la case d'arrivée (outil n° 104)

## Reprendre ici

_Mis à jour le 2026-11-30, après #3463._

- **État** : lot clos, outil 104 livré (#3463) · **Prochaine action** : aucune · **En attente de
  David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : retirés

Lot `robot-executer` ([outils-lots.md](../../wip/outils-lots.md)) : outil n° 104 seul. Idée d'origine : fiche F6
du chantier [idees-6e-informatique](../idees-6e-informatique/idees-6e-informatique-progress.md) (leurs 6I1B, 6I1B-1, 6I1B-2,
6I1B-8 ; points 6-195, 6-196).

## Phase 0 — outil 104 (2026-11-30)

Aujourd'hui ` ```robot ` sans `produire:` n'est qu'un dessin : pour « où arrive le robot ? », il faut une
figure à part avec des points A à D et une case choix.

### Syntaxe proposée

````text
```robot
quadrillage: 6 x 5
codage: avance-pivote
départ: 1, 1, droite
executer: avance de 3, pivote à gauche, avance de 2, pivote à droite, avance de 1
interdites: 3, 3
couleurs: rouge 5, 3 ; bleu 4, 3 ; jaune 2, 4
```
````

- `executer:` = le code que le robot suit (flèches ou avance-pivote, même notation que la réponse de
  `produire:`, variables `{{a}}` permises). Avec `executer:`, le bloc devient une question à une case :
  **l'élève touche la case où le robot s'arrête**.
- `couleurs:` = des cases colorées, aussi permises sans `executer:` (dessin seul, pour une case choix
  « quelle couleur ? » écrite à côté).

### Ce que voit l'élève

- **Nominal** : au-dessus du quadrillage, le code en cartes non touchables (les mêmes cartes que
  `produire:`). L'élève touche une case : elle se marque d'une croix. Il touche une autre case : la
  croix y passe. Il retouche la case marquée : la croix s'en va. Exemple : départ (1, 1) vers la droite,
  « avance de 3, pivote à gauche, avance de 2 » ; Léa touche (4, 3) → juste.
- **Validé** : le trajet du robot dessiné, le robot sur sa case d'arrivée (son nez dans son sens en
  avance-pivote). Juste : la case en vert. Faux : la case de l'élève en rouge, la bonne en vert.
- **Limite** : le code ramène le robot à son départ → toucher le départ est juste (piège voulu).
  L'élève touche une case où le robot passe sans s'arrêter → faux, message « Le robot passe par
  cette case, mais il continue. » ; une case hors du trajet → « Le robot ne passe pas par cette
  case. »
- **Erreur de l'élève** : aucune case touchée → la case est vide, « Tu n'as touché aucune case. »
- **Erreur d'auteur** (refusée à l'enregistrement, ou tirage refait avec des variables, comme
  `produire:`) : le code fait sortir le robot ou le fait buter sur une case grise ; `executer:` avec
  `produire:` ou `arrivée:` (la case verte donnerait la réponse) ; plus de 15 instructions ; couleur
  inconnue, case colorée grise ou hors du quadrillage.
- **PDF** : le code écrit en texte au-dessus du quadrillage et « Fais une croix dans la case où le
  robot s'arrête. » ; jamais la réponse. Corrigé : la case d'arrivée marquée.

### Questions à David

- **Q1** — Le code : dans le bloc, en cartes au-dessus du quadrillage (recommandé : l'énoncé n'a pas
  à le recopier, l'élève voit les mêmes cartes que quand il écrit un code), ou écrit par l'auteur dans
  l'énoncé ?
- **Q2** — Couleurs permises : rouge, bleu, jaune, orange, violet (pas de vert, réservé à l'arrivée).
  Pour les élèves qui distinguent mal les couleurs, une lettre dans chaque case colorée (R, B, J…) ?
  Je propose oui.
- **Q3** — Le sens final du robot (« dans quelle direction regarde-t-il ? », leur 6I1B-8) : hors de
  cet outil (une case choix à côté, le corrigé dessine déjà son nez), d'accord ?
- **Q4** — Les messages de la case fausse (« passe par cette case, mais il continue » / « ne passe
  pas par cette case ») : utiles, ou un simple « Ce n'est pas la bonne case. » ?

### Décisions (2026-11-30)

David : « je valide », toute la proposition : Q1 code en cartes dans le bloc ; Q2 cinq couleurs sans
vert, une lettre dans chaque case colorée ; Q3 sens final hors de l'outil ; Q4 les deux messages
d'une case fausse (proposition écrite).

Ajouté pendant le code, vu à l'écran : une case colorée qui est aussi l'arrivée garde sa couleur
au corrigé (bord vert épais), sinon « note la couleur » perdait la couleur.

## Historique

- 2026-11-30 : lot réservé par `pnpm outils lancer`, worktree ouvert. Outil vérifié absent du code
  (`robot-parser.ts`, `robot-moteur.ts`, `RobotCode.svelte` : ni `executer:` ni `couleurs:`). Phase 0
  écrite.
- 2026-11-30 : phase 0 validée. `executer:` et `couleurs:` dans le parseur, juge de la case touchée
  (réponse `4,3`, attendue `executer <scène> | <code>`), générateur (tirage refait si le robot sort
  ou bute), écran (cartes lues, cases à toucher, clavier), corrigé, PDF, série d'automatismes,
  catalogue, doc système. Rendu vu par captures du navigateur des tests et `pnpm voir`.
- 2026-11-30 : revue (Opus) : corrigé PDF d'un robot ramené au départ, couleur gardée au PDF, couleurs du robot à produire, libellés d'auteur ; tout corrigé. #3463 mergée, lot clos.
