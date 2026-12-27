---
rubrique: claude
couvre:
  - src/lib/class-game/rules.ts
  - src/lib/descente/combat-templates.ts
  - src/lib/server/games/comptes.ts
  - src/routes/api/games/comptes/+server.ts
verifie: 2026-12-20
---

# Ajouter un défi au site

Un **défi** est une petite énigme mathématique de 1 à 5 minutes : grille à rayer, labyrinthe,
construction, portes à conditions. Cette page dit comment un défi neuf devient une question de
série, puis un jeu de récréation, **dans l'ordre et avec les pièges**. Elle est tirée du premier
essai, **Les Comptes de Mère Ubu** (bloc ` ```rayer `, décembre 2026 :
[journal archivé](../archive/wip/comptes-mere-ubu-progress.md), bloc puis chaîne). Les Épures d'Achras l'ont suivie
([journal archivé](../archive/wip/epures-achras-progress.md)), puis les Péages d'Empoche-les-Bains
([pistes](../wip/jeux-mathematiques-idees.md)).

## En clair

### Ce que ça fait

Cette doc est la marche à suivre pour **ajouter un défi au site**, de l'idée jusqu'au jeu. Un
défi passe par quatre étapes, chacune dans sa PR : le bloc (la question elle-même), les
modèles qui le mettent dans des séries, son retrait des jeux de classe, puis sa version
« récréation » dans la page Jeux. Entre deux étapes, David met en prod.

Exemple : les Comptes de Mère Ubu. Une grille de nombres, et l'élève raye des nombres pour que
chaque ligne et chaque colonne tombe sur son total. Le prof la met d'abord dans une série, où
elle compte comme du travail. Ensuite seulement, elle est devenue un jeu dans Jeux, avec une
campagne, un défi du jour et un classement de l'école, où elle rapporte des gidouilles.

<!-- capture: /games/comptes format=telephone -->

![La page des Comptes de Mère Ubu sur téléphone, sans compte : la consigne, les boutons « Campagne » et « Compte du jour », l’invitation à se connecter pour gagner des gidouilles, puis les registres de la campagne, le premier ouvert et les suivants grisés](images/nouveau-defi-comptes.webp)

### Comment s'en servir

**David** :

- choisit le défi suivant, d'après les pistes ;
- répond aux questions de phase 0 de chaque étape, en particulier les **cinq questions de la
  récréation** (compte comme du travail ? sans compte ? campagne ? défi du jour ? gains ?) ;
- relit les modèles dans `/dev/modeles` et met en prod entre les étapes.

**Claude** :

- suit les étapes dans l'ordre, sans en sauter, et repose les cinq questions à chaque défi :
  les réponses des Comptes ne valent pas d'office pour le suivant ;
- mesure avant d'écrire (combien de grilles tirées ont une seule solution) et regarde la
  grille sur un petit téléphone ;
- ajoute le nouveau bloc à la liste des défis écartés des jeux de classe, avec un test ;
- fait rejuger chaque victoire par le serveur, et demande les deux revues (code et sécurité)
  pour la récréation.

### Les décisions et pourquoi

- **Une question d'abord, un jeu ensuite** (David, 2026-12-19) : dans une série, le défi est
  corrigé par le serveur et compte pour la maîtrise et les révisions. En récréation aussi depuis le
  2026-12-23 ([ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)) : chaque
  grille vérifiée par un élève connecté, juste ou fausse, est une réponse.
- **Ni dans les jeux de classe ni dans la Descente** : 1 à 5 minutes, c'est trop long pour
  leur rythme.
- **Pas d'aide pendant qu'on cherche, dans la question** : un total qui s'allume quand la ligne
  tombe juste ferait le calcul à la place de l'élève, qui gagnerait en essayant au hasard.
- **Le décor (Mère Ubu…) seulement en récréation** : l'énoncé d'une question n'est jamais
  déguisé.
- **Une grille à une seule solution, tirée d'une graine** : chaque élève a la sienne, le
  corrigé est sûr, et le serveur peut refaire la même grille pour vérifier une victoire. Un
  score simplement envoyé par la page pourrait être inventé.
- **Classement au nombre de réussites du mois**, jamais au temps ni aux jours d'affilée, et
  limité à l'école de l'élève.

### Ce qu'on pourrait améliorer

- **Trois défis sont passés par toute la chaîne** ; un seul, les Péages, touche le lycée, et seulement la 2de.
- **L'avancement de la campagne reste dans le navigateur** : un élève averti peut viser le
  dernier registre sans jouer les autres. Le gain est borné (1 par jour, 6 par semaine), et
  David a accepté cette limite ; il faudra la lui reposer si un défi rapporte plus.

---

## La règle de départ (David, 2026-12-19)

- **Un défi = un bloc de question.** C'est d'abord une question que le prof met dans une série :
  corrigée par le serveur, elle **compte comme du travail** (maîtrise, révisions, Mathoux,
  pansées).
- **Ni dans les jeux de classe, ni dans la Descente** : trop long pour leur rythme.
- **Ensuite** seulement, il est repris en **récréation** dans « Jeux », où il rapporte des gidouilles ;
  ses grilles comptent aussi comme des réponses (ADR 0060).
- Le décor (Mère Ubu, Achras…) ne va **que** dans la récréation : l'énoncé d'une question n'est
  jamais déguisé. Un nom n'entre au Compendium que quand son jeu de récréation est lancé.

## La chaîne en un coup d'œil

| Étape                       | PR         | Ce qu'elle livre                                      | Pour les Comptes |
| --------------------------- | ---------- | ----------------------------------------------------- | ---------------- |
| 1. Le bloc                  | une        | tirage, juge, écran, corrigé, PDF, catalogue, éditeur | #4304            |
| 2. Les modèles              | une, + une | modèles en brouillon, puis rangement (nœud, tags)     | #4309, #4319     |
| 3. Jeux de classe, Descente | une        | le bloc ajouté à la liste des défis                   | #4333            |
| 4. La récréation            | une        | page du jeu, gains, classement, migration             | #4338            |

Entre les étapes, des **mises en prod par David** (`pnpm deploy:prod`) : les modèles ne se
publient qu'une fois le bloc en prod, et le jeu ne s'ouvre qu'une fois sa page livrée.

## Étape 1 : le bloc

**Phase 0** (validée par David avant tout code). Les questions qui ont compté pour `rayer` :

- **Le nom du bloc** : le geste de l'élève, court (` ```rayer `), et un libellé pour le catalogue
  du prof (« Grille à rayer »).
- **Les nombres ou objets du départ**, collés aux points du programme visés (entiers, relatifs en
  5e, décimaux à un chiffre en 6e) ; le reste « plus tard, quand un point le demandera ».
- **L'aide pendant qu'on cherche.** Le jeu d'origine allume un total quand sa ligne tombe juste.
  Dans une question : **non**, sinon l'appli calcule à la place de l'élève et il gagne en essayant
  au hasard. Cette aide peut revenir en récréation.
- **Le découpage** : bloc, puis modèles, puis récréation avec sa propre phase 0.

**Le bloc tire lui-même sa grille, d'une graine**, et ne garde qu'une grille à **solution unique**.
C'est ce qui sert tout le reste : chaque élève a sa grille, le corrigé est sûr, et le serveur peut
**retirer la même grille et rejuger** une victoire de récréation.

**Pièges vus avec `rayer`.**

- **Mesurer avant d'écrire** combien de grilles tirées ont une seule solution, par taille et par
  sorte de nombres. Avec 1 à 9, plus de 9 sur 10 ; avec −3 à 3 en 6 × 6, 1 sur 7. D'où les
  bornes du bloc (au moins 5 nombres possibles, 300 tirages au plus).
- **Les cas qui cassent l'unicité** : rayer un 0 ne change rien (deux solutions), donc jamais
  de 0.
- **Le téléphone d'abord** : `pnpm voir <page> --petit` (iPhone SE) sur la grille la plus large
  que le bloc accepte, et mesurer sa largeur. Seuils repris du labyrinthe (cases d'au moins 34 px).
- **Regarder ce qu'on dessine** : un trait horizontal sur une case rayée se lisait comme un signe
  moins (−9 rayé lu 9). Trait en diagonale, à l'écran et au PDF.
- **Tous les réglages, pas seulement ceux des modèles** (vu avec `traverser`) : un réglage accepté à
  l'écriture ne doit jamais échouer chez un élève. Mesurer la réussite d'un tirage pour chaque
  combinaison, refuser celles où presque rien ne convient, avec un message qui dit quoi changer.
- **Une règle difficile à dire en mots** (David n'avait pas compris la question sur l'aide pendant la
  recherche) : une petite maquette jouable la règle en un message.
- **Le défi reste hors des jeux de classe** : ajouter son genre à `CHALLENGE_KINDS`
  (`src/lib/class-game/rules.ts`) dans la PR du bloc.
- **Le voir dans une vraie carte avant qu'un modèle existe** : un modèle inventé dans
  `/dev/carte-question` (`modeles-inventes/`), remplacé par un vrai à l'étape 2.
- Le chemin d'un bloc neuf, fichier par fichier :
  [ubumark.md § Comment étendre](../systeme/ubumark.md#comment-étendre--nouveau-bloc-spécial).
  Le labyrinthe est le patron le plus proche d'un défi.

**Revue** : `code-reviewer` en `model: opus` (juge des réponses). Pour `rayer`, une force brute
(3 000 grilles comparées au compteur de solutions) a servi de preuve.

## Étape 2 : les modèles

Démarche commune : [couvrir-un-niveau.md](couvrir-un-niveau.md). Ce qui est propre à un défi :

- **Un modèle = un palier de difficulté** ; ses variations sont des grilles de même difficulté et
  de formes différentes. Pour `rayer` : petite et grande grille par sorte de nombres, 6 modèles.
- **Relevé des points en prod** (lecture seule) : un défi colle rarement à un point exact.
  Sommes d'entiers en 6e : aucun point, et le nœud prévu était **archivé** ; David a choisi la
  notion seule, sans tag. Vérifier qu'un nœud n'est pas archivé avant de le viser.
- **Énoncé nu** (« Raye des nombres pour que chaque ligne et chaque colonne donne son total. »),
  coup de pouce qui ne donne jamais la réponse, corrigé en deux ou trois étapes de méthode ; le
  bloc ajoute la grille résolue.
- **`testSpecs` à graine fixée** : la réponse juste et des réponses fausses se calculent avec
  `scripts/questions/labyrinthe-chemins.ts` (à étendre au nouveau bloc).
- **Garde de complexité des réponses** (`answer-complexity-corpus`) : elle mesurait l'attendu
  d'une grille (JSON de 214 caractères), que l'élève n'écrit jamais. Un bloc à geste en est
  exclu, comme `motif` ; y penser **avant** la CI.
- **Montrer d'abord un échantillon de grilles tirées au hasard** (vu avec `traverser`) : il a fait ajouter deux
  règles au tirage (un contrôle sur le bon chemin, aucun nombre au-delà de 200 ailleurs). Changer le tirage n'est
  sans danger que tant qu'aucun modèle n'emploie le bloc en prod ; refaire alors la mesure de **tous** les réglages.
- Un tirage changé change les réponses des `testSpecs` : ne créer les brouillons en prod qu'une fois ce tirage en prod.
- **Durée** du modèle : la vraie (2 à 5 min). C'est ce qui le range parmi les défis.
- Les modèles restent **brouillons** tant que le bloc n'est pas en prod ; relecture de David dans
  `/dev/modeles`, puis publication.

**Écrire une épure** (figure à compléter avec `gestes:`), pièges vus sur les 14 modèles des Épures :

- ne pas nommer un trait `e` (nombre d'Euler) ; nommer la droite de la figure `BC`, pas `d` : les messages du juge
  la citent ;
- un point caché ne sert pas de départ, et tout point dont la solution se sert doit être dans la fenêtre ;
- centre d'un cercle à retrouver : `c = cercle_circonscrit(A, B, D)`, jamais un centre O caché (« déjà dans la
  figure »), et des coordonnées non rondes pour ce centre, sinon il se devine à l'œil ;
- `gestes:` est la longueur de la solution de l'auteur, pas toujours un minimum prouvé : ne pas écrire « la plus
  courte connue » (la tangente à centre donné, budget 4, se fait en 3).

## Étape 3 : jeux de classe et Descente

- **Bataille contre le Czar, Grand Prix** : leur tirage commun (`drawGameQuestions`,
  `src/lib/server/class-game/questions.ts`) ne lit ni la durée ni le bloc. Il écarte toute
  question qui a une case d'un bloc de **`CHALLENGE_KINDS`** (`src/lib/class-game/rules.ts`).
  **Un nouveau défi s'ajoute à cette liste**, avec un test. Une série de défis seuls donne au
  prof un refus nommé (« Cette série n'a que des défis… »).
- Un modèle qui **montre** le bloc sans geste (30 à 60 s) n'est pas écarté, comme voulu.
- **Descente** : rien à coder. Son combat prend une **liste blanche** de blocs
  (`ALLOWED_FENCES`, `src/lib/descente/combat-templates.ts`) : tout bloc nouveau en est exclu
  d'office. À vérifier seulement (une ligne au journal).
- **Épures d'Achras** : une épure est une figure à compléter à budget (`gestes:`), sans
  `construire`, donc absente de `CHALLENGE_KINDS`. `challengeKindsOf` l'écarte par sa case
  (`construction.epure`, posé par le générateur) ; une figure à compléter **sans** budget reste
  dans les jeux de classe (David, 2026-12-22).

## Étape 4 : la récréation

**Le relevé d'abord** : catalogue (`src/routes/(public)/games/+page.svelte`), gidouilles
(`record_game_reward` → `credit_daily_game_reward`), classements (`game_leaderboard`, classements
de l'école). Le chemin pour un jeu qui rapporte :
[jeux-et-economie.md § Comment étendre](../systeme/jeux-et-economie.md#comment-étendre).

**Les cinq questions posées à David** (ses réponses pour les Comptes, à reposer pour chaque
défi) :

1. Compte comme du travail ? **Oui, partout** (ADR 0060, qui remplace le « non » du 2026-12-19) : à ne
   plus reposer. Le serveur enregistre chaque grille vérifiée, juste ou fausse, sur le modèle de même
   sorte (`recordStudentAttempt`, lieu `recreation`, réservé au serveur ; table grille → modèle :
   `src/lib/server/games/comptes-modele.ts`).
2. Jouable sans compte ? **Oui** ; gains et classement réservés à l'élève connecté.
3. Campagne : une suite fixe de grilles de plus en plus dures, **avancement dans le navigateur**
   (aucune donnée de plus en base ; sur un autre appareil, on repart du début).
4. Défi du jour : la même grille pour toute l'école, tirée de la date (Paris) ; classement de
   l'école au **nombre de réussites du mois**, jamais au temps ni aux séries de jours.
5. Gains : le type du jeu dans la liste blanche, **victoire rejugée par le serveur**.

**La phase 0** dit ensuite le nominal, les limites (sans compte, sans consentement parental,
prof ou parent connecté, deux réussites le même jour, défi d'hier validé après minuit), les
erreurs (grille fausse → enregistrée, rien versé ; envoi forgé → 400 ; serveur en panne), la **question d'accès** et la ligne
du Compendium.

**Ce qui rend la victoire vérifiable.** Le navigateur envoie de quoi refaire la grille (numéro du
registre, graine ou date) et le geste de l'élève ; le serveur retire la grille et la passe au
**même juge que le bloc**. Pas de score déclaré, contrairement à 2048 ou Mathémo.

**Base de données.**

- Question d'accès avant le SQL. Pour les Comptes : un élève lit le prénom et le nombre de
  réussites du mois des élèves de **son école**, et ses propres lignes ; personne d'une autre
  école. Le classement ne rend que rang, prénom, nombre et `is_me`.
- Table écrite **par le serveur seul** ; ajoutée à l'export RGPD (`GET /api/account/export`).
- Toute fonction `SECURITY DEFINER` neuve appelable par un élève va dans
  `tests/integration/fixtures/fonctions-definer-verifiees.ts`, sinon la garde casse.
- Revues : `code-reviewer` **et** `security-auditor`, sans exception.

**Pièges vus avec les Épures** (2026-12-23) :

- **Le contenu vient des modèles publiés** : la page et le serveur lisent la base (client anonyme) et tirent chaque
  figure d'une variation et d'une graine fixe. La base locale n'a pas ces modèles : le test à l'écran les pose, puis les retire.
- **Jamais `isCorrect: false`** au composant d'une figure à compléter dans un jeu : il dessinerait le corrigé.
- **`pnpm test:verifs <sujet>` dans un worktree du même nom joue toute la suite** (le filtre porte sur le chemin
  complet) : écrire `'verifs/<fichier>\.spec'`.

**Pièges vus avec les Péages** (2026-12-27) :

- **Choisir les graines de la campagne en regardant les grilles** : un petit script note 100 graines par place, puis on
  lit les meilleures. Écartées à l'œil : celles qui finissent sur des zéros, ou où un contrôle ne peut rien bloquer.
- **Deux niveaux dans un jeu** : deux campagnes et deux grilles du jour, un seul classement (la table garde le jour, pas
  la grille).
- **Afficher une aide pour apprendre** : les premières grilles la montrent, mais ne comptent alors ni comme réponse ni pour
  les gidouilles, et le serveur les refuse.

**Pièges vus avec les Comptes.**

- **Course sur la gidouille du jour** : 12 appels simultanés versaient 12 gidouilles (défaut
  ancien, touchait aussi 2048, Mathémo, Démineur, énigmes). Corrigé par un verrou dans
  `credit_daily_game_reward`. Une course ne se prouve qu'avec **plusieurs connexions Postgres
  simultanées** (`tests/integration/comptes-mere-ubu.test.ts`), pas avec des appels en série.
- **Réponse comptée deux fois** : « Réessayer » la gidouille renvoie la grille ; le champ `renvoi` dit
  que la réponse est déjà enregistrée, même passé minuit, quand le défi est devenu celui d'hier. Les
  envois partent l'un après l'autre, pour garder l'ordre.
- **Classement envoyé puis caché** : sans consentement parental valide, le chargement de la page ne lit
  rien (`hasValidConsent` dans `+page.server.ts`) ; le masquer à l'écran ne suffit pas.
- **Focus perdu au clavier** : « Vérifier » disparaît après une réussite ; donner le focus au message.
- **Route sans limite de débit** : en mettre une (20 par minute).
- **Messages de la page** : n'afficher « réussi » qu'après la réponse du serveur ; dire quand la
  gidouille n'a pas été enregistrée ; dire quand le défi est celui d'hier.
- **Limite acceptée par David** : avec l'avancement dans le navigateur, le serveur ne sait pas
  quels registres l'élève a ouverts. Un élève averti peut viser le dernier registre (meilleur
  bonus de semaine) sans jouer la campagne. Gain borné (1 par jour, 6 par semaine), gardé tel
  quel ; à reposer à David si un défi suivant rapporte plus.

**Fin** : rendu vu à l'écran (iPhone, élève local : faux puis juste, gidouille, défi du jour,
classement), `jeux-et-economie.md` mis à jour, puis `db:migrate` (additive, avec l'accord de David
sur la question d'accès), et la mise en prod quand David la demande.
