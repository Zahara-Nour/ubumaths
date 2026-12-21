# Chantier « Qui est-ce ? » mathématique — journal

## Reprendre ici

_Mis à jour le 2026-12-21, lot 7c en cours (branche `feat/qui-est-ce-courbes-duel`)._

- **État** : **Cache-cache** ; trois packs en solo et en duel. Lot 6 (D40 à D44) : les victoires rapportent la gidouille du jour (type `cache_cache`), mergé (#4355) ; migration `20261220112436_cache_cache_gidouilles.sql` **en prod** (vérifiée : contrainte `daily_game_rewards_game_type_check` accepte `cache_cache`). Le code attend le prochain `deploy:prod`. Lot 7a (courbes, D45 à D49) : logique mergée (#4372), 46 courbes, 30 profils. Lot 7b (solo des courbes) : mergé (#4380), attend le prochain `deploy:prod`.
- **Prochaine action** : 7c, le duel des courbes : codé et testé (voir « Lot 7c ») ; PR ouverte, puis `db:migrate` au merge.
- **En attente de David** : `deploy:prod` pour livrer les lots 6 et 7b ; correction d'une réponse fausse qui nomme sa propre figure (D34, assumé) ; « Partager » sur vrai téléphone. Écart : V332.
- **Pièges** :
  - noms internes inchangés : code `polonais-masque`, table `polonais_duels`, API `/api/games/polonais-masque`, canal `polonais:<id>` ; pages sous `/games/cache-cache` (`paths.ts`), anciennes adresses en 301 ;
  - pack en base `integers_2_99`, dans le code `entiers-2-99` ; un pack neuf en duel = `polonais_duels_pack_check` + `DB_PACKS` + `DUEL_PACK_IDS` ; un pack neuf = aussi sa ligne dans `PACK_BONUS` (`reward.ts`) ;
  - carte = valeur (2-99), rang dans `FRACTION_CARDS`, rang dans `FIGURE_CARDS` ; lettre d'une figure = place dans la grille (`figureLetter`) ; `CardFace` et `EndReport` ont besoin de `grid` pour la lettre ;
  - figures : 28 profils pour 24 cartes, une figure retouchée peut faire tomber le tirage ;
  - le canal `polonais:<id>` refuse quiconque n'est pas joueur ; eleve01 et eleve02 (base locale) : limite de 3 parties en cours.
- **Worktree / branche** : `../ubumaths-wt-qui-est-ce-courbes-duel`, `feat/qui-est-ce-courbes-duel`.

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

## Tranché avant le lot 2 (2026-12-19)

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

## Décisions du lot 2 (David, 2026-12-19)

- **D9 — Sans compte** : la page solo est jouable sans compte et n'enregistre rien en base. La partie est gardée dans le navigateur pour être reprise après un rechargement. L'enregistrement (parties solo d'un élève connecté, gidouilles) arrive avec le duel, au lot 3 ou après.
- **D10 — Où** : dans le **catalogue des jeux** seulement. Il n'y a pas de page de Patatovie à créer ; le rattachement se voit dans le décor et les textes.
- **D11 — Deux niveaux d'ordinateur** : « **Galopin** », le niveau par défaut, pose une question au hasard parmi celles qui coupent quelque chose. « **Czar** » coupe au plus près de la moitié : c'est le `computerMove` actuel.
- **Réglages du lot 1 confirmés** : pas de « premier » dans le pack 2-99 (il viendra dans un futur pack 5e-4e), et « multiple de » plutôt que « divisible par ».

## Lot 2 — plan

1. `computerMove` reçoit un niveau (`'galopin' | 'czar'`), avec ses tests d'abord. Le Galopin doit finir ses parties, plus lentement que le Czar.
2. La page `src/routes/(public)/games/polonais-masque/` : choix du niveau, puis la grille de 24 cartes (un clic passe une carte à la trappe ou l'en sort), la liste des questions (`MySelect`), la réponse oui ou non de l'élève aux questions de l'ordinateur, « Est-ce … ? », l'historique, et le bilan de fin (`wrongTraps`).
3. La partie est gardée dans `localStorage`. Une partie illisible est ignorée, et une neuve démarre.
4. Une entrée dans le catalogue des jeux et dans le plan du site.
5. Le rendu est vérifié à l'écran par la session (`pnpm voir`, téléphone et ordinateur). Revue par `code-reviewer` (Sonnet) et `accessibility-tester` sur la grille.

## Lot 2 — fait (2026-12-19)

- **Logique** : `computerMove` reçoit un niveau. Le Galopin pose une question au hasard parmi celles qui coupent ; sur 30 graines, il finit toujours, plus lentement que le Czar (test). `solo.ts` enchaîne les coups : l'élève est le joueur 0 et commence, l'ordinateur répond aussitôt, et il passe ses cartes à la trappe puis finit son tour dès que l'élève a répondu. `storage.ts` relit la sauvegarde par Zod. Il refuse alors les cartes hors 2-99, les questions hors de la liste, les vraies réponses fausses et tout couple tour/phase sans action possible. Une sauvegarde refusée ramène au choix de l'adversaire.
- **Écran** : `src/lib/components/game/polonais-masque/` (`PolonaisMasque`, `CardGrid`, `EndReport`). Un nombre touché passe à la trappe, et touché à nouveau il en sort (bouton bascule). L'ordinateur « réfléchit » 0,9 s. Un bouton permet d'abandonner. En fin de partie, la grille devient du texte : ★ marque le Polonais et ✗ les nombres passés trop tôt. Le bilan dit pourquoi chaque nombre restait possible, et liste les réponses fausses de l'élève.
- **Accessibilité (audit)** : une zone d'annonce ne lit que la phrase utile. Le focus va au titre du panneau quand le bouton touché disparaît. Il n'y a plus de texte rouge (contraste) : le rouge ne colore que les bordures. Point non repris : la bordure des cartes est peu contrastée (1,3:1), mais c'est le nombre écrit qui identifie la carte.
- **Vu à l'écran** : partie entière jouée par un script Playwright, sur téléphone (393 px) et sur ordinateur (1440 px), sans erreur de console. La reprise après rechargement retrouve la trappe.
- **Choix faits seul, à confirmer par David** :
  1. Après une réponse fausse de l'élève, la correction (« Tu as répondu oui, mais 7 n'est pas pair. Le Galopin rejoue. ») reste affichée jusqu'à sa réponse suivante, au-dessus de la nouvelle question de l'ordinateur. Sinon, elle disparaîtrait au bout de 0,9 s.
  2. Le bandeau dit « Il reste N nombres au Galopin » : l'élève voit où en est l'ordinateur.
  3. Une partie finie reste gardée : à la visite suivante, l'élève revoit le bilan, avec « Rejouer » et « Changer d'adversaire ».

## Lot 3 — phase 0 (2026-12-19, en attente de David)

Modèle suivi : la Bataille contre le Czar (ADR 0056, `20261213113628_czar_base.sql`). **Le serveur seul écrit et seul annonce** : l'élève n'écrit rien en base, il appelle l'API, qui fait jouer l'arbitre du lot 1.

### Ce que je propose (comportements)

- **Nominal** : Léa, connectée, ouvre le Polonais masqué et choisit « Défier un camarade ». Elle reçoit un lien (`/games/polonais-masque/duel/<identifiant>`) avec un bouton « Copier ». Tom, de la même école, ouvre le lien : il voit « Léa te défie » et accepte. Léa commence. Chaque coup passe par le serveur, et la page de l'autre bouge toute seule. À la fin, chacun voit les deux Polonais et **son** bilan (ses cartes passées trop tôt, ses réponses fausses).
- **Limite** : Léa ouvre son propre lien : « En attente d'un camarade ». Un deuxième camarade ouvre un lien déjà pris : « Cette partie a déjà deux joueurs ». Une invitation que personne n'accepte expire. Un élève sans école ne peut ni défier ni rejoindre. Le rechargement de la page retrouve la partie (elle est en base).
- **Erreur** : lien ouvert depuis une autre école → « Ce défi vient d'une autre école : tu ne peux pas le rejoindre. » Coup hors de son tour → refusé par le serveur. Question hors des 35 de la liste, joueur autre que 0 ou 1 → 400 (Zod). Deux coups simultanés → le second est refusé (numéro de version).

### Traduction de D8 en droits (tout est neuf : personne ne perd rien)

- `polonais_duels` (la partie : grille, tour, phase, questions et réponses, issue) : lue par ses **deux joueurs**, par le **prof** et par l'**admin**.
- `polonais_duel_players` (un joueur : son compte, sa trappe) : chaque joueur lit **sa seule ligne** ; prof et admin lisent tout.
- `polonais_duel_secrets` (les deux Polonais) : **personne** ne la lit, pas même le prof ; seul le serveur. L'API rend à chacun son Polonais, et les deux à la fin.
- Écritures : **aucune** par un client. Créer, rejoindre, poser, répondre, passer à la trappe, deviner, abandonner : API seulement.
- Prénom de l'adversaire : rendu par l'API, rien d'autre (ni nom, ni classe).
- Canal temps réel **fermé** `polonais:<id>` : recevoir = les deux joueurs ; diffuser = personne (le serveur seul). Il annonce « la partie a bougé » avec un numéro de version, rien d'autre ; la page relit alors la partie par l'API.

### Questions à David

- **L1 — Duel en direct ou à distance ?** (a) **En direct**, les deux en même temps (en classe, à la maison le soir). Si celui dont c'est le tour ne joue pas pendant 5 minutes, la partie est abandonnée et l'autre gagne. (b) **Par correspondance**, sur plusieurs jours, comme les échecs par courrier. Le délai est alors de 2 jours. Ma recommandation : (a). C'est ce que dit le comportement validé (« délai de grâce, puis abandon »), et c'est plus simple.
- **L2 — Combien de temps vit une invitation ?** Exemple : 1 heure, puis le lien dit « Ce défi a expiré ». Et combien de défis en même temps ? Je propose une invitation ouverte à la fois et au plus 3 parties en cours par élève.
- **L3 — Un code à dicter, en plus du lien ?** En classe, Tom peut taper « K7QP » au lieu de recevoir un lien (comme le code du Grand Prix). Sans code, il faut se passer le lien par le chat ou autrement.
- **L4 — Combien de temps garde-t-on les parties finies ?** Le prof doit les voir (D8), mais ce sont des données d'élèves mineurs. Exemple : 30 jours, puis effacées la nuit. Ou jusqu'à la fin de l'année scolaire.
- **L5 — Le prof voit-il les Polonais (les secrets) ?** Je propose **non** : il voit tout le reste (questions, réponses, issue), et les Polonais seulement une fois la partie finie, comme les élèves.
- **L6 — L'élève voit-il combien de cartes il reste à l'adversaire ?** En solo, le bandeau dit « Il reste N nombres au Galopin ». En duel, D8 dit que chacun ne voit que sa trappe. Je propose **non** : le compteur disparaît en duel.
- **L7 — Page du prof dès le lot 3 ?** D8 donne au prof le droit de lire. Je propose de poser seulement le droit (et ses tests) au lot 3, et de faire la page « Parties de mes élèves » dans un lot suivant.
- **L8 — Parties solo d'un élève connecté en base (D9) : au lot 3 ou plus tard ?** Je propose plus tard, avec les gidouilles (D7).

### Découpage proposé (comme le Czar)

- **Lot 3a — la base** : migration (trois tables, RLS, policy de réception du canal, rollback en commentaire), `pnpm db:types`, tests d'intégration RLS d'abord (rouges sans la migration). Revue `code-reviewer` + `security-auditor`. `db:migrate` au merge (additive).
- **Lot 3b — l'API et la page** : routes `src/routes/api/games/polonais-masque/duel/…` avec Zod, annonceur, page `(protected)/games/polonais-masque/duel/[id]`, rendu vérifié à deux comptes. Même revue.

## Décisions du lot 3 (David, 2026-12-19)

Toutes les recommandations de la phase 0 sont validées (« je valide ») :

- **D12 — En direct** : si celui dont c'est le tour ne joue pas pendant **5 minutes**, la partie est abandonnée et l'autre gagne. Le délai se vérifie quand quelqu'un relit la partie (pas de tâche de fond).
- **D13 — Invitations** : une invitation vit **1 heure** ; **une** invitation ouverte à la fois par élève ; au plus **3 parties en cours**.
- **D14 — Lien seul**, pas de code à dicter au lot 3.
- **D15 — Parties finies effacées au bout de 30 jours**, la nuit.
- **D16 — Le prof voit les Polonais seulement une fois la partie finie** ; la table des secrets n'a aucune policy.
- **D17 — Pas de compteur de l'adversaire en duel.**
- **D18 — Lot 3 : le droit de lecture du prof seulement** (testé) ; sa page « Parties de mes élèves » dans un lot suivant.
- **D19 — Parties solo en base : plus tard**, avec les gidouilles.
- **Découpage** : lot 3a (la base) puis lot 3b (API, canal, page).
- **Lot 2 confirmé** : correction affichée jusqu'à la réponse suivante, compteur « Il reste N nombres au Galopin » en solo, bilan revu à la visite suivante.

## Lot 3a — fait (2026-12-19)

- **Migration** `20261219143731_polonais_duel_base.sql` : `polonais_duels` (partie, `version`, invitation 1 h, `last_move_at`), `polonais_duel_players` (joueur et trappe), `polonais_duel_secrets` (service_role seul). RLS : un joueur lit sa partie et sa ligne ; prof et admin lisent tout sauf les Polonais. Aucune écriture client. Canal fermé `polonais:<id>`, reçu par les deux joueurs, émis par le serveur seul.
- **Garde** à l'arrivée d'un joueur : élève, même école, invitation ouverte avec son créateur, une invitation à la fois, 3 parties en cours pour l'élève et pour le créateur. L'arrivée du joueur 1 démarre la partie dans la même transaction. Élève, partie, place et école figés ensuite.
- **Fonctions** (service_role) : `polonais_duels_settle(ids)` (5 min sans coup : perd celui qui devait jouer) et `polonais_duels_purge()` (finies depuis 30 jours, invitations expirées).
- **Tests** : `tests/integration/polonais-duel-base.test.ts`, 25 verts, rouges sans la migration ; une mutation (départ différé, créateur non compté) rougit les 3 tests de la limite.
- **Revues** : `security-auditor` sans bloquant ; `code-reviewer` a trouvé la limite de 3 contournable (corrigé) et un test du perdant trop faible (6 cas tour × phase désormais).

### Pour le lot 3b (relevé par les revues)

- Appeler `polonais_duels_settle([id])` avant toute lecture ou tout coup, et recontrôler `last_move_at` et `version` dans le `where` du coup. Chaque coup remet `last_move_at` à maintenant ; la trappe, non (D12).
- L'API vérifie l'école **avant** de rendre quoi que ce soit (pas de prénom à un élève d'une autre école), avec le même message pour « absente » et « autre école ». Traduire `23505` (place prise) en « Cette partie a déjà deux joueurs ».
- Zod : question parmi les 35, joueur 0 ou 1, UUID. Jamais le Polonais de l'autre avant la fin : test d'API qui vérifie l'**absence** de la clé.
- Valider côté serveur la grille (24 cartes distinctes du pack) et les deux Polonais (distincts, dans la grille) : la base ne le vérifie pas.
- `Outcome.reason` de `referee.ts` ne connaît que `found` et `wrong_guess` : traiter `timeout` et `resigned` à part.
- Diffuser en `private: true`, un numéro de version seulement.
- Brancher `polonais_duels_purge()` sur l'effacement nocturne, avec son test, dans la PR de la première écriture.
- Élève sans consentement parental = lecture seule (`jeux-et-economie.md`) : l'API refuse de créer, rejoindre ou jouer.

## Lot 3b — phase 0 (2026-12-19, en attente de David)

Les droits sont posés au lot 3a, et D12 à D19 tranchent les règles. Il reste ce que voit l'élève et le découpage.

### Comportements proposés

- **Nominal** : Léa, connectée, ouvre le Polonais masqué. Sous le choix « Galopin / Czar », elle a un bouton « Défier un camarade ». Il crée l'invitation et l'amène sur `/games/polonais-masque/duel/<id>` : « En attente d'un camarade », lien et « Copier ». Tom (même école) ouvre le lien : « Léa te défie », « Accepter ». La partie démarre, Léa commence. Chaque coup passe par l'API. Le serveur annonce « version N » sur le canal fermé, et la page de l'autre relit la partie. Une réponse fausse est corrigée chez les deux (D3). À la fin, chacun voit les deux Polonais et **son** bilan.
- **Trappe** : chaque carte touchée est enregistrée par l'API. Ce n'est pas un coup : pas de `version`, pas d'annonce, `last_move_at` inchangé (D12).
- **Limite** : invitation expirée (1 h) → « Ce défi a expiré » et « Nouveau défi ». Une deuxième invitation ou une quatrième partie en cours est refusée avec un message (D13). Un élève sans école, un compte prof ou admin et un visiteur sans compte ne voient pas le bouton. Le visiteur lit « Connecte-toi pour défier un camarade ». Un rechargement retrouve la partie.
- **Erreur** : lien d'une autre école ou partie inconnue → le même message, sans prénom. Place prise (`23505`) → « Cette partie a déjà deux joueurs ». Coup hors tour ou version périmée → refusé, la page relit. Élève sans consentement parental → lecture seule : ni créer, ni rejoindre, ni jouer.
- **Abandon** : un bouton « Abandonner » donne la partie à l'autre (`resigned`). Après 5 min sans coup, celui qui devait jouer perd (`timeout`, D12).
- **Purge** : un nouveau cron Vercel nocturne `/api/cron/polonais-duels` appelle `polonais_duels_purge()` (D15), avec son test.

### Questions à David

- **M1 — Mes défis en cours** : sans liste, un élève qui ferme l'onglet perd l'accès à sa partie (il lui faut le lien). Je propose une petite liste « Tes défis en cours » sur la page du jeu, avec au plus 3 parties et l'invitation ouverte.
- **M2 — Les 5 minutes se voient-elles ?** Exemple : Léa attend que Tom joue. (a) Rien ne s'affiche, et au bout de 5 min la page de Léa dit « Tom n'a pas joué : tu gagnes ». (b) Un compte à rebours est affiché chez les deux à partir de 1 min restante (« Tom a encore 0:45 pour jouer »). Je recommande (b) : Tom ne perd pas sans avoir été prévenu. Dans les deux cas, la page de celui qui attend relit la partie toutes les 30 s, puisque le délai ne se vérifie qu'à la lecture.
- **M3 — Après la partie** : (a) « Nouveau défi », un nouveau lien à renvoyer ; (b) « Revanche », proposée au même camarade sans nouveau lien. Je recommande (a) au lot 3b, et (b) plus tard si les élèves la réclament.
- **M4 — Découpage** : le lot est gros (environ 8 routes, l'annonceur, le cron, la page). Je propose **3b**, l'API, l'annonceur et la purge, avec des tests d'API qui vérifient l'**absence** du Polonais de l'autre. Puis **3c**, la page de duel, le bouton et la liste, avec le rendu vérifié à deux comptes. Les deux passent par `code-reviewer` + `security-auditor`.

## Décisions du lot 3b (David, 2026-12-19)

Recommandations validées (« je valide ») :

- **D20 — Liste « Tes défis en cours »** sur la page du jeu (3 parties au plus, plus l'invitation ouverte).
- **D21 — Compte à rebours** chez les deux joueurs pendant la dernière minute ; la page de celui qui attend relit la partie toutes les 30 s.
- **D22 — Après la partie : « Nouveau défi »** (nouveau lien) ; la revanche plus tard.
- **D23 — Découpage** : 3b = API, annonceur, purge ; 3c = page, bouton, liste.

## Lot 3b — plan

- **Changement par rapport à la phase 0** : la purge n'a pas de cron Vercel à elle. Elle entre dans la purge de nuit existante `run_cleanup_all()` (pg_cron 2 h UTC), comme `purge_czar_battles()`. Il faut une migration qui ajoute l'étape, et personne ne gagne de lecture.
- `src/lib/server/polonais-masque/duel.ts` : créer (ou retrouver son invitation ouverte), lire (joueur, ou aperçu d'invitation pour un élève de la même école), rejoindre, jouer (`ask`, `answer`, `end_turn`, `guess`, `resign`, avec `version` attendue), trappe (l'ensemble des cartes, réconcilié par l'arbitre), la liste de mes défis. `polonais_duels_settle` passe avant toute lecture ou tout coup. Écritures conditionnées sur `version`.
- Routes `src/routes/api/games/polonais-masque/duel/` : `+server.ts` (GET liste, POST créer), `[id]/+server.ts` (GET), `[id]/join`, `[id]/move`, `[id]/trap`. Élève seulement, consentement exigé pour écrire.
- Annonceur : canal `polonais:<id>`, événement `moved`, `{ version }` seulement.
- Tests : `tests/integration/polonais-duel-serveur.test.ts` (parcours, refus, absence du Polonais de l'autre), test de la purge de nuit.

## Lot 3b — fait (2026-12-19)

- **Serveur** `src/lib/server/polonais-masque/duel.ts` (créer, lire, rejoindre, jouer, trappe, mes défis), annonceur `announce.ts` (`moved` `{ version }`), routes `src/routes/api/games/polonais-masque/duel/**`, Zod `src/lib/server/validation/polonais-masque.ts`.
- **Purge de nuit** : étape 6 de `run_cleanup_all()`, migration `20261219155650_polonais_effacement_nocturne.sql` (au lieu d'un cron Vercel). Personne ne gagne de lecture.
- **Tests** : `tests/integration/polonais-duel-serveur.test.ts`, 28 verts ; le test de purge est rouge sans la migration ; le test « écrit après les 5 minutes » est rouge sans la garde `last_move_at` (mutation). Zod : 6 verts.
- **Revues** : `code-reviewer` et `security-auditor`, rien de bloquant. Corrigé :
  - double envoi de « Rejoindre » ;
  - fins par la garde SQL désormais annoncées (le serveur constate les 5 min avant d'insérer) ;
  - dates jamais avant le dernier coup (écart d'horloge app/base) ;
  - question toujours canonique ;
  - plafond de 500 échanges à l'écriture ;
  - liste limitée aux parties ouvertes ;
  - message de limite en rejoignant ;
  - tests ajoutés : intrus, consentement retiré, réponse en retard, trappe datée, pas de réannonce, limite de 3.
- **Limite connue, non corrigée** : une trappe écrite pendant le coup final de l'autre peut s'enregistrer juste après la fin. Elle ne change que le bilan du joueur lui-même.

## Lot 3c — phase 0 (2026-12-19, en attente de David)

Le serveur est prêt (lot 3b). Ce lot ajoute ce que voit l'élève : le bouton, la liste, la page de duel. Il ne touche pas à la base.

### Comportements proposés

- **Nominal** : sur la page du jeu, sous « Galopin / Czar », Léa (élève connectée) voit « Défier un camarade ». Le bouton crée l'invitation et ouvre `/games/polonais-masque/duel/<id>`. La page affiche « En attente d'un camarade », le lien, « Copier » (et « Partager » sur téléphone), et l'heure de fin de l'invitation. Tom ouvre le lien : « Léa te défie », puis « Accepter ». Chez Léa, la page passe seule à la partie grâce au canal. Le jeu reprend l'écran du solo : même grille, même trappe, mêmes questions et même « Est-ce … ? ». Un bandeau dit « À toi de jouer » ou « Tom réfléchit… ». Une réponse fausse est corrigée chez les deux joueurs (D3).
- **Liste « Tes défis en cours » (D20)** : elle est sur la page du jeu, au-dessus du choix de l'adversaire, et seulement si elle n'est pas vide. Une ligne donne le prénom de l'autre (ou « invitation ouverte, encore 42 min »), puis « À toi de jouer » ou « Son tour », et un lien « Reprendre ».
- **Compte à rebours (D21)** : il apparaît chez les deux joueurs dans la dernière minute, par exemple « Il te reste 0:45 pour jouer » ou « Tom a encore 0:45 pour jouer ». La page de celui qui attend relit la partie toutes les 30 s.
- **Fin** : chacun voit les deux Polonais et son bilan, avec le même `EndReport` qu'en solo. La raison de la fin est écrite : « Tu as démasqué le Polonais de Tom », « Tom s'est trompé de Polonais : tu gagnes », « Tom n'a pas joué à temps : tu gagnes », « Tom a abandonné ». Puis viennent « Nouveau défi » (D22) et « Retour au jeu ».
- **Limite** : Léa ouvre son propre lien et voit sa page d'attente. Un rechargement retrouve la partie. Un visiteur lit « Connecte-toi pour défier un camarade » ; le lien du duel le mène à la connexion, puis le ramène au lien. Un prof ou un admin ne voit ni le bouton ni la liste.
- **Erreur** : le serveur renvoie un message clair (lien expiré, autre école, place prise, plus de 3 parties, consentement manquant). La page l'affiche tel quel, avec « Retour au jeu » ou « Nouveau défi » selon le cas. Pour une erreur 409 `stale`, la page relit la partie sans rien afficher. Si le canal est coupé, la relecture toutes les 30 s prend le relais.

### Questions à David

- **N1 — Consentement manquant** : un élève sans consentement parental voit-il le bouton ? (a) Le bouton est affiché, et un clic montre le message du serveur (« Consentement parental requis… »). (b) Le bouton est grisé, avec le message dessous, ce qui oblige la page à connaître le consentement dès le chargement. Ma recommandation : (b), pour que l'élève ne clique pas pour rien.
- **N2 — « Partager » sur téléphone** : sur téléphone, le bouton ouvre le menu de partage du téléphone (Messages, WhatsApp…), en plus de « Copier ». Ma recommandation : oui. Sur ordinateur, seul « Copier » reste.
- **N3 — Pendant le tour de l'autre** : l'élève peut passer des cartes à la trappe (la trappe se modifie à tout moment, lot 1), mais il ne peut pas poser de question. Ma recommandation : oui, comme en solo.

### Plan proposé

- `DuelBoard.svelte` (`src/lib/components/game/polonais-masque/`) reprend `CardGrid` et `EndReport`. La page `(protected)/games/polonais-masque/duel/[id]` porte l'attente, l'invitation, la partie et la fin. `DuelList.svelte` sert la liste. Le canal suit l'exemple de `czar-channel.ts`.
- Tests d'abord : tests de composant (bandeau, compte à rebours, texte de fin selon la raison, erreur `stale` relue sans alerte). Ensuite, une partie entière jouée par Playwright à **deux comptes**, sur téléphone et sur ordinateur.
- Revue : `code-reviewer` et `security-auditor` (D23), plus `accessibility-tester` sur la page de duel.

## Décisions du lot 3c (David, 2026-12-19)

Les recommandations sont validées (« je valide ») :

- **D24 — Consentement manquant** : le bouton « Défier un camarade » est grisé, avec le message dessous. La page connaît donc le consentement dès le chargement.
- **D25 — « Partager »** : sur téléphone, le menu de partage du téléphone (`navigator.share`) s'ajoute à « Copier ». Sur ordinateur, seul « Copier » reste.
- **D26 — Trappe pendant le tour de l'autre** : permise. Poser une question ne l'est pas.

## Lot 3c — fait (2026-12-19)

- **Écran** :
  - `DuelBoard.svelte` : invitation, attente avec le lien, partie, fin ;
  - `DuelChallenge.svelte` : « Défier un camarade », grisé par `aria-disabled` et relié à son message (D24) ;
  - `DuelList.svelte` : « Tes défis en cours » ;
  - la page `src/routes/(public)/games/polonais-masque/duel/[id]/` ;
  - les textes en fonctions pures, dans `duel-display.ts` ;
  - le canal `duel-channel.ts`.
- **Trouvé au rendu à deux comptes** : le canal ouvert sur l'invitation était refusé par la policy, et l'invité ne voyait jamais les coups de l'autre. Le canal s'ouvre désormais une fois l'élève joueur (test).
- **Revues** (`code-reviewer`, `security-auditor`, `accessibility-tester`), sans point bloquant. Corrigé, avec des tests rouges sur l'ancien code :
  - la trappe part en file, un envoi à la fois ; une relecture partie avant un toucher garde la trappe affichée ;
  - une vieille invitation ne revient pas après « Accepter » ;
  - un abandon refusé (409) est signalé ;
  - l'invitation expirée du créateur affiche « Ce défi a expiré » ;
  - l'horloge suit celle du serveur (en-tête `Date`) ;
  - la page refuse un compte non approuvé, comme l'API (tests du `load`) ;
  - accessibilité : le focus n'est plus repris à chaque relecture, il est géré pour l'abandon et les échecs ; le compte à rebours est lu à 60, 30 et 10 s ; la question et la correction sont annoncées ; les cibles « Reprendre » sont plus grandes.
- **Non repris** : la correction d'une réponse fausse reste affichée au-dessus de la question suivante, comme en solo (confirmé par David au lot 3).
- **Vu à l'écran** : partie entière jouée par Playwright, eleve01 sur téléphone et eleve02 sur ordinateur, sans erreur de console. On y voit le départ par le canal, la liste, la réponse fausse corrigée chez les deux, la trappe, la fin avec la raison et le bilan, et le bouton grisé sans consentement (délai de grâce d'eleve04 avancé puis remis). « Partager » n'est pas vu, faute de menu de partage dans le navigateur sans écran : ligne dans `verifications-manuelles.md`.
- **Écart V332** (registre) : la connexion par identifiant ignore `redirectTo`, donc un élève non connecté qui ouvre un lien de défi arrive sur son tableau de bord.

## Lot 4 — le pack des fractions : décisions (David, 2026-12-19)

David m'a laissé choisir le lot suivant (« choisis pour moi ») : le pack des fractions, parce qu'il apporte du contenu aux élèves, qu'il ne touche pas aux données et qu'il crée le mécanisme « plusieurs packs » que les packs suivants demanderont. Proposition et recommandations validées (« je valide ») :

- **D27 — Cartes** : 24 fractions simples, de dénominateur 2 à 10 et plus petites que 3 (1/2, 3/4, 5/3, 7/10, 6/2…). Jamais deux fractions de même valeur dans une grille (pas 1/2 et 2/4 ensemble).
- **D28 — Questions**, dans une liste : plus grande que 1/2, que 1, que 2 ; égale à un nombre entier ; entre 1 et 2 ; dénominateur 2, 3, 4, 5 ou 10 ; numérateur pair ; peut-on la simplifier. Niveau 6e, et CM2 pour la comparaison à 1. Les fractions s'affichent avec une barre horizontale.
- **D29 — En solo ET en duel** : chaque partie enregistrée porte son pack (colonne ajoutée, additive ; les parties existantes sont du pack 2-99). Une carte est rangée par son numéro dans la liste des cartes du pack. Aucun accès nouveau.
- Cas limites validés : « plus grande que 3 » n'est pas dans la liste (ne coupe rien) ; 4/2 est à la fois entier et simplifiable ; une réponse fausse à « peut-on simplifier 6/8 ? » est corrigée comme pour les entiers.

### Choix de réalisation (à signaler à David)

- « Entre 1 et 2 » est écrit « **Est-elle plus grande que 1 et plus petite que 2 ?** », pour qu'on ne se demande pas si 1 et 2 comptent.
- Le tirage refuse aussi deux cartes que **aucune** question ne départage (3/7 et 1/9 répondent pareil à tout) : on peut toujours finir par une question, jamais forcé de deviner à pile ou face.
- Pack 2-99 : une carte garde sa valeur pour numéro (rien ne change pour les parties existantes) ; pack fractions : numéro = rang dans la liste des fractions possibles.

### Découpage

- **4a — la logique** (sans écran ni base) : la notion de pack, le pack des fractions (cartes, questions, tirage), l'arbitre et l'ordinateur qui passent par le pack. Tests d'abord. `code-reviewer` (Sonnet).
- **4b — le solo** : choix du pack avant la partie, cartes en fractions à barre, sauvegarde du navigateur avec son pack. Rendu vérifié.
- **4c — le duel** : migration (colonne `pack`), API et Zod par pack, `DuelBoard` et « Défier un camarade » avec le choix du pack. Tests d'intégration, `code-reviewer` + `security-auditor`.

## Lots 4a et 4b — faits (2026-12-19)

- **Logique** (`src/lib/games/polonais-masque/`) : `pack-id.ts` et `packs.ts` (titre, `cardLabel`, `isPackCard`), `fractions.ts` (162 cartes, 12 questions, tirage). `GameState.pack` ; `newGame`, `drawGrid`, `questionFromKey`, `newSoloGame` prennent le pack, les entiers par défaut (le serveur de duel ne change pas avant 4c). L'ordinateur pose les questions du pack de la partie.
- **Écart à la proposition** : valeur **jusqu'à 3 compris** (et non « plus petite que 3 »), pour garder 6/2 et 9/3, cités en exemple à David.
- **Sauvegarde du navigateur** : une sauvegarde d'avant les packs est une partie des entiers ; cartes et questions hors du pack de la partie → sauvegarde ignorée.
- **Écran solo** : « Choisis tes cartes » au-dessus de « Choisis ton adversaire » ; `CardFace.svelte` montre une fraction avec sa barre (lue « 3/4 ») dans la grille, le Polonais, le rappel et le bilan. « Rejouer » garde le pack.
- **Vocabulaire gardé** : « Il reste 12 nombres », « le bon nombre »… valent pour les fractions (une fraction est un nombre) ; rien n'a été changé.
- **Revues** (`code-reviewer` ×2) : rien de bloquant. Deux assertions de `storage.test.ts` ne testaient pas la garde du pack : corrigées, rouges sans la garde. Le barré d'une fraction à la trappe, douté par la revue, est bien visible au rendu.
- **Vu à l'écran** (iPhone, Chromium, `localhost:5179`) : choix du pack, grille, question, trappe, question de l'ordinateur, fin perdue avec le bilan ; console sans erreur.

## Lot 4c — fait (2026-12-19, #4320 et #4322)

- **Constat** : la colonne `pack` existait depuis le lot 3a (`default 'integers_2_99'`, contrainte à une valeur). Migration `20261219183851_polonais_duel_pack_fractions.sql` : la contrainte accepte aussi `fractions`. Ni table, ni policy, ni fonction : aucun accès nouveau (D29).
- **Serveur** : `createDuel(actors, pack)` ; grille, questions, trappe et devinette relues et vérifiées avec le pack de la partie ; `pack` dans la vue, l'invitation et la liste. Route POST : corps `{ pack }` facultatif (Zod), vide = entiers.
- **Écran** : « Défier un camarade » prend le pack de « Choisis tes cartes » ; « Cartes : Les fractions » sur l'invitation et la page d'attente ; questions du pack, Polonais, « Est-ce … ? » et fin en fractions ; le pack dans « Tes défis en cours » ; « Nouveau défi » garde le pack.
- **Défaut trouvé par les tests** : la route bornait la clé de question à 20 caractères ; `frac_greater_than:1/2` en a 21. Borne à 30.
- **Défaut ancien corrigé au passage** : « · » collé au texte dans « Tes défis en cours » (Svelte rognait l'espace).
- **Tests** : intégration 60 verts (base + serveur), 6 rouges sans la migration ; Zod, logique et composants verts.
- **Revues** : `security-auditor` et `code-reviewer`, rien de bloquant. Repris : commentaire en double, assertion « pair » trop large.
- **Vu à l'écran** (Chromium) : partie de fractions entière, eleve01 sur iPhone, eleve02 sur ordinateur ; liste avec le pack ; console sans erreur.
- **Tranché par David (« je te suis »)** : une invitation déjà ouverte avec un autre pack est retrouvée, avec un message « Tu as déjà un défi ouvert, avec les nombres de 2 à 99. ». Fait dans la PR suivante (`feat/qui-est-ce-defi-deja-ouvert`) : `createDuel` rend le pack du défi ; `DuelChallenge` affiche le message si ce pack diffère du pack choisi. Rendu vu à l'écran.

## Lot 5 — le pack des figures : décisions (David, 2026-12-19)

David a dit « le suivant » : dans l'ordre de D6, les figures. Phase 0 proposée : cartes = figures planes (triangles, quadrilatères, pentagones, hexagones…) tirées d'un catalogue ; questions dans une liste ; tirage sans deux cartes inséparables ; réponses calculées depuis les sommets ; découpage 5a logique, 5b solo, 5c duel. Réponse de David aux quatre questions : « je suis tes recos ».

- **D30 — Figures codées** (F1) : petit carré pour un angle droit, traits pour les côtés égaux ; les parallèles ne sont pas codés, ils se voient. Pas de quadrillage.
- **D31 — « Est-ce un rectangle ? » et « Est-ce un losange ? »** (F2) gardées : un carré répond oui aux deux, la correction le dit.
- **D32 — Niveau CM2 et 6e** (F3).
- **D33 — Hors du lot 5** (F4) : le cercle, le centre de symétrie, les angles aigus et obtus.

### Tranché pour 5b (David, « je te suis », 2026-12-19)

- **D34 — Une lettre sur chaque carte** (A à X) : « Est-ce la figure K ? » ; le nom n'apparaît qu'aux corrections et au bilan.
- **D35 — « Plus de 4 côtés ? » gardée** ; « 5 côtés ? » / « 6 côtés ? » seulement si les grilles se ressemblent trop une fois vues à l'écran.

Question posée :

- **F5 — Désigner une figure** (« Est-ce … ? », annonce de fin) : le nom (« le carré ») est la façon la plus simple, mais la liste « Est-ce le trapèze isocèle ? » souffle les réponses, et deux cartes d'une grille peuvent porter le même nom (« quadrilatère »). Proposition : une lettre sur chaque carte (A à X), le nom n'apparaissant qu'aux corrections et au bilan (« ce carré est un rectangle »).

## Lot 5a — la logique (2026-12-19)

- **`figure-geometry.ts`** : propriétés calculées depuis les sommets (côtés, angles droits, côtés égaux, parallèles, axes de symétrie, rectangle, losange). Axes : une symétrie renverse l'ordre des sommets (i ↦ k − i), on essaie chaque k.
- **`figures.ts`** : 41 figures (nom + sommets, rien d'autre de déclaré), 11 questions (3 côtés, 4 côtés, plus de 4, angle droit, tous côtés égaux, deux côtés égaux, parallèles, un axe, plus d'un axe, rectangle, losange), corrections (« ce triangle a 3 côtés », « ce carré est un rectangle (4 angles droits) »), tirage sans deux cartes de même profil, grille dans l'ordre du catalogue.
- **Contrôle du catalogue** : un test vérifie que le NOM dit vrai sur les sommets (un « trapèze isocèle » a un axe, un « parallélogramme » n'a ni angle droit ni axe, un « carré » est rectangle et losange…), que les côtés ne se croisent pas, et qu'il y a au moins 28 profils. Essayé en abîmant le catalogue (trapèze non isocèle, carré tordu) : trois tests rouges.
- **Écart à la proposition** : pas de propriétés déclarées à comparer ; le nom tient lieu de déclaration (un seul endroit à tenir).
- **Limite** : 28 profils pour 24 cartes, les grilles se ressemblent (4 profils absents par partie). La variété vient des figures tournées ou allongées d'un même profil. Une question « 5 côtés ? » / « 6 côtés ? » en ajouterait, si les élèves s'en lassent.
- `questions.ts` sait répondre aux questions des figures ; le pack n'est pas encore dans `PACK_IDS` (5b).
- **Revue** (`code-reviewer`, Opus) : aucune erreur mathématique (axes justes sur tout le catalogue, ni comptés deux fois ni manqués). Corrigé : élision (« l'hexagone », « cet hexagone », « cet octogone ») ; angles droits rentrants (le coin à 270° d'une équerre) plus comptés, et la correction dit le nombre (« ce carré a 4 angles droits ») ; tests des figures non convexes (croix, T, équerres, maison). Laissé : la « flèche » reste un « quadrilatère » (même profil que le cerf-volant, jamais dans la même grille) ; l'hexagone à deux côtés égaux et parallèles est voulu (profil unique).
- **Mergé** : #4329 (2026-12-19).

## Lot 5b — le solo des figures (2026-12-19)

- **Packs** : `figures` dans `PACK_IDS` ; `DUEL_PACK_IDS` (entiers, fractions) borne le duel jusqu'au lot 5c : Zod de création et clés de questions du duel, `DB_PACKS`, `createDuel`. « Choisis tes cartes » → « Les figures » : « Défier un camarade » est remplacé par « Les figures ne se jouent pas encore contre un camarade, seulement contre l'ordinateur. »
- **Dessin codé (D30)** : `figure-drawing.ts` (SVG 100 × 100, figure agrandie sans déformation, y retourné) ; `sideMarks` dans `figure-geometry.ts` (1 trait pour la première famille de côtés égaux, 2 pour la suivante… ; un côté seul n'en a pas). Angles droits : `rightAngleVertices` (le coin rentrant d'une équerre n'est pas marqué). Un test vérifie sur tout le catalogue que les traits disent la même chose que les réponses « deux côtés égaux » / « tous égaux ».
- **Lettre (D34)** : `figureLetter(grid, card)` = place dans la grille ; `cardName` (« la figure K ») pendant la partie, `cardReveal` (« la figure K (le carré) ») en fin de partie. La lettre est sur sa propre ligne au-dessus du dessin (elle chevauchait les figures qui touchent le coin) ; en petit (« Ton Polonais », « ta figure : »), à côté.
- **Accords** : `PACK_WORDS` (nombre / figure, féminin) : « Il reste 12 figures », « une figure fausse et tu perds », « Ce n'était pas la bonne figure », « Une figure est passée à la trappe alors qu'elle pouvait… ».
- **Vu à l'écran** (iPhone 13, Chromium, `localhost:5177`) : choix du pack, grille de 24 figures, trappe, question de l'ordinateur, liste « Est-ce la figure A ? »…, fin perdue avec le nom, bilan ; console sans erreur. La croix (12 côtés) est chargée de marques mais lisible.
- **Tests** : 60 parties de figures jouées par deux ordinateurs finissent toutes par un Polonais trouvé ; écran (lettres A à X, SVG, pas de défi, nom et bilan en fin) ; Zod du duel refuse le pack et les questions des figures.
- **Non changé** : le chapô de la page (« parmi 24 nombres ») et sa description pour les moteurs de recherche parlent encore de nombres.
- **Revue** (`code-reviewer`, Sonnet) : aucun bloquant. Corrigé : `figureLetter` rend « ? » au lieu de lever une exception (une sauvegarde bricolée faisait planter l'écran) ; `createDuel` et l'invitation ouverte rendent un `DuelPackId`, et `DuelChallenge` le vérifie avec `isDuelPackId`. **Pour le lot 5c** : `DuelBoard` (liste « Est-ce … ? ») et `duel-display.ts` (fin) appellent `cardLabel`, qui donne le NOM d'une figure : passer à `cardName` / `cardReveal` (commentaire laissé aux deux endroits). Assumé : le dessin est muet pour un lecteur d'écran (« Figure K » seulement), car y lire le nom contredirait D34.

## Le nom du jeu change (David, 2026-12-20)

- **D36 — Nom : « Cache-cache »**, remplace le nom de D1. Raison (David) : mettre « les Polonais » en avant peut être vu comme méprisant, et « un Polonais » n'a aucun sens pour un nombre. Écartés : « À la trappe ! », « La Carte masquée », « Démasque-la ! », « Le Masque de Patatovie », « Le Palotin masqué », « L'Inconnue », « Le Suspect », « L'Enquête », « La Carte mystère ».
- **D37 — Vocabulaire** (validé par David) : la carte secrète est « **ta carte cachée** » / « sa carte cachée » ; « démasquer » devient « trouver » (fin de partie) et « deviner » (bouton « Deviner », « Ou devine-la… (une erreur et tu perds) ») ; « passer à la trappe » ne change pas. Chapô : « À Patatovie, une carte se cache parmi 24 : un nombre, une fraction ou une figure… ».
- **D38 — Adresse** : `/games/cache-cache` ; `/games/polonais-masque` et `/games/polonais-masque/duel/<id>` redirigent en 301 (liens de défi déjà envoyés compris). Code, tables (`polonais_duels`), API et canal `polonais:<id>` gardent leur nom.
- **D39 — Le reste du lore** (Shtam, `lore.ts`, Almanach, « Marché Polonais ») n'est pas touché : « Polonais » y désigne les sujets du royaume d'Ubu, comme dans la pièce.

## Renommage en Cache-cache — fait (2026-12-20)

- Pages déplacées sous `src/routes/(public)/games/cache-cache/` ; adresses dans `src/lib/games/polonais-masque/paths.ts` (`GAME_PATH`, `duelPath`) ; redirections par deux `+server.ts` sous l'ancienne adresse (identifiant du duel encodé), testées.
- Textes : solo, duel (`DuelBoard`, `duel-display.ts`), bilan, grille de fin (« la carte cachée »), catalogue des jeux, titres et descriptions pour les moteurs de recherche, plan du site, `CONTEXT.md`, docs système.
- **Revue** (`code-reviewer`, Sonnet) : aucun bloquant ; trois liens de la page du duel pointaient encore vers l'ancienne adresse (corrigés), la redirection garde les paramètres de l'adresse. **Pour le lot 5c** : `DuelBoard` et `duel-display.ts` écrivent « nombre(s) » en dur (« Passe à la trappe les nombres… », « Choisis le nombre à deviner », « Ce n'était pas le bon nombre ») : juste pour les entiers et les fractions, faux pour les figures → `PACK_WORDS`.
- Vu à l'écran (iPhone, Chromium) : l'ancienne adresse arrive sur `/games/cache-cache` ; en-tête, tour de jeu (« Deviner »), catalogue ; console sans erreur.

## Lot 5c — le duel des figures (2026-12-20)

- **Migration** `20261220075041_polonais_duel_pack_figures.sql` : la contrainte `polonais_duels_pack_check` accepte aussi `figures`. Ni table, ni policy, ni fonction : aucun accès nouveau (D29).
- **Code** : `figures` dans `DUEL_PACK_IDS` (= tous les packs) et `DB_PACKS` ; la phrase « … ne se jouent pas encore contre un camarade » est retirée (inaccessible). `DuelBoard` : « Est-ce la figure K ? » (`cardName`), carte cachée et « (ta figure : K) » dessinées en petit avec leur lettre, « nombre(s) » en dur → `PACK_WORDS` ; `EndReport` reçoit la grille. `duel-display.ts` : fin par `cardReveal` (« la figure K (le carré) »), « Ce n'était pas la bonne figure ».
- **Assumé (D34)** : la correction de MA réponse fausse nomme ma propre figure (« ce carré a 4 côtés »), comme en solo ; elle ne dit rien de la carte de l'autre. Test dans `duel-display.test.ts`.
- **Tests** : intégration 66 verts, les 4 de figures rouges sans la migration (contrainte) ; logique et Zod 135, composants 51 verts ; test « aucun nom de figure dans la page pendant la partie » ; le test du bilan est rouge sans `grid` sur `EndReport` (mutation).
- **Revues** : `security-auditor` et `code-reviewer`, rien de bloquant. Repris : tests du bilan de fin et de l'absence de nom, décision D34 écrite ci-dessus.
- **Vu à l'écran** (Chromium, `localhost:5179`) : duel de figures entier, eleve01 sur iPhone, eleve02 sur ordinateur : choix du pack, attente, invitation, question, réponse (« ta figure : R » dessinée), réponse fausse corrigée, trappe, abandon, fin nommée des deux côtés ; console sans erreur.

## Lot 6 — les gidouilles (D7), phase 0 (2026-12-20)

David a choisi « gidouilles ». Modèle : les Comptes de Mère Ubu (`20261219210445`, `src/lib/server/games/comptes.ts`) : type de jeu ajouté à la liste blanche de `credit_daily_game_reward` et aux contraintes de `daily_game_rewards` / `weekly_best_rewards`, versement par `record_game_reward` (client service), libellés du journal et du bonus de la semaine. Questions posées :

- **G1 — Quelles victoires rapportent ?** Reco : solo ET duel, une seule gidouille par jour pour Cache-cache (type `cache_cache`). Le solo se joue entièrement dans le navigateur : le serveur ne peut pas prouver la victoire (comme 2048 et Mathémo) ; le plafond limite la triche. Le duel, lui, est jugé par le serveur.
- **G2 — Victoire en duel par abandon ou par délai dépassé ?** Reco : rien. Seules « carte trouvée » et « l'autre s'est trompé en devinant » rapportent ; sinon un camarade offre la gidouille en abandonnant tout de suite.
- **G3 — Valeur d'une partie (bonus de la semaine)** : reco solo contre Galopin 1, solo contre le Czar 3, duel gagné 4 ; +1 pour les fractions et les figures. Au plus 5 (Comptes : 6, Démineur : 8).
- **G4 — Ce que voit l'élève** : reco comme les Comptes : en fin de partie gagnée « +1 gidouille », « Gidouille du jour déjà gagnée » ou, sans compte, « Connecte-toi pour gagner des gidouilles ».
- **G5 — Question d'accès** : reco : rien de neuf à lire. Pas de table neuve ; les parties solo ne sont toujours pas gardées (D19). Une victoire laisse les mêmes lignes que les autres jeux (journal des gidouilles de l'élève, lu par lui et son prof).

Réponse de David (2026-12-20) : « je valide » les cinq recos.

- **D40 — Victoires qui rapportent** : solo et duel, type de jeu `cache_cache`, une gidouille par jour.
- **D41 — Duel** : seules les fins `found` et `wrong_guess` rapportent au gagnant ; `resigned` et `timeout`, rien. Limite connue : un camarade peut encore se tromper exprès en devinant ; le plafond (1 par jour) borne le gain.
- **D42 — Valeur** : Galopin 1, Czar 3, duel 4 ; +1 fractions ou figures (au plus 5).
- **D43 — Fin de partie** : « +1 gidouille », « Gidouille du jour déjà gagnée », ou « Connecte-toi pour gagner des gidouilles ».
- **D44 — Accès** : rien de neuf à lire ; aucune table neuve.

## Lot 6 — les gidouilles (2026-12-20)

- **Base** : `20261220112436_cache_cache_gidouilles.sql`, copie des trois fonctions de `20261219210445` avec `cache_cache` en plus (liste blanche de `credit_daily_game_reward`, contraintes de `daily_game_rewards` / `weekly_best_rewards`, libellés du journal et du bonus de la semaine). Rien de neuf à lire (D44).
- **Code** : valeur `soloRewardValue` / `duelRewardValue`, `duelEndRewards`, `rewardText` (`src/lib/games/polonais-masque/reward.ts`) ; versement `creditCacheCacheWin`, relecture `duelRewardOf` (`src/lib/server/polonais-masque/reward.ts`) ; route `POST /api/games/polonais-masque/solo/win` (élève, consentement, Zod `{ pack, level }`, 5 par minute) ; duel : `creditDuelWinner` dans `playMove`, au seul coup qui finit la partie, gagnant relu avec son consentement ; `DuelEnd.reward` pour le gagnant. Écran : `PolonaisMasque` reçoit `player`, envoie la victoire au moment où elle arrive (jamais à la relecture d'une sauvegarde), « Réessayer » en cas de panne ; `DuelBoard` dit la gidouille.
- **Tests** : intégration 8 (rouges sans la migration : 5 sur 7 avant l'ajout du test de consentement), duel 41, Comptes ; logique et Zod 142, composants 59.
- **Revues** : `code-reviewer` et `security-auditor`, rien de bloquant. Repris : débit du solo de 20 à 5 par minute (une ligne de `daily_game_rewards` par envoi) ; consentement du gagnant relu en duel (devinette fausse : le gagnant n'est pas celui qui joue). Assumé : une partie rechargée pendant l'envoi ne renvoie rien (la gidouille peut se perdre une fois) ; « Réessayer » après une réponse perdue peut dire « déjà gagnée » alors qu'elle vient d'être versée.
- **Vu à l'écran** (Chromium, `localhost:5177`, base locale) : eleve01 gagne contre le Czar → « +1 gidouille : ta première victoire du jour à Cache-cache. » ; un visiteur → « Connecte-toi pour gagner des gidouilles. » ; console sans erreur. Duel : composant testé, pas de partie entière jouée à l'écran.

## Lot 7 — le pack des courbes, phase 0 (proposée, 2026-12-20)

David a dit « oui » à la suite dans l'ordre de D6 : les courbes. Rien de codé avant sa réponse aux questions C1 à C5.

**Ce qui ne change pas** (comme les figures) : 24 cartes tirées d'un catalogue, sans deux cartes de même profil (mêmes réponses à toutes les questions) ; questions dans une liste ; réponses **calculées** depuis la formule, rien de déclaré à la main ; une lettre par carte (D34) ; un test qui vérifie que le nom dit vrai et qu'il y a au moins 28 profils.

**Découpage** : 7a logique (catalogue, questions, corrections, tirage) · 7b solo (dessin, pack dans `PACK_IDS`, `PACK_BONUS`) · 7c duel (migration additive de `polonais_duels_pack_check`, `DB_PACKS`, `DUEL_PACK_IDS`). Question d'accès de 7c : personne ne lit rien de neuf, la contrainte accepte seulement une valeur de pack de plus.

### C1. Pour quel niveau ?

Proposition : **2de** (fonctions de référence, variations, signe, programme « Fonctions »), jouable en 1re. Exemple de partie : la courbe de x² − 2, celle de 1/x, une droite qui descend…

### C2. Qu'y a-t-il sur une carte ?

Proposition : **la courbe seule**, dans un repère fixe de −4 à 4 sur les deux axes, avec un quadrillage léger (il faut lire les coordonnées). La **formule** n'apparaît qu'aux corrections et au bilan (« la courbe K (y = x² − 2) »), comme le nom des figures. Montrer la formule pendant la partie ferait un autre jeu (calcul plutôt que lecture graphique).

Catalogue (~40 courbes, coefficients simples pour que tout se lise sur le quadrillage) : droites (montantes, descendantes, horizontales, par l'origine ou non), carré et ses déplacements (x² − 2, −x² + 3, (x − 1)², …), inverse (1/x, −1/x, 1/x + 1), racine carrée, cube, valeur absolue (|x|, |x − 1| − 2, …).

### C3. Quelles questions ?

Proposition (11, chacune se voit sur le dessin) :

1. Est-ce une droite ?
2. Monte-t-elle tout le temps (de gauche à droite) ?
3. Descend-elle tout le temps ?
4. Descend-elle puis remonte-t-elle ? (un point le plus bas)
5. Monte-t-elle puis redescend-elle ? (un point le plus haut)
6. Passe-t-elle par l'origine ?
7. Coupe-t-elle l'axe des abscisses ?
8. Est-elle toujours au-dessus de l'axe des abscisses (ou dessus) ?
9. Coupe-t-elle l'axe des ordonnées au-dessus de l'origine ?
10. Est-elle symétrique par rapport à l'axe des ordonnées ?
11. Est-elle d'un seul morceau ? (non pour 1/x)

Exemple de correction : « cette courbe (y = x² − 2) descend puis remonte : son point le plus bas est (0 ; −2) ».

### C4. Des questions avec un nombre à choisir ?

Comme « divisible par … » pour les entiers : « Passe-t-elle par le point (1 ; … ) ? » ou « L'image de 2 est-elle positive ? ». Proposition : **pas au lot 7** ; les 11 questions suffisent à séparer 28 profils (à vérifier en 7a), on les ajoute si les parties sont trop longues.

### C5. Hors du lot 7

Proposition : les mots « paire » / « impaire » (1re ; la question 10 le dit avec des mots de 2de), exponentielle, sinus et cosinus, logarithme, asymptotes, nombre dérivé. Un pack « courbes de 1re/Terminale » pourra venir plus tard.

### Tranché (David, 2026-12-20 : « je valide, mais pour Q3 le vocabulaire mathématique : croissante, décroissante, positive… »)

- **D45 — Niveau 2de** (C1), jouable en 1re.
- **D46 — La courbe seule sur la carte** (C2), repère −4 à 4 avec quadrillage ; la formule aux corrections et au bilan seulement.
- **D47 — Questions en vocabulaire mathématique** (C3), sur [−4 ; 4] :
  1. La fonction est-elle affine ?
  2. Est-elle croissante ?
  3. Est-elle décroissante ?
  4. Est-elle décroissante puis croissante ?
  5. Est-elle croissante puis décroissante ?
  6. A-t-on f(0) = 0 ?
  7. La fonction s'annule-t-elle ?
  8. Est-elle positive ?
  9. f(0) est-il strictement positif ?
  10. Sa courbe est-elle symétrique par rapport à l'axe des ordonnées ? (« paire » est de 1re, D49)
  11. Est-elle définie sur tout [−4 ; 4] ?

  Croissante / décroissante = sur tout son ensemble de définition dans la fenêtre : 1/x n'est **pas** décroissante (elle l'est sur chaque intervalle, la correction le dit : « décroissante sur [−4 ; 0[ et sur ]0 ; 4], mais pas sur [−4 ; 0[ ∪ ]0 ; 4] »). Une fonction constante n'est ni croissante ni décroissante au sens strict ? À trancher en 7a par le plus simple pour un élève de 2de : constante → « ni croissante, ni décroissante » n'est pas la définition du programme (croissante au sens large) ; proposer à David si le cas pose question.

- **D48 — Pas de question à nombre choisi** (C4) au lot 7.
- **D49 — Hors du lot 7** (C5) : paire/impaire, exp, sin, cos, ln, asymptotes, nombre dérivé.

## Lot 7a — la logique des courbes (2026-12-20)

- **`curves.ts`** : une fonction = sa famille et ses coefficients (affine, carré, inverse, racine, cube, valeur absolue ; `a(x − h)² + k`…). Propriétés calculées **exactement** depuis les coefficients ; 46 courbes, **30 profils** ; 11 questions (D47) ; formule écrite à la française (« 0,5x² − 2 », « −|x − 2| − 1 », moins typographique) ; corrections avec un **exemple chiffré** (« f n’est pas positive : f(0) = −4 », « f(−1) = 1 et f(1) = 3 », pour 1/x « −1 < 1 et f(−1) < f(1) »).
- **Contrôle du catalogue** : le test retrace chaque courbe point par point (8 001 points) et compare au calcul exact ; zéros et f(0) sur les demi-unités, sommet dans la fenêtre, f(0) entre −4 et 4.
- **Pas de fonction constante** (test) : croissante et décroissante au sens large, la question est pour David avant d'en ajouter une.
- `questions.ts` sait répondre aux questions des courbes ; le pack n'est pas encore dans `PACK_IDS` (7b).
- **Revue** (`code-reviewer`, Opus) : les 48 cartes justes au sens du code, mais deux énoncés trompaient l'élève. Corrigé :
  - « croissante / décroissante / positive **sur [−4 ; 4]** » était faux pour √x (pas définie sur [−4 ; 0[) : questions sans intervalle, **comme D47 les écrit** ; la fenêtre sera dite une fois à l'écran (7b) ;
  - « s'annule-t-elle ? » disait non pour 0,5x + 3, qui s'annule en −6 : les deux droites 0,5x ± 3 retirées ; **règle** : une carte répond pareil sur [−4 ; 4] et sur tout son ensemble de définition (test sur [−20 ; 20], rouge si on remet 0,5x + 3) ; « f ne s'annule jamais » ;
  - sens de variation d'un carré au sommet hors fenêtre inversé (aucune carte touchée) : corrigé et testé ; gardes du catalogue (trou de l'inverse et début de la racine dans [−3 ; 3]) ;
  - le tracé compte maintenant les zéros (pas seulement « au moins un ») ; pour 1/x, le contre-exemple ne vient qu'à « décroissante ? ».
  - Laissé : « f(3) ≠ 1 » plutôt que « f(3) = √7 » pour √(x + 4).

### Tranché (David, 2026-12-21 : « je te suis »)

- **D50 — Pas de fonction constante au catalogue** : au sens large du programme, une constante est croissante ET décroissante ; l'élève répondrait « non » et perdrait sur une subtilité, alors que le jeu n'en a pas besoin (30 profils pour 24 cartes). Le test « pas de fonction constante » reste.

## Lot 7b — les courbes en solo (2026-12-21)

- **Pack** `courbes` dans `PACK_IDS` (pas dans `DUEL_PACK_IDS` : 7c) ; titre « Les courbes » ; `PACK_WORDS` « courbe », féminin ; `PACK_BONUS` +1 comme les fractions et les figures (Galopin 2, Czar 4).
- **Lettre** : `cardLetter(pack, grid, card)` dans `packs.ts`, commune aux figures et aux courbes (`LETTERED_PACKS`) ; « la courbe K » pendant la partie, « la courbe K (y = x² − 4) » à la fin (`cardLabel` = « y = … »).
- **Dessin** (`curve-drawing.ts`) : la fenêtre [−4 ; 4]² remplit le carré du SVG (qui coupe ce qui sort) ; 321 points depuis `evaluateCurve` (le même calcul que l'arbitre), tracé coupé là où f n'est pas définie ou |f| > 8 (inverse : deux morceaux) ; quadrillage d'unité 1, axes plus marqués.
- **Fenêtre dite une fois** : `PACKS.courbes.note`, « Chaque courbe est tracée pour x de −4 à 4, dans un quadrillage d'unité 1. », sous le panneau du tour.
- **Page** : titre et description « … et les courbes », « du CM2 à la 2de ».
- **Tests** : tracé (chaque point sur la courbe, morceaux de l'inverse, début de la racine, quadrillage), packs (lettre, mots, grilles, deux ordinateurs finissent 30 parties de courbes aux deux niveaux), gidouilles ; composant : 24 « Courbe A » à « Courbe X » tracées, phrase de la fenêtre une fois, pas de défi ; fin de partie nommée avec la formule.
- **Revue** (`code-reviewer`, Sonnet) : rien de bloquant ; repris un commentaire périmé et le quadrillage calculé une fois (`<script module>`).
- **Vu à l'écran** (Chromium, `localhost:5176`, script Playwright : choix des courbes, Galopin, une carte à la trappe) : ordi et iPhone 390 px, courbes lisibles, console sans erreur.

## Lot 7c — le duel des courbes (2026-12-21)

- **Migration** `20261221080554_polonais_duel_pack_courbes.sql` : la contrainte `polonais_duels_pack_check` accepte aussi `courbes`. Ni table, ni policy, ni fonction : aucun accès nouveau (question tranchée au découpage).
- **Code** : `courbes` dans `DUEL_PACK_IDS` (= tous les packs) et `DB_PACKS` ; borne Zod des cartes avec `CURVE_CARDS`. L'affichage du duel était déjà générique depuis 7b (`cardName`, `cardReveal`, `PACK_WORDS`) : « Est-ce la courbe K ? », « la courbe K (y = …) » à la fin. Ajout : la phrase de la fenêtre (`PACKS[pack].note`) sous le panneau du tour du duel, comme en solo.
- **Tests** : packs, Zod (création, 11 questions, trappe), `PolonaisMasque` (« Défier un camarade » offert pour les courbes), `DuelBoard` (24 tracés, fenêtre dite une fois, aucune formule pendant la partie, lettres dans « Est-ce … ? », ma courbe petite et lettrée, fin avec la formule), intégration (rangée `courbes`, partie entière, questions croisées refusées, carte hors grille refusée).- **Preuve rouge** : intégration 44 verts ; sans la migration, les 4 tests des courbes rouges.
- **Revues** : `security-auditor` (contrainte en prod vérifiée en lecture seule, rollback exact) et `code-reviewer` : rien de bloquant. Gardé : le test de borne de trappe des courbes, redondant (sous la borne des fractions), comme celui des figures.
- **Vu à l'écran** (Chromium, `localhost:5176`, script Playwright) : eleve01 sur iPhone, eleve02 sur ordinateur : choix des courbes, défi, invitation « Cartes : Les courbes », question « Est-elle croissante ? » (ma courbe petite et lettrée), réponse, abandon, « Sa carte cachée était la courbe M (y = √x) » ; fenêtre dite une fois ; console sans erreur.
