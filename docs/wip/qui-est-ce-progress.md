# Chantier « Qui est-ce ? » mathématique — journal

## Reprendre ici

_Mis à jour le 2026-12-19, phase 0 écrite, rien codé._

- **État** : phase 0 rédigée (ci-dessous), **aucune ligne de code**.
- **Prochaine action** : quand David aura répondu aux questions Q1 à Q8, réécrire les comportements validés, puis découper en lots.
- **En attente de David** : Q1 à Q8. Une question restée sans réponse n'est **pas** tranchée : la reposer.
- **Pièges** : l'ancienne branche `origin/claude/guess-who-math-game-hOQCl` (déc. 2025, 27 583 commits de retard) n'est **pas** à merger. On en reprend des idées et la logique maths, **ni ses migrations ni ses policies**, à cause du secret lisible par l'adversaire et de l'absence de frontière école.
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

## Comportements (à réécrire une fois Q1 à Q8 tranchées)

- **Nominal** : on choisit un pack, les deux joueurs reçoivent la même grille de 24 cartes avec chacun un secret différent. Ils jouent chacun leur tour : une question, une réponse, puis on rabat. On gagne en désignant la carte secrète de l'autre.
- **Limite** : il reste une seule carte. Une question ne coupe rien (« ton nombre est-il plus petit que 1 000 ? » dans un pack de 2 à 99). Une partie se reprend après rechargement de la page.
- **Erreur** : un adversaire se déconnecte (délai de grâce, puis abandon). Quelqu'un joue hors de son tour (refusé par le serveur). Un lien ouvert depuis une autre école est refusé, avec un message clair. Une réponse fausse (selon Q3).
