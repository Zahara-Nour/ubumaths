# Chantier `comptes-mere-ubu` : grille de nombres à rayer (outil n° 126)

Né de [jeux-mathematiques-idees.md](../../wip/jeux-mathematiques-idees.md) (piste 1, « Les Comptes de Mère
Ubu », inspirée de Sumplete : s'inspirer de la mécanique, ne rien copier). Ligne n° 126 de
[outils-manquants.md](../../wip/outils-manquants.md).

> **Clos le 2026-12-19** : bloc ` ```rayer ` (#4304), 6 modèles (#4309), rangement (#4319), publiés.
> Le durable est dans `docs/systeme/ubumark.md` (grille à rayer).
>
> **Rouvert puis clos le 2026-12-20** : la chaîne entière (jeux de classe #4333, Descente,
> récréation #4338, en prod en v0.162.0) ; voir la [suite](#suite--lessai-de-toute-la-chaîne-rouvert-le-2026-12-19-clos-le-2026-12-20).
> Le durable : `docs/pratiques/nouveau-defi.md`, `docs/systeme/jeux-et-economie.md`,
> `docs/systeme/bataille-czar.md`, `docs/systeme/grand-prix.md`, `docs/systeme/descente.md`.

## Reprendre ici

_Mis à jour le 2026-12-19 : les 6 modèles sont publiés en prod._

- **État** : découpage validé fait (PR 1 bloc #4304, PR 2 modèles #4309, rangement #4319) ; 6 modèles
  **publiés** (relu en base) ; validés par David dans la conversation (aucun verdict en base) ·
  **Prochaine action** : clôture si David la confirme (journal versé en archive, renvois du code
  et de `docs/systeme/ubumark.md` mis à jour par PR, ligne 126 de `outils-manquants.md` en « Livré »)
  · **En attente de David** : go de clôture ; le jeu de récréation reste « plus tard, avec sa
  propre phase 0 » (`jeux-mathematiques-idees.md`) · **Worktree / branche** : aucun.

## PR 3 : rangement (2026-12-19)

- Bloc ` ```rayer ` en prod depuis 0.160.0 ; David a lancé `create-questions --publier` : 6 brouillons.
- Le nœud prévu pour les entiers, « Entiers : addition et soustraction > somme », est **archivé**
  depuis le 2026-10-10 (le « vide » du relevé). Décision de David : la **notion seule**
  « Nombres et calculs > Entiers : addition et soustraction », sans tag. `lot-rayer.py` suivi.
- `security-auditor` : aucun finding bloquant. #4319 mergée ; `db:migrate` (seule migration en
  attente) ; vérifié en prod : 6 brouillons, nœuds et tags attendus.
- Relecture : « je valide » de David (conversation, aucun verdict en base) ; `publier-lot.ts`
  simulé vert, lancé par David : 6/6 publiés, statut relu en base.

## Décisions de David (2026-12-19)

- **Un défi = un bloc de question** (option B de la note des jeux) : le défi est d'abord un type de
  question, que le prof met dans une série ; la réponse compte comme du travail (maîtrise,
  révisions, Mathoux, pansées), et le défi sert tel quel dans la Bataille contre le Czar, le Grand
  Prix et la Descente. Il est repris **ensuite** en récréation dans « Jeux ».
- **Collège d'abord**, et ce bloc comme **premier essai** de toute la chaîne.
- **Compendium** : rien n'y entre tant que le jeu de récréation n'est pas lancé.

## Phase 0 : le bloc

Besoin : une grille de nombres ; au bout de chaque ligne et sous chaque colonne, un total.
L'élève **raye** des nombres jusqu'à ce que chaque ligne et chaque colonne tombe juste. Le
calcul mental se fait en cherchant (« si je raye le 7, la ligne fait 6, mais la colonne ne tombe
plus juste »).

````text
Raye des nombres pour que chaque ligne et chaque colonne donne son total.

```rayer
grille: 4 x 4
nombres: relatifs de -9 à 9
rayer: oui
```
````

Le bloc **tire lui-même** la grille et les cases à rayer (une graine par question : chaque élève a
sa grille), calcule les totaux, et **vérifie qu'il n'y a qu'une seule façon de rayer** ; sinon il
retire. L'énoncé n'est jamais déguisé : le décor de Mère Ubu n'ira que dans le jeu de récréation.

**Cas normal.**

- L'élève touche une case : elle est barrée (nombre grisé, trait en travers). La retoucher la
  remet. Rien ne change dans les totaux pendant qu'il cherche (voir Q3).
- Juste si chaque ligne et chaque colonne, sans ses cases barrées, donne son total. Comme la
  solution est unique, c'est la grille attendue.
- Faux : les lignes et colonnes qui ne tombent pas juste sont marquées en rouge (comme la grille
  yohaku), et le corrigé montre la bonne grille, avec, pour chaque ligne, le calcul
  (« −3 + 5 + 4 = 6 »).
- Fiche PDF : la grille et ses totaux, l'élève barre au crayon ; le corrigé imprimé barre les
  bonnes cases. `solution: oui` : la grille déjà barrée, pour un cours.

**Limites.**

- Grille de 3 × 3 à 6 × 6 (carrée ou non). Sur téléphone, 6 colonnes et la colonne des totaux
  doivent tenir (cases d'au moins 34 px, comme le labyrinthe ; à vérifier avec `pnpm voir --petit`).
- Entre un quart et la moitié des cases à rayer ; chaque ligne et chaque colonne garde au moins
  une case (jamais un total vide) ; une ligne peut n'avoir rien à rayer.
- Tirage refait (avec une borne d'essais) tant que la solution n'est pas unique. Aucun total ne
  doit trahir la réponse (exemple : un total égal à la somme de toute la ligne dit « ne raye
  rien », c'est permis mais pas pour toutes les lignes).

**Erreurs d'auteur** (message dans l'éditeur, comme les autres blocs) : grille hors bornes,
`nombres:` inconnu ou bornes à l'envers, `rayer:` dans un item de liste ou une case à choix.

## Questions (validées le 2026-12-19 : recos suivies)

- **Q1 — Le nom du bloc.** Reco : ` ```rayer ` (le geste de l'élève, court), « Grille à rayer »
  dans le catalogue du prof. Autre choix : ` ```comptes `.
- **Q2 — Les nombres du départ.** Reco : **entiers** (de 1 à 9, ou bornes au choix), **relatifs**
  (5e, en lien avec les séries des relatifs en cours), **décimaux à un chiffre après la virgule**
  (6e). Plus tard, quand un point le demandera : fractions, et des **produits** au lieu de sommes
  (tables de multiplication).
- **Q3 — Voir ses totaux pendant qu'on cherche ?** Dans le jeu d'origine, un total s'allume quand
  sa ligne tombe juste. Reco : **non** dans la question, sinon l'appli fait le calcul à la place de
  l'élève et il gagne en essayant au hasard. À rouvrir pour le jeu de récréation, peut-être comme
  coup de pouce payé en gidouilles.
- **Q4 — Le découpage.** Reco :
  - **PR 1** : le bloc (tirage, solution unique, juge, écran, corrigé, PDF, catalogue, éditeur
    riche), comme le labyrinthe ;
  - **PR 2** : les modèles (5e relatifs ; 6e entiers et décimaux), avec relecture dans
    `/dev/modeles` ;
  - **plus tard, avec sa propre phase 0** : le jeu « Les Comptes de Mère Ubu » dans « Jeux »
    (campagne, « Compte du jour » commun à l'école, gidouille du jour, classement). Il touche aux
    gidouilles et aux classements, donc à la base : question d'accès et revue de sécurité à ce
    moment-là.

## PR 1 : le bloc

- Tests d'abord (rouges faute de module), puis verts : 12 moteur, 16 parseur et juge, 5 PDF
  (compilation réelle), 14 génération, 4 éditeur riche, 1 série, 9 écran.
- Code : `types/rayer.ts`, `utils/rayer-moteur.ts` (nombres, `compterSolutions`, `tirerGrille`),
  `parser/rayer-parser.ts` (`avecGrainesRayer`), `utils/rayer-answer.ts` (juge sur les totaux,
  `calculDeLigne`), `generators/rayer-typst.ts`, `Rayer.svelte` / `RayerGrille.svelte` /
  `RayerCorrige.svelte`, branchés là où le labyrinthe l'est ; catalogue `block-catalog/rayer.ts`.
- Mesuré avant d'écrire : avec 1 à 9 ou −9 à 9, plus de 9 grilles sur 10 n'ont qu'une solution, même
  en 6 × 6 ; avec −3 à 3 en 6 × 6, 1 sur 7. D'où : au moins 5 nombres possibles, 300 tirages au
  plus (720 grilles de toutes tailles et sortes testées : toutes uniques).
- Choix faits en route (dans le cadre de la phase 0) : jamais de 0 (rayer un 0 ne change rien :
  deux solutions) ; décimaux jamais entiers ; une ligne toute rayée compte pour l'unicité si son
  total est 0 ; seuils de largeur du labyrinthe, colonne des totaux comprise ; PDF du corrigé de
  série = la grille barrée seule (sans les calculs) ; « Tout remettre » à l'écran.
- Vu à l'écran (`pnpm voir /aide-ecriture/blocs/rayer --petit`, iPhone SE) : grilles les plus
  larges acceptées mesurées (6 × 6 d'entiers de 10 à 99 : 261 px ; relatifs 6 × 6 : 251 px ;
  4 colonnes de décimaux : 236 px ; carte : 273 px). **Défaut vu et corrigé** : le trait
  horizontal d'une case rayée se confondait avec le signe moins (−9 rayé lu 9) → trait en
  diagonale, à l'écran et au PDF (PDF regardé). État faux (totaux rouges, message) et corrigé
  (grille juste, calculs) photographiés.
- Revue `code-reviewer` (Opus) : aucun bloquant ; force brute (3 000 grilles contre
  `compterSolutions`, 0 écart ; 1 660 grilles tirées, toutes à solution unique, 0 échec de tirage).
  Corrigé : le nom accessible d'une grille dessinée dit ses cases rayées, « Ta grille » ne remplace
  plus la description.

## PR 2 : les modèles — phase 0 (validée le 2026-12-19 : « je valide », recos suivies)

**Relevé (prod, lecture seule).**

| Point | Libellé                                                                                                     | Modèles                | Sous-notion du point                              |
| ----- | ----------------------------------------------------------------------------------------------------------- | ---------------------- | ------------------------------------------------- |
| 5-019 | Additionner plusieurs nombres décimaux relatifs                                                             | 4 (niveaux 1, 1, 1, 2) | Relatifs : calculs > sommes                       |
| 6-114 | Additionner des nombres décimaux                                                                            | 9 (niveaux 1 à 5)      | Décimaux : calculs > addition                     |
| —     | aucun point de 6e pour les sommes d'entiers (répertoire additif : CM1-035, CM2-035, sous-notion « tables ») |                        | Entiers : addition et soustraction > somme (vide) |

Bornes : 5-019, décimaux relatifs, « règle établie d'abord sur des entiers » (accompagnement) :
des relatifs entiers y entrent ; 6-114 sans borne propre. Le bloc ne tire que des relatifs
**entiers** et des décimaux à **un** chiffre après la virgule : tout reste dans les bornes.
5-023 (enchaîner additions et soustractions) écarté : la grille ne fait que des sommes.

**Le lot : 6 modèles, deux paliers par sorte de nombres.** Un modèle = un palier de difficulté ;
ses variations = des grilles de même difficulté et de formes différentes (tirées au hasard).
Énoncé de chaque variation : « Raye des nombres pour que chaque ligne et chaque colonne donne son
total. » puis le bloc avec `rayer: oui`. Chaque élève a sa grille (graine par question).

| Modèle                             | Niveau(x) | Sous-notion · point                                | Niveau | Variations                  | Durée |
| ---------------------------------- | --------- | -------------------------------------------------- | ------ | --------------------------- | ----- |
| Grille à rayer : entiers (petite)  | 6e        | Entiers : addition et soustraction > somme · aucun | 1      | 3 × 3, 4 × 3, 3 × 4 ; 1 à 9 | 2 min |
| Grille à rayer : entiers (grande)  | 6e        | idem · aucun                                       | 2      | 4 × 4, 5 × 4, 5 × 5 ; 1 à 9 | 4 min |
| Grille à rayer : décimaux (petite) | 6e        | Décimaux : calculs > addition · 6-114              | 6      | 3 × 3, 4 × 3 ; 0,1 à 5      | 3 min |
| Grille à rayer : décimaux (grande) | 6e        | idem · 6-114                                       | 7      | 4 × 4 ; 0,1 à 9,9           | 5 min |
| Grille à rayer : relatifs (petite) | 5e        | Relatifs : calculs > sommes · 5-019                | 3      | 3 × 3, 4 × 3 ; −5 à 5       | 3 min |
| Grille à rayer : relatifs (grande) | 5e        | idem · 5-019                                       | 4      | 4 × 4, 5 × 5 ; −9 à 9       | 5 min |

- **Réponse** : la grille rayée (geste du bloc) ; pas de case, donc pas d'« erreurs prévues » de
  case. **Coup de pouce** par variation, jamais la réponse (entiers : « Commence par la ligne où
  il y a le moins à rayer : compare la somme de toute la ligne à son total. » ; relatifs : « Rayer
  un nombre négatif fait monter le total de la ligne. »). **Corrigé** : deux ou trois étapes
  (méthode : comparer somme de la ligne et total, l'écart = ce qu'il faut rayer ; puis contrôle
  par les colonnes) ; le bloc ajoute la grille rayée et le calcul de chaque ligne.
- `testSpecs` : réponses justes et fausses sur grille de graine fixée, comme les labyrinthes.
- **Prod** : le bloc n'est pas encore en prod → les modèles restent en **brouillon** jusqu'au
  `deploy:prod` (David), puis relecture dans `/dev/modeles`, puis publication.
- **Question d'accès** (migration nœud + tag) : personne ne gagne de lecture ; la migration range
  6 modèles et pose 4 tags, sans toucher aux règles d'accès.

**Questions.**

- **Q5 — Entiers sans point.** Aucun point de 6e ne parle de sommes d'entiers. Reco : ranger les
  deux modèles d'entiers sous « Entiers : addition et soustraction > somme », **sans point** (comme
  le labyrinthe du chiffre d'un rang). Autre choix : les ouvrir aussi au CM2 (niveaux CM2 et 6e),
  toujours sans point (CM2-035 parle de deux nombres de 0 à 10 : pas notre geste).
- **Q6 — Les paliers.** Reco : deux par sorte (petite et grande grille), 6 modèles. Autre choix :
  un seul modèle par sorte, toutes tailles en variations (3 modèles, difficulté inégale d'une
  question à l'autre).
- **Q7 — Décimaux.** Reco : 0,1 à 5 pour la petite grille (calcul mental à portée), 0,1 à 9,9
  pour la grande (4 colonnes au plus sur téléphone avec des totaux comme 31,4). D'accord ?
- **Q8 — Niveaux.** Reco : à la suite des niveaux déjà pris par point (6-114 : 6 et 7 ;
  5-019 : 3 et 4 ; entiers : 1 et 2). D'accord ?

## PR 2 : écriture

- Décisions : Q5 entiers en 6e seulement, sans point ; Q6 deux paliers par sorte (6 modèles) ;
  Q7 décimaux 0,1 à 5 puis 0,1 à 9,9 ; Q8 niveaux 1-2 (entiers), 6-7 (6-114), 3-4 (5-019).
- Script `docs/wip/questions/lot-rayer.py` → `scripts/questions/rayer-modeles/` (champ
  `rangement` déjà posé). Specs : juste, puis deux grilles à une case oubliée ; réponses calculées
  à graine fixe par `scripts/questions/labyrinthe-chemins.ts`, étendu aux grilles à rayer.
- `create-questions` en simulation : 6 verts (39 specs). Créés en base **locale** depuis une
  copie (ids locaux hors du dépôt), joués dans l'aperçu admin (iPhone SE, WebKit et Chromium) :
  grilles 5 × 5 de relatifs et 4 × 4 de décimaux tiennent ; juste → « Juste » ; une case oubliée
  → « Faux », ligne et colonne en rouge, grille juste et calculs ligne par ligne.

## Historique

- 2026-12-19 : #4309 mergée (PR 2, les 6 modèles en fichiers). CI d'abord rouge : la garde de
  complexité (`answer-complexity-corpus`) mesurait l'attendu d'une grille à rayer (JSON de la
  grille, 214 caractères), jamais écrit par l'élève → non mesuré, comme le motif.

- 2026-12-19 : #4304 mergée (PR 1, le bloc).
- 2026-12-19 : chantier ouvert ; phase 0 écrite puis validée (Q1 `rayer`, Q2 entiers, relatifs,
  décimaux à un chiffre, Q3 pas de totaux en direct, Q4 PR 1 bloc, PR 2 modèles, jeu plus tard).

## Suite : l'essai de toute la chaîne (rouvert le 2026-12-19, clos le 2026-12-20)

Rouvert après la première clôture (#4324) : David rappelle que ce défi est **le premier essai de
toute la chaîne** (un défi = un bloc de question) et la référence des suivants. Quatre étapes :
jeux de classe (#4333), Descente (doc seule), récréation `/games/comptes` (#4338, migration
`20261219210445`), page de référence
[nouveau-defi.md](../../pratiques/nouveau-defi.md). Livré en prod en v0.162.0 le 2026-12-20.

### Les étapes (David, 2026-12-19 : « oui »)

1. **Jeux de classe** (Bataille contre le Czar, Grand Prix) : le défi y passe-t-il, et à quel
   rythme ? Remarque de David : leurs séries sont faites de questions pas trop longues à réussir,
   un défi risque de l'être. À relever avant toute proposition.
2. **Descente** (pas encore ouverte) : vérifier que le bloc y passerait.
3. **Récréation** : le jeu « Les Comptes de Mère Ubu » dans « Jeux » (campagne, « Compte du
   jour », gidouille du jour, classement), avec sa phase 0 ; base touchée → question d'accès,
   `security-auditor`.
4. **Référence** : une page `docs/pratiques/` tirée de l'essai (faire passer un défi par toute la
   chaîne, pièges compris), que suivront les Épures et les Péages.

### Étape 1 : jeux de classe

**Relevé (2026-12-19).** Czar et Grand Prix tirent par `drawGameQuestions`
(`src/lib/server/class-game/questions.ts:162`) : n'écarte que cartes de cours, cases Python et
gestes dont l'énoncé livre la réponse (`gestureAnswerLeaks`). **Ni durée ni type de bloc** : le
`delay` de la série n'y est pas lu ; pas de minuteur par question (sablier global du Czar 5/8/12
min ; pause 3 s). `rayer` et `labyrinthe` y passent donc.

**Choix proposés à David** : 1 écarter les défis d'après le bloc (reco) ; 2 d'après la durée du
modèle ; 3 garder les défis courts ; 4 rien (au prof). **David : « je suis tes recos » → 1.**

**Phase 0 (validée par David le 2026-12-19, « oui », blocs de défi = `rayer`, `labyrinthe`,
`tortue`, `motif`, `robot` d'après les durées des modèles publiés : 1 à 5 min).** Le tirage commun écarte toute question qui contient un
bloc de défi (liste unique, à compléter par chaque nouveau défi). Nominal : série mixte → jeu
lancé, défis jamais tirés. Limite : série de défis seuls → refus « Cette série n'a que des défis
(grille à rayer…), trop longs pour un jeu de classe : choisis une autre série » (au lieu de « pas
de question à corriger »). Inchangé : séries ordinaires, évaluations, révisions, Mathoux. Question :
blocs de défi = `rayer`, `labyrinthe` (reco) ; `yohaku`, `robot`, `echiquier`, `motif`, `tortue`
restent (peuvent être courts).

**Écriture.** `CHALLENGE_KINDS` (`src/lib/class-game/rules.ts`) ; `drawGameQuestions` rend
`{ questions, skippedChallenges }` ; `noQuestionMessage` (refus nommé) pour le Czar et le Grand
Prix ; docs `bataille-czar.md`, `grand-prix.md`. Sonde sur les 4 575 modèles publiés : tous les
modèles à geste de défi détectés (rayer 6/6, tortue 11/11, motif 3/3, labyrinthe 3/4, robot 5/7) ;
les 3 non détectés montrent le bloc sans geste (30 à 60 s) et restent, comme voulu.
`code-reviewer` : un finding retenu (défi + carte de cours → le message disait « que des
défis ») : corrigé (`skippedOthers`, test). Suite possible (non faite) : griser la carte du jeu côté prof pour un panier de défis seuls
(`classGameDisabledReason`), comme pour les cartes de cours.

### Étape 2 : Descente

**Relevé (2026-12-19).** Le défi **n'y passe pas**, et rien n'est à coder pour l'en écarter. Le
combat ne prend que des questions courtes (règle de David du 2026-11-18 : une case ou un QCM, pas
de chrono, rythme du combat), par **liste blanche** de blocs (`ALLOWED_FENCES` de
`src/lib/descente/combat-templates.ts` : `choix`, `courbe`, `figure`, `python`, `solide`) : tout
autre bloc, connu ou futur, écarte le modèle, deux fois (`isCombatTemplate` à l'apparition des
Bêtes, `isCombatInstance` au tirage, qui refuse aussi `blank.construire`). `rayer`, et demain les
Épures et les Péages, en sont donc exclus d'office, même les 3 modèles qui montrent la grille
sans geste. `CHALLENGE_KINDS` n'y sert pas. La Descente n'est pas ouverte (étape 4 à faire).

**Écart avec la décision du 2026-12-19** ([jeux-mathematiques-idees.md](../../wip/jeux-mathematiques-idees.md) :
« un coup possible dans la Descente ») → question posée à David : 1 laisser les défis hors du
combat et corriger la phrase (reco) ; 2 un coup à part « défi », qui fait beaucoup de dégâts,
après l'ouverture de la Descente (futur chantier) ; 3 défi réservé à la grosse Bête. **David :
« oui » à la reco → 1.** Faits : phrases corrigées dans `jeux-mathematiques-idees.md`, ligne dans
`docs/systeme/descente.md` (décisions), coup défi noté dans `futurs-chantiers.md`.

### Étape 3 : récréation

**Relevé (2026-12-19).** Catalogue : `src/routes/(public)/games/+page.svelte` (liste en dur ; Trio,
2048, Mathémo, Démineur, Polonais masqué, jouables sans compte). Gidouilles : `record_game_reward`
→ `credit_daily_game_reward` (liste blanche de types : `minesweeper`, `riddle`, `2048`, `mathemo`),
1 à la première victoire du jour **par jeu**, plus la meilleure partie de la semaine (≤ 8, valeur
calculée par le serveur) ; « Comment étendre » de `jeux-et-economie.md` donne le chemin (migration,
client service). Classements : `game_leaderboard` (classe / niveau / école, `my_school()`) ;
énigmes : `riddle_school_leaderboard` (prénom seul). **Aucun jeu « du jour »** hors de l'énigme
du jour (cron). Réponses de récréation : ne comptent pas comme travail. Moteur `rayer` : TS pur,
tiré d'une **graine** (`tirerGrille`), une seule solution garantie, juge sur les totaux
(`rayerAnswerVerdict`) → une grille se rejoue à l'identique côté serveur : la victoire est
**vérifiable** (graine + cases rayées), mieux que 2048 ou Mathémo (score déclaré).

**Questions posées à David** : Q1 compte comme travail ? (reco non) · Q2 sans compte ? (reco oui,
gains et classement connecté) · Q3 campagne : suite de grilles de plus en plus dures, avancement
dans le navigateur (reco) ou en base · Q4 Compte du jour : la même grille pour tous, classement de
l'école au nombre de Comptes du jour réussis dans le mois, sans temps (reco) · Q5 gidouilles :
type `comptes` dans la liste blanche, victoire revérifiée par le serveur (reco). **David : « je te
suis » → les cinq recos.**

**Phase 0 (écrite le 2026-12-19, à valider).**

_Où._ Carte « Les Comptes de Mère Ubu » au catalogue « Jeux », page `/games/comptes` (publique).
Deux entrées : « Campagne » et « Compte du jour ». Décor : Mère Ubu a trouvé des écritures
falsifiées dans les registres d'Empoche-les-Bains ; règle et grille jamais déguisées (« Raye les
nombres en trop : chaque ligne et chaque colonne doit donner son total »). Grille = le bloc `rayer`
existant (`RayerGrille`, juge `rayerAnswerVerdict`), rien de neuf à dessiner.

_Campagne._ 15 registres à graine fixe (les mêmes pour tous), du plus simple au plus dur : 1–3 :
3 × 3 entiers de 1 à 9 ; 4–6 : 4 × 4 entiers de 1 à 9 ; 7–9 : 5 × 5 entiers de 1 à 20 ; 10–12 : 4 × 4
décimaux ; 13–15 : 5 × 5 relatifs de −9 à 9 ; ensuite « Registre libre » : une grille neuve à
chaque partie (5 × 5 relatifs). Le registre suivant s'ouvre quand le précédent est réussi ; tout
registre réussi se rejoue. Avancement **dans le navigateur** (Q3) : sur un autre appareil, on repart
du registre 1.

_Compte du jour._ Élève connecté seulement. Une grille 5 × 5 d'entiers de 1 à 9, la même pour tous,
tirée de la date (Paris). Réussi : « Compte du jour réussi », puis rejouable sans gain de plus.
Classement de l'école : élèves de **son école**, prénom seul, nombre de Comptes du jour réussis
**dans le mois** ; jamais de temps ni de série de jours.

_Gains (Q5)._ Grille réussie par un élève connecté : le navigateur envoie la grille (registre n°,
graine du registre libre, ou date) et les cases rayées ; le serveur **retire la grille de la graine et
la rejuge**. Juste : `record_game_reward` type `comptes` (1 gidouille à la première réussite du jour,
campagne ou Compte du jour confondus), valeur pour le bonus de la semaine : 1 / 2 / 4 / 5 / 6 par
palier de registres, 6 pour le registre libre, 4 pour le Compte du jour.

_Limites._ Sans compte : campagne jouable, « Connecte-toi pour gagner des gidouilles et jouer le
Compte du jour ». Sans consentement parental : campagne jouable, ni gain ni Compte du jour
(« Consentement parental requis pour cette action »). Un prof ou un parent connecté : joue, ne
gagne rien. Grille réussie deux fois le même jour : la 2e ne rapporte rien. Compte du jour commencé
la veille et validé après minuit : « Ce Compte était celui d'hier : voici celui du jour », rien
d'enregistré. Solutions des registres fixes copiables entre élèves : gain plafonné à 1 par jour,
accepté.

_Erreurs._ Grille fausse : le message du juge (« La 1re ligne et la 2e colonne ne donnent pas leur
total. »), rien de perdu, on continue. Envoi forgé (cases qui ne résolvent pas, registre inconnu,
graine hors bornes) : 400, rien versé. Serveur en panne : la réussite reste affichée,
« Gidouille non enregistrée, réessaie plus tard ».

_Base (question d'accès)._ Nouveau : le type `comptes` dans la liste blanche ; une table des Comptes
du jour réussis (élève, date), écrite par le serveur seul ; le classement par une fonction bornée à
l'école. **Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?** Un élève : le prénom et le
nombre de Comptes du jour réussis ce mois des élèves de son école (comme pour les énigmes) ; ses
propres lignes. Personne d'une autre école ; ni prof ni admin de plus que ce qu'ils voient des
énigmes. Export RGPD : la table ajoutée à `GET /api/account/export`.

_Compendium._ Ligne 🟡 à la fiche de Mère Ubu, « Quand elle intervient » : « Les Comptes de Mère Ubu
(Arène des Polonais) ».

_Hors périmètre._ Ni travail compté (Q1), ni chrono, ni duel, ni aide payante.

**David : « oui » (phase 0 et question d'accès, 2026-12-19).** Choix de Claude à l'écriture : le classement ne rend ni `student_id` ni
autre colonne que rang, prénom, nombre, `is_me` (plus strict que celui des énigmes).

**Écriture (2026-12-19).** Module partagé `src/lib/games/comptes/comptes.ts` (registres à
graine fixe 7301 à 7315, libre, jour = date de Paris ; `jugerComptes` = juge du bloc), avancement
`progression.ts` (localStorage), `ComptesPartie.svelte`, page `/games/comptes` (+ catalogue,
sitemap), route `POST /api/games/comptes` → `src/lib/server/games/comptes.ts` (grille retirée et
rejugée ; 409 `compte_perime` ; `recompense` versee / deja_gagnee / sans_ecole / echec ; 20 par
minute), migration `20261219210445`, export RGPD `gaming.comptes_du_jour`, Compendium (fiche de
Mère Ubu). Vu à l'écran (iPhone, élève local) : registre 1 faux puis juste, +1 gidouille, Compte
du jour gardé, classement.
`code-reviewer` : messages de la page faux ou muets (échec de la récompense, Compte d'hier,
« réussi » affiché avant le serveur) → corrigés, test de composant. `security-auditor` : accès
conforme à la question d'accès ; **course mesurée** sur la gidouille du jour (12 appels
simultanés, 12 gidouilles, défaut ancien qui touchait aussi 2048, Mathémo, démineur, énigmes) →
verrou consultatif dans `credit_daily_game_reward`, test rouge puis vert ; route sans limite de
débit → 20 par minute. **Limite à trancher par David** : le serveur ne sait pas quels registres
l'élève a ouverts (avancement dans le navigateur, phase 0 Q3) ; la solution d'un registre se
calcule depuis le code de la page : un élève averti peut viser le registre 15 (bonus de semaine 6)
sans jouer la campagne. Gain borné (1 par jour, 6 par semaine) ; documenté dans
`jeux-et-economie.md`.
**Tranché par David le 2026-12-19** : limite gardée telle quelle, rien à changer (gain
borné, moins large que la confiance faite à 2048 et Mathémo, chaque bonus visible au journal
des gidouilles).

### Historique

- 2026-12-20 : étape 4, page `docs/pratiques/nouveau-defi.md`.
- 2026-12-19 : étape 2 tranchée, défis hors de la Descente (doc seule).
- 2026-12-19 : étape 1 mergée (#4333).
- 2026-12-19 : rouvert après la clôture (#4324).
