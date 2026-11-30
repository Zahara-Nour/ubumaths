# Chantier `outil-echiquier` — outil n° 67 : l'échiquier d'un problème

Lot `echiquier` de [outils-lots.md](outils-lots.md) ; ligne 67 d'[outils-manquants.md](outils-manquants.md).
Relevé d'origine : [idees-6e-problemes-releve.md](../archive/wip/idees-6e-problemes/idees-6e-problemes-releve.md)
(6N5-14 à 6N5-16), point 5-001 (et 6e, résolution de problèmes).

## Reprendre ici

_Mis à jour le 2026-11-30, après #3474._

- **État** : PR 1 « construire » mergée (#3474) : bloc ```echiquier (parseur, juge, masquage,
  écran, corrigé, PDF, série, catalogue, éditeur riche, doc système) ; worktree retiré
- **Prochaine action** : PR 2 « griser » (Q1 du découpage) : nouveau worktree
  `git worktree add -b feat/outil-echiquier-griser ../ubumaths-wt-outil-echiquier-griser origin/main`,
  phase 0 des comportements à écrire et faire valider avant de coder
- **En attente de David** : rien · **Pièges en cours** : `VERIFS_PORT=5188` (5176 peut être pris) ;
  suite large en parallèle de `test:verifs` = délais dépassés ; copier `.env` ET `.env.local` ;
  l'en-tête « Vérifié contre le code » de `docs/systeme/ubumark.md` est en conflit à chaque merge
  (version de `main` + sa ligne)
- **Worktree / branche** : aucun (prochain : `../ubumaths-wt-outil-echiquier-griser`)

## Décisions de David (2026-11-30, « je te suis » sur mes recommandations)

- Q1 deux PR : construire, puis griser · Q2 données choisies dans une liste · Q3 ordre indifférent
- Q4 PDF : tableau vide d'une ligne et d'une colonne de plus que l'attendu, listes dessous
- Q5 nom du bloc : ` ```echiquier `

## Phase 0 (2026-11-30)

L'échiquier (méthode de l'IREM de Lorraine, « La lecture d'énoncés et le sens des opérations ») :
un tableau dont les lignes sont des **grandeurs** (prix unitaire, masse, prix total…) et les
colonnes des **objets** (pommes, cahier, total…). Une relation sur une ligne → plutôt addition /
soustraction ; sur une colonne → plutôt multiplication / division.

### Comportements proposés

- **Nominal** — « Au marché, Léa achète 5 kg de pommes à 3 € le kg. Quel est le prix des
  pommes ? ». L'élève voit un tableau vide d'une ligne et d'une colonne. Chaque en-tête est une
  liste (MySelect) : lignes parmi « prix unitaire, masse totale, prix total, nombre de fruits,
  durée », colonnes parmi « pommes, oranges, total, cartable vide ». Boutons « + ligne »,
  « + colonne », et une croix pour retirer une ligne ou une colonne. Il construit 3 lignes × 1
  colonne, puis place les données dans les cases (liste : « 3 €/kg », « 5 kg », « ? »). Juste si
  les mêmes en-têtes sont choisis (l'ordre des lignes et des colonnes ne compte pas) et chaque
  donnée est dans la bonne case.
- **Limite** — l'élève a pris « durée » en plus : faux, le corrigé montre l'échiquier attendu et
  dit « la ligne durée ne sert pas ». Même en-tête choisi deux fois : refusé à la saisie (la liste
  ne propose plus un en-tête déjà pris).
- **Griser** (6N5-15) — l'énoncé a une donnée inutile (la masse du sac) : l'élève construit
  l'échiquier complet, puis touche l'en-tête d'une ligne ou d'une colonne pour la griser. Juste si
  le tableau est le bon ET les lignes/colonnes grisées sont celles attendues.
- **Erreur d'auteur** — un en-tête attendu absent des choix, une case attendue hors du tableau,
  plus de 5 lignes ou 5 colonnes : refus du bloc avec un message.

### Syntaxe d'auteur proposée

````text
```echiquier
lignes: prix unitaire ; masse totale ; prix total
colonnes: {{fruit}}
cases: {{p}} €/kg ; {{m}} kg ; ?
autres lignes: nombre de fruits ; durée
autres colonnes: oranges ; total ; cartable vide
construire: oui
```
````

`cases:` se lit ligne par ligne (une ligne de cases par `;`, colonnes séparées par `|`). Sans
`construire:`, le bloc s'affiche tout construit (énoncé, corrigé). `griser: masse ; sac` ajoute le
geste de griser.

Le « en ligne ou en colonne ? » et « quelle opération ? » de 6N5-14 restent des cases choix
ordinaires sous le bloc (pas dans l'outil). Les cases calculées de 6N5-16 se font déjà avec un
tableau à cases `$?$`.

### Questions à David

- **Q1** Découpage : PR 1 = construire (en-têtes + données dans les cases), PR 2 = griser. D'accord ?
- **Q2** Les données dans les cases : l'élève les **choisit dans une liste** (comme l'original),
  ou les en-têtes suffisent et les cases se remplissent seules une fois le tableau juste ?
- **Q3** Ordre des lignes et colonnes : indifférent (proposé), ou imposé par l'auteur ?
- **Q4** PDF (série imprimée) : tableau vide de 3 × 3 cases avec la liste des en-têtes possibles
  dessous, l'élève écrit à la main. D'accord ?
- **Q5** Nom du bloc : ` ```echiquier ` (le mot de la méthode) ?

## Journal

- 2026-11-30 (soir) : merge de `main` (conflits de doc `ubumark.md`, `utilitaires-et-demos.md`
  résolus : version de `main` + ligne de l'échiquier) ; les 6 fichiers rouges de la suite large
  verts seuls (225 tests, délais) ; « + Colonne » coupé à droite sur iPhone / Android → boutons
  d'ajout sous le tableau, assertion de largeur dans la vérif ; revue Sonnet : 2 findings corrigés
  (test rouge vu pour « + Ligne » à froid).
- 2026-11-30 : #3474 mergée (un 2e conflit de doc `ubumark.md` résolu avant).
