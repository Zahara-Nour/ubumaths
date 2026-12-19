# Chantier « Qui est-ce ? » mathématique — journal

## Reprendre ici

_Mis à jour le 2026-12-19, lot 1 codé (logique), PR en cours._

- **État** : phase 0 **validée** (D1 à D8) ; nom inscrit dans CONTEXT.md ; lot 1 codé dans `src/lib/games/polonais-masque/` (39 tests verts).
- **Prochaine action** : merger la PR du lot 1, puis lot 2 (page solo) une fois tranchées les questions « À trancher avant le lot 2 ».
- **En attente de David** : les questions « À trancher avant le lot 2 », et le choix des questions du pack (premier exclu, voir « Lot 1 »).
- **Pièges** : l'ancienne branche `origin/claude/guess-who-math-game-hOQCl` ne se merge pas. On n'y reprend que des idées et la logique maths (relue), jamais ses migrations ni ses policies.
- **Worktree / branche** : `../ubumaths-wt-qui-est-ce` · `feat/qui-est-ce`.

---

## Ce qu'on reprend de l'ancienne branche

Bilan fait le 2026-12-19. La branche contient 21 commits d'une session claude.ai/code, sans PR, soit 59 fichiers et environ 15 200 lignes.

- **À reprendre (relu et adapté)** : `src/lib/utils/guess-who/*-properties.ts` et leurs tests. Ce sont les propriétés des nombres, fractions, figures, expressions, fonctions et polyèdres. On reprend aussi l'idée des 22 packs par niveau, du CM1 à la 1re.
- **À refaire** : les migrations, qui ont un horodatage de 2025, antérieur au schéma de base. Il faut aussi refaire les policies RLS, qui ont deux failles. (1) Les deux secrets sont dans la même ligne, que chaque joueur peut lire. (2) Tout compte connecté peut lire les parties en attente, avec leur secret et leur lien. Rien n'y empêche non plus deux élèves d'écoles différentes de jouer ensemble, contrairement à l'ADR 0002.
- **À revoir** : le store temps réel, les composants (`MySelect`, `BackLink`), les succès et le classement global.

## Phase 0 — questions à David

### Q1. Nom du jeu à l'écran

« Qui est-ce ? » est le nom d'un jeu du commerce : il nous faut un nom à nous, qui ira dans CONTEXT.md.
Exemples : « Le Nombre caché », « Devine ma carte », un nom tiré du Royaume.

### Q2. Contre qui joue l'élève ?

- (a) **Contre l'ordinateur**, seul : aucun contact entre élèves, ce qui donne le premier lot le plus simple.
- (b) **Contre un camarade invité par un lien**, le lien ne marchant **que dans la même école**.
- (c) **File d'attente** comme le démineur à deux (même école, même niveau).
- Plusieurs réponses possibles, dans un ordre de lots.

### Q3. Qui répond aux questions ?

Exemple : Léa demande « ton nombre est-il divisible par 3 ? ».

- (a) **L'adversaire répond** oui ou non, et la machine vérifie. S'il se trompe, il est pénalisé (l'ancienne branche donnait des tours bonus à celui qui pose la question). Répondre devient l'exercice.
- (b) **La machine répond** toujours juste. L'exercice est seulement de rabattre les bonnes cartes.

### Q4. Qui rabat les cartes ?

Exemple : la réponse est « oui, divisible par 3 ».

- (a) **L'élève rabat lui-même** 10, 14, 25… S'il rabat à tort, la fin de partie le montre (« tu as rabattu 36, or 36 est divisible par 3 »).
- (b) **Rabat automatique**, plus de jeu que de maths.
- (c) L'élève rabat, avec **une aide** qui signale une erreur tout de suite.

### Q5. Comment pose-t-on une question ?

Je propose de choisir **seulement dans une liste** : pas de texte libre entre mineurs, et chaque question se vérifie. Exemple : « divisible par » puis « 3 ».
Faut-il en plus une question « Est-ce … ? » pour deviner, qui fait perdre la partie en cas d'erreur (règle d'origine) ?

### Q6. Quels packs au premier lot ?

Il y en a 22 possibles (nombres, fractions, figures, expressions, courbes, polyèdres).
Exemple de premier lot : les entiers de 2 à 99 (pair, premier, divisible par…, chiffre des unités, plus grand que…), pour le CM2 et la 6e.

### Q7. Récompenses et classement

Les choix possibles : des gidouilles pour une victoire (avec quel plafond ?), un classement de l'école (comme 2048 ou le démineur), des succès. Ou rien au premier lot.

### Q8. Question d'accès (à trancher avant tout SQL)

**Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?** Voici ma proposition :

- Chaque joueur voit la grille, les questions posées, les réponses, ses cartes rabattues et **son** secret.
- Il ne voit **jamais le secret de l'autre**, même par la base. Le secret est rangé à part, et seul le serveur le lit.
- Un élève ne voit une partie que s'il y joue. Il ne peut en rejoindre une que si elle vient de **son école**.
- Le prof voit toutes les parties de ses élèves (ADR 0002, option B). L'admin voit tout.
- Un camarade voit le **prénom** de son adversaire, rien d'autre.

## Décisions de David (2026-12-19)

- **D1 — Nom** : « **Le Polonais masqué** ». Le geste de rabattre une carte s'appelle « **passer à la trappe** » (canon d'_Ubu Roi_, acte III). Le jeu est rattaché à **Patatovie** (logique et ensembles). Jamais « Qui est-ce ? » à l'écran.
- **D2 — Adversaire** : d'abord **contre l'ordinateur**, puis **contre un camarade invité par lien, même école seulement**. Pas de file d'attente.
- **D3 — Réponses** : **l'adversaire répond**, la machine vérifie. Une réponse fausse est corrigée et montrée aux deux joueurs, et celui qui a posé la question rejoue. En solo, l'élève répond aux questions de l'ordinateur.
- **D4 — Trappe** : **l'élève passe lui-même les cartes à la trappe**. Ses erreurs sont montrées en fin de partie (« tu as passé 36 à la trappe, or 36 est divisible par 3 »). Une aide immédiate pourra devenir un réglage de pack pour le CM1.
- **D5 — Questions** : choisies **dans une liste**, sans texte libre. « Est-ce … ? » permet de deviner, et une devinette fausse fait perdre la partie.
- **D6 — Premier pack** : les **entiers de 2 à 99**, pour le CM2 et la 6e. Les fractions viendront ensuite, puis un lot par famille de packs à affichage propre (figures, courbes, polyèdres).
- **D7 — Récompenses** : **aucune** au premier lot. Ensuite, des gidouilles plafonnées comme pour les autres jeux. Pas de succès.
- **D8 — Accès** : chaque joueur voit la grille, les questions, les réponses, ses cartes passées à la trappe et **son** secret. Il ne voit **jamais celui de l'autre**, même en lisant la base : le secret est rangé à part, et seul le serveur le lit. Un élève ne voit que les parties où il joue, et n'en rejoint une que si elle vient de **son école**. Le prof voit toutes les parties de ses élèves, et l'admin voit tout. Un adversaire ne voit que le **prénom** de l'autre.

## Comportements validés

- **Nominal** : l'élève choisit un pack. Les deux joueurs ont la même grille de 24 cartes et chacun un Polonais différent. À son tour, on pose une question de la liste, l'autre répond oui ou non, puis on passe des cartes à la trappe. On gagne en démasquant le Polonais de l'autre par « Est-ce … ? ».
- **Limite** : il ne reste qu'une carte, et il faut encore la désigner par « Est-ce … ? ». Une question peut ne rien couper (« plus petit que 100 » dans le pack de 2 à 99) : elle est permise, mais le tour est perdu. L'élève peut passer à la trappe son propre Polonais si c'est une carte de sa grille de recherche, et il le découvre en fin de partie. Une partie se reprend après un rechargement de la page.
- **Erreur** : une réponse fausse est corrigée et montrée, et le questionneur rejoue (D3). Une devinette fausse fait perdre la partie. Une action hors de son tour est refusée par le serveur. Un lien ouvert depuis une autre école est refusé avec un message clair. Un adversaire qui se déconnecte a un délai de grâce, puis la partie est abandonnée.

## Découpage

1. **Lot 1 — la logique, sans écran ni base** (`src/lib/games/polonais-masque/`) : les propriétés des entiers et la liste de questions du pack 2-99, le tirage de la grille, l'arbitre (vérifier une réponse, appliquer une devinette, fin de partie, bilan des cartes mal passées à la trappe), et l'ordinateur adversaire (il pose des questions qui coupent la grille, répond toujours juste et rabat juste). Tests d'abord. Revue `code-reviewer` (Sonnet).
2. **Lot 2 — la page solo contre l'ordinateur** : écran de jeu, trappe, bilan de fin, partie gardée dans le navigateur. Rendu vérifié à l'écran.
3. **Lot 3 — le duel par lien, même école** : tables et RLS (secret à part, D8), API avec Zod, temps réel. Tests d'intégration RLS, `code-reviewer` + `security-auditor`.
4. **Lots suivants** : un pack ou une famille de packs par lot, puis les gidouilles (D7).

## À trancher avant le lot 2

- La page solo est-elle **ouverte sans compte** (comme 2048), ou réservée aux élèves connectés ? Si on veut que le prof voie aussi les parties solo (D8), il faut un compte et une table dès le lot 2.
- Où le jeu apparaît-il : dans le catalogue des jeux, dans une page de Patatovie, ou aux deux endroits ?

## Lot 1 — la logique (2026-12-19)

- `questions.ts` : 35 questions du pack 2-99, choisies dans une liste. Elles portent sur : pair ; multiple de 3, 4, 5, 9 ou 10 ; plus grand que 10, 20… 90 ; chiffre des unités ; chiffre des dizaines. Toutes coupent la plage 2-99 (test).
- **Choix à faire valider par David** : « premier » est **exclu**, parce que c'est une notion de 5e et que le pack vise le CM2 et la 6e. « Multiple de 2 » n'y est pas, puisque « pair » le dit déjà. Le mot retenu est « multiple de », pas « divisible par ».
- `grid.ts` : 24 entiers distincts rangés dans l'ordre croissant, et deux Polonais différents. Le hasard est injecté pour que les tests soient rejouables.
- `referee.ts` : l'arbitre, en fonctions pures (`ask`, `answer`, `endTurn`, `guess`, `trap`, `untrap`), plus `candidates` et `wrongTraps` (le bilan de fin, D4). Un coup refusé rend une erreur (`not_your_turn`, `wrong_phase`, `not_in_grid`, `game_over`) et ne lève jamais d'exception. La trappe se modifie à tout moment : c'est le tableau de recherche du joueur.
- `computer.ts` : l'ordinateur. Il répond juste et coupe ses cartes possibles au plus près de la moitié, en tirant au hasard entre les meilleures questions. Il devine quand il ne lui reste qu'une carte. Deux ordinateurs finissent toujours une partie, en moins de 16 tours (test sur 30 graines).
- **Pour le lot 2** : l'ordinateur joue « parfait », il trouve en 5 ou 6 questions. Un élève de CM2 risque de perdre à chaque fois. Faut-il un niveau « débutant » (une question au hasard parmi celles qui coupent) ?
- **Bilan de fin (précisé après la revue)** : une carte est passée « à tort » si elle était encore possible **au moment** où elle est passée à la trappe, avec les réponses reçues jusque-là. Une carte passée au hasard avant la question qui l'élimine compte donc comme une erreur. Le bilan rend toutes les réponses connues à ce moment, pas seulement la dernière, pour que l'écran puisse dire pourquoi la carte restait possible.
- **Pour le lot 3** (relevé par la revue) : le Zod de l'API devra borner la question aux 35 de la liste (D5) et le joueur à 0 ou 1. L'arbitre ne le vérifie pas : il fait confiance à son appelant.
