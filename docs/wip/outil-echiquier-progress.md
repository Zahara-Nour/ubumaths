# Chantier `outil-echiquier` — outil n° 67 : l'échiquier d'un problème

Lot `echiquier` de [outils-lots.md](outils-lots.md) ; ligne 67 d'[outils-manquants.md](outils-manquants.md).
Relevé d'origine : [idees-6e-problemes-releve.md](../archive/wip/idees-6e-problemes/idees-6e-problemes-releve.md)
(6N5-14 à 6N5-16), point 5-001 (et 6e, résolution de problèmes).

## Reprendre ici

_Mis à jour le 2026-11-30, PR 2 « griser » prête à ouvrir._

- **État** : PR 1 « construire » mergée (#3474). PR 2 « griser » codée : `griser:` (parseur, juge,
  masquage `griser: ?`, bouton « Griser » / « Réactiver », hachures écran et PDF, catalogue, doc
  système) ; tests verts, `test:verifs` vert, revue Opus sans finding
- **Prochaine action** : PR ouverte → CI → merge ; puis chantier clos (versement du journal)
- **En attente de David** : rien (G2 non tranché, défaut : pas de variante « griser seulement ») ·
  **Pièges en cours** : `VERIFS_PORT=5188` ; l'en-tête « Vérifié contre le code » de
  `docs/systeme/ubumark.md` est en conflit à chaque merge (version de `main` + sa ligne)
- **Worktree / branche** : `../ubumaths-wt-outil-echiquier-griser` · `feat/outil-echiquier-griser`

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

## Phase 0 de « griser » (PR 2, 2026-11-30)

Exercice d'origine 6N5-15 (relu dans `extern/banque-exercices/`) : chaque en-tête a un bouton
« Griser » qui devient « Réactiver » ; une ligne ET une colonne peuvent être à griser ensemble
(« la ligne masse et la colonne sac »).

### Comportements proposés

- **Nominal** — « Léa achète 5 kg de pommes à 3 € le kg et 2 kg de poires à 4 € le kg. Quel est
  le prix des pommes ? ». Bloc : `colonnes: pommes | poires`, `griser: poires`. L'élève construit
  le tableau complet (3 lignes × 2 colonnes, comme en PR 1), puis appuie sur « Griser » sous
  l'en-tête « poires » : la colonne devient grise (fond gris, texte pâle, listes toujours
  modifiables). Juste si le tableau est le bon ET les lignes/colonnes grisées sont exactement
  celles de l'auteur.
- **Ligne et colonne** — « … son sac pèse 2 kg » : `griser: masse ; sac` grise une ligne et une
  colonne ; la case au croisement est grise une seule fois.
- **Limite** — tableau juste mais grisage faux : faux, message « Ton tableau est juste, mais la
  colonne poires ne sert pas : grise-la. » (ou « … la ligne masse sert : ne la grise pas. ») ;
  tableau faux : le message de la PR 1, le grisage n'est pas jugé. On peut griser une ligne dont
  l'en-tête n'est pas encore choisi. Retirer une ligne grisée retire son grisage.
- **Affichage tout construit** (sans `construire:`, et le corrigé) : les lignes/colonnes à griser
  sont montrées grises.
- **PDF** : sous le tableau vide, « Puis hachure les lignes et les colonnes qui ne servent pas. » ;
  corrigé imprimé : lignes/colonnes hachurées.
- **Erreur d'auteur** — `griser:` nomme un en-tête qui n'est pas dans `lignes:` ni `colonnes:`, ou
  qui est dans les deux ; tout griser (toutes les lignes ou toutes les colonnes) : refus du bloc.

### Réponses de David (2026-11-30, « je te suis »)

- G1 bouton « Griser » / « Réactiver » sous l'en-tête · G3 message qui nomme la ligne ou la colonne ·
  G4 « hachure »
- **G2 non tranché** (aucune recommandation de ma part) : défaut qui ne change rien, **pas** de
  variante « griser seulement » ; `griser:` sans `construire:` = tableau montré avec ses hachures

### Questions à David (G1-G4)

- **G1** Geste : un petit bouton « Griser » / « Réactiver » sous chaque en-tête, à côté de la
  croix (comme l'original), plutôt que toucher l'en-tête (qui ouvre déjà la liste) ?
- **G2** Variante « griser seulement » : `griser:` sans `construire:` = le tableau est donné tout
  construit et l'élève n'a qu'à griser (exercice plus court, pour démarrer) ?
- **G3** Message quand le tableau est juste mais le grisage faux : nommer la ligne/colonne en
  cause (proposé), ou dire seulement « le grisage n'est pas le bon » ?
- **G4** PDF : « hachure » (proposé, un crayon gris à la main se voit mal à la photocopie) ou
  « barre » ?

## Journal

- 2026-11-30 (soir) : merge de `main` (conflits de doc `ubumark.md`, `utilitaires-et-demos.md`
  résolus : version de `main` + ligne de l'échiquier) ; les 6 fichiers rouges de la suite large
  verts seuls (225 tests, délais) ; « + Colonne » coupé à droite sur iPhone / Android → boutons
  d'ajout sous le tableau, assertion de largeur dans la vérif ; revue Sonnet : 2 findings corrigés
  (test rouge vu pour « + Ligne » à froid).
- 2026-11-30 : #3474 mergée (un 2e conflit de doc `ubumark.md` résolu avant).
- 2026-11-30 (PR 2) : phase 0 « griser » (G1-G4), « je te suis » ; tests rouges (juge, parseur,
  PDF, masquage) puis code ; `test:verifs` 4/4 (captures `griser-*`) ; revue Opus : rien de
  bloquant, un test ajouté (`Griser :` en tête du bloc, masqué).
