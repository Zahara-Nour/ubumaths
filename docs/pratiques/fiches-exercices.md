---
rubrique: claude
couvre:
  - 'scripts/fiches/**'
  - 'scripts/classiques/**'
verifie: 2026-12-08
---

# Créer des fiches d'exercices

> Une **évaluation** (sujets A/B, type `assessment`) se crée par un dossier et `pnpm evaluation:creer` : [evaluations.md](evaluations.md).

> Revérifiée en entier le 2026-12-08 (`verifie:`). Rédigé le 2026-09-26, après les 18 fiches de 1re spécialité (8 thèmes + géométrie repérée).
> Outillage : `scripts/fiches/` (#453). Scripts de création : `scripts/create-*.ts` (`-1spe`, `-2nde`, `-tcomp`, `-tspe`).

Une fiche se fabrique **hors de l'application** : les exercices sont rédigés en fichiers `.md`
(ubumark), vérifiés (calculs, rendu écran, PDF de production), puis écrits en base par un script
gardé. On ne passe par l'éditeur qu'ensuite, pour retoucher.

_Vérifié le 2026-12-08._

---

## En clair

### Ce que ça fait

Une fiche d'exercices est un document que le prof distribue : énoncés à l'écran et en PDF, avec
leur corrigé, en français et en anglais. Les fiches de cette doc ne s'écrivent pas dans
l'éditeur de l'application : Claude rédige les exercices dans un dossier du dépôt, vérifie les
calculs et le PDF, puis un script les met en base **en brouillon**, au nom de David. L'éditeur ne
sert qu'ensuite, pour retoucher.

Pour un chapitre, il y a en général deux fiches : un **entraînement technique** (calculs à
enchaîner) et des **applications** (problèmes, souvent en deux versions : guidée et autonome).
Exemple : « Fonctions affines » de Seconde (novembre 2026), avec 7 sections et 16 exercices
d'entraînement, puis 4 sections et 9 exercices d'applications, dont 3 avec une illustration.

Un troisième genre de fiche est fait de **séries d'automatismes** : deux séries de 8 questions
tirées des modèles de questions, figées une fois pour toutes, si bien que toute la classe a la
même copie. Exemple : « Automatismes : droites (1) » en 1re spécialité.

La doc tient aussi la liste des fiches déjà faites (1re spécialité, Seconde, Terminale), et les
pièges d'écriture d'un exercice ou d'un modèle de question relevés en chemin.

### Comment s'en servir

**David** :

- dit quel thème et quel niveau il veut, et tranche les questions de contenu (ce qui est au
  programme, ce qui part en « Pour aller plus loin ») ;
- lance lui-même la commande qui écrit en prod, après la simulation de Claude ;
- relit les brouillons dans l'application, les publie et les distribue.

**Claude** :

1. lit le programme du thème et fait l'inventaire des exercices déjà en base ;
2. écrit les conventions du thème (notations, exercices à ne pas refaire), puis fait rédiger
   énoncés et corrigés par des agents, avec un contenu fixé exercice par exercice ;
3. vérifie chaque résultat par le calcul, puis fabrique les PDF avec le même compilateur que la
   production, cherche les débordements et regarde chaque page ;
4. prépare le script de création et le lance en simulation, sans rien écrire en prod ;
5. après l'écriture par David, refait les PDF à partir de la base pour vérifier ce qui y est
   vraiment.

Un défaut du générateur de PDF (pas du contenu) se corrige dans le code, test d'abord. Il faut
aussi vérifier que rien d'autre n'a bougé dans toutes les fiches en base.

### Les décisions et pourquoi

- **Les fiches s'écrivent hors de l'application** (septembre 2026) : on vérifie les calculs, le
  rendu et le PDF avant qu'un seul exercice n'existe en base.
- **Brouillons, et c'est David qui écrit en prod** : rien n'est visible des élèves avant sa
  relecture.
- **Les fiches incluent les exercices existants du thème sans les modifier** : un exercice publié
  de David n'est jamais retouché sans son accord.
- **Sections dans les deux fiches, illustrations dans celle d'applications** (demande de David du
  2026-10-12).
- **Hors programme dans une section « Pour aller plus loin (terminale) »** (nouveau programme, reçu
  le 2026-09-25) ; une question hors programme dans un exercice au programme est réécrite.
- **Automatismes figés par une graine** : même copie pour toute la classe. La fiche ne suit plus
  le modèle : corriger un modèle ne corrige pas une fiche déjà créée.
- **Les fiches d'automatismes de Seconde valent aussi pour la 1re** (décision du 2026-11-06) : ce
  sont des automatismes à entretenir.
- **Rédaction et vérification sur le modèle le plus fort (Opus)**, sans changer de modèle en cours
  de chantier : une erreur de contenu part en production.
- **Anglais britannique scolaire** ; le séparateur décimal suit la langue du document (virgule en
  français, point en anglais).
- **Numérotation 1) a) i)** depuis le 2026-10-18.
- **Quatre couleurs au plus par figure** (2026-10-03), pour les élèves daltoniens.
- **Les sources d'une fiche sont gardées dans le dépôt** : celles des fiches de 1re spécialité et
  des premières fiches de Seconde ont été perdues dans un dossier temporaire.

### Ce qu'on pourrait améliorer

- **Chaque fiche a son propre script, copié sur celui du thème le plus proche** : les évaluations
  ont abandonné cette méthode en décembre 2026, parce qu'elle recopiait les défauts d'un script à
  l'autre. Seules les fiches « Grands classiques » et « Pour aller plus loin » ont un script commun
  (`pnpm classiques:creer`, 2026-12-24).
- **Les sources des fiches de 1re spécialité et des premières de Seconde sont perdues** : on ne
  peut plus les retoucher que dans l'éditeur.
- **Thèmes restant à couvrir en 1re spécialité** : les listes en Python dans chaque thème, la
  logique et les ensembles, les démonstrations manquantes.

## 0. Quel modèle pour quelle tâche

À régler **avant de commencer** : la session principale tourne sous Opus (`/model`), et **on ne
change pas de modèle en cours de chantier**. Chaque bascule relit tout l'historique au tarif plein,
car le cache de prompt est propre à chaque modèle. Haiku n'est pas recommandé : une erreur de contenu
part en production.

Une tâche qui n'a pas besoin de l'historique du chantier se confie à un **sous-agent** (`Agent` avec
`model`) : il démarre avec un contexte vide et ne reçoit que son brief. Ne jamais utiliser `fork` pour
une tâche mécanique : il hérite de tout le contexte et tourne sur le modèle courant.

| Tâche                                                                                 | Lancée par                            | Modèle | Pourquoi                                                          |
| ------------------------------------------------------------------------------------- | ------------------------------------- | ------ | ----------------------------------------------------------------- |
| Cadrage, inventaire en base, `CONVENTIONS.md`, plan des fiches (§ 1, § 2)             | Session principale                    | Opus   | Décisions de contenu et de programme                              |
| Rédaction des énoncés et corrigés (agents `pedagogy-expert`, § 2.3)                   | Sous-agent, brief précis              | Opus   | Une erreur de calcul ou un corrigé faux part vite en production   |
| `assert_all.py` et `pnpm check:ubumark` (§ 2.3)                                       | Sous-agent, brief précis              | Opus   | Vérification mathématique : c'est elle qui rattrape les erreurs   |
| Relecture des pages PDF (§ 2.4)                                                       | Session principale                    | Opus   | Les détecteurs ne voient pas les défauts de sens                  |
| Correctif du générateur PDF et test rouge (§ 2.7)                                     | Session principale ou sous-agent Opus | Opus   | Code critique du rendu ; le test doit prouver le défaut           |
| Modèles d'automatismes en JSON, `genericFunctions`, `points` (§ 2 bis)                | Session principale ou sous-agent Opus | Opus   | Contenu mathématique paramétré, formules vérifiées par le système |
| Script de création copié et adapté (`create-*-1spe.ts`, § 2.5)                        | Sous-agent, brief court               | Sonnet | Travail mécanique : titres, identifiants, constantes              |
| Simulation puis `--publier`, `regen-depuis-base`, compilation, débords (§ 2.5, § 2.6) | Sous-agent, brief court               | Sonnet | Commandes et lecture de sorties ; à arrêter au premier doute      |
| Lecture des écarts de la simulation vers le plan                                      | Session principale                    | Opus   | Une décision de contenu, pas une commande                         |

Un sous-agent de rédaction sans modèle indiqué doit être lancé en Opus. Ne jamais déléguer à un
modèle plus petit la décision d'un contenu mathématique.

**Sessions courtes** : une session par fiche ou par phase, avec le document de progression dans
`docs/wip/` (crash-recovery), pour reprendre sans relire tout l'historique.

_Vérifié le 2026-12-08._ (agent `pedagogy-expert` en Opus confronté ; règles de modèle = règle de David, inchangées.)

## 1. Ce qui existe (1re spécialité, brouillons FR + EN)

Deux fiches par thème : **Entraînement technique** (catégorie `automatisme`, exercices numérotés,
sans section) et **Applications** (catégorie `application`, 3 sections, variantes `guided` et
parfois `autonomous`). Depuis le 2026-10-12, David veut des **sections dans les deux fiches** et des
**illustrations** dans la fiche d'applications : le thème « Variables aléatoires » a été refait
ainsi (voir la ligne du tableau) et sert de modèle.

| Thème                              | Entraînement technique                                               | Applications                     | Script                                                                                     |
| ---------------------------------- | -------------------------------------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------ |
| Second degré                       | `b5ca9ed3`                                                           | `d6c03510` (de David, complétée) | `create-exercices-technique-second-degre.ts` puis `create-fiche-technique-second-degre.ts` |
| Suites                             | `f09992e6`                                                           | `2d043bf5`                       | `create-suites-1spe.ts`                                                                    |
| Fonction exponentielle             | `ad1083a2`                                                           | `18f2252a`                       | `create-exponentielle-1spe.ts`                                                             |
| Dérivation                         | `139ec069` (12 neufs + 17 existants)                                 | `4fea9f37`                       | `create-derivation-1spe.ts`                                                                |
| Fonctions trigonométriques         | `808e2eee`                                                           | `dde45b26`                       | `create-trigonometrie-1spe.ts`                                                             |
| Géométrie (produit scal.)          | `c20d4094` (10 neufs + 6 existants)                                  | `7d94d681` (7 + 5 existants)     | `create-produit-scalaire-1spe.ts`                                                          |
| Probabilités                       | `570376ab`                                                           | `eaf297d5`                       | `create-probabilites-conditionnelles-1spe.ts`                                              |
| Variables aléatoires               | `0ef45afb` (8 sections, 18 ex. dont « Rappels »)                     | `d720d039` (5 sections, 11 ex.)  | `create-variables-aleatoires-1spe.ts` puis `refonte-variables-aleatoires-1spe.ts`          |
| Géométrie repérée                  | `6ee9c178` (10 neufs + 2 existants)                                  | `bb53d116`                       | `create-geometrie-reperee-1spe.ts`                                                         |
| Automatismes (évolutions)          | `9217dfaa` « Automatismes : évolutions (1) », 2 séries de 8          | —                                | _(script retiré, fiche en base)_                                                           |
| Automatismes (droites)             | `0f98be04` « Automatismes : droites (1) », 2 séries de 8             | —                                | `create-automatismes-droites-1spe.ts`                                                      |
| Automatismes (lectures graphiques) | `7ff081db` « Automatismes : lectures graphiques (1) », 2 séries de 8 | —                                | `create-automatismes-lectures-graphiques-1spe.ts`                                          |
| Automatismes (statistiques)        | `d37413a3` « Automatismes : statistiques (1) », 2 séries de 8        | —                                | `create-automatismes-statistiques-1spe.ts`                                                 |
| Automatismes (probabilités)        | `84b512df` « Automatismes : probabilités (1) », 2 séries de 8        | —                                | `create-automatismes-probabilites-1spe.ts`                                                 |
| Automatismes (calcul algébrique)   | `5210e1d7` « Automatismes : calcul algébrique (1) », 2 séries de 8   | —                                | `create-automatismes-calcul-1spe.ts`                                                       |

Automatismes de 2de entretenus en 1re (fiches attachées à la 2de **et** à la 1re, décision de David
du 2026-11-06), 2 séries de 8 chacune, brouillons : « Automatismes : nombres (1) » `9bd4bcc6`
(`create-automatismes-nombres.ts`, aucun modèle neuf), « calcul littéral et équations (1) » `894f766e`
(`create-automatismes-calcul-litteral.ts`), « proportions et pourcentages (1) » `f9608ee5`
(`create-automatismes-proportions.ts`), « géométrie et repérage (1) » `c9e0effd`
(`create-automatismes-geometrie.ts`).

Terminale maths complémentaires : **« Loi binomiale »** (thème `Loi binomiale`, 2026-10-16) — technique
`f054c015` (7 sections, 14 ex.), applications `19848611` (4 sections, 8 ex., 3 illustrations) —
`create-loi-binomiale-tcomp.ts` (les deux fiches lues depuis un `plan.json`, sections comprises).
Coefficients binomiaux donnés dans l'énoncé : la formule avec factorielles est hors programme.
**« Loi géométrique »** (thème `Loi géométrique`, 2026-10-16) — technique `69187540` (6 sections,
10 ex.), applications `7e4ade83` (3 sections, 6 ex., 3 illustrations) — `create-loi-geometrique-tcomp.ts`
(copie du script binomial). Variance de la loi géométrique hors programme ; espérance $1/p$ admise.

Seconde : **« Fonctions : généralités »** `41737393` (thème `Fonctions`, 1 fiche, 3 sections : images,
antécédents par le calcul, lectures graphiques ; 14 neufs + « Calcul d'images » `5b233301`) —
`create-fonctions-generalites-2nde.ts`. Courbes de lecture graphique : tout ce qu'on fait LIRE est
sur un nœud de la grille (vérifié par sympy) ; une cubique ne le permet qu'avec une racine double.
**« Fonctions affines »** (thème `Fonctions affines`, 2026-11-12) — technique `18a394e6` (7 sections,
15 neufs + « Antécédents par une fonction affine » `b5390946`), applications `e9bfec01` (4 sections,
9 ex. dont 3 `autonomous`, 3 illustrations) — `create-fonctions-affines-2nde.ts`, sources versionnées
dans `data/fiches/fonctions-affines-2nde/`. Côté fonctions seulement (équations de droite, parallélisme
→ future fiche « Droites du plan ») ; tableaux de signes de mx + p seulement.
**Évaluation « fonctions affines »** (2026-12-02) — deux sujets `assessment` de 20 min, sujet A `ce23372a`,
sujet B `768f765c` (3 exercices chacun : question de cours, étude d'une fonction affine avec repère quadrillé
vide — bloc `courbe` sans fonction —, expression à partir de deux images) — `create-evaluation-fonctions-affines-2nde.ts`,
sources dans `data/fiches/eval-fonctions-affines-2nde/`. ⚠️ `sur [a ; b]` met des points aux bouts d'une droite : ne pas l'utiliser.

**Évaluation « suites », 1re spé** (2026-12-16) — une évaluation **tirée de modèles de questions** (séries
figées, § 2 bis) : deux sujets `assessment` d'1 h, sans calculatrice, « réponses sur le sujet » (un cadre
sous chaque question, hauteur estimée d'après le corrigé). 20 modèles de la série de révision des élèves,
en 4 exercices (généralités, arithmétiques, géométriques, sens de variation) ; sujets A et B = mêmes
modèles, autres graines — `create-evaluation-suites-1spe.ts` (la simulation écrit aussi le Typst des
deux sujets dans `data/fiches/eval-suites-1spe/`). Question à choix : **cases à cocher**
(`buildSerie` avec `choix: 'cases'`) et **aucun cadre** (décision de David) ; question à rédiger : cadre de
5 lignes ; `answer_frame_lines` posé par le script ; 3 pages par sujet. `--retirer [--confirmer]` supprime les deux fiches et leurs
exercices pour les refaire (brouillons de David jamais distribués seulement) ; `--local` vise la base locale.

**DM de vacances, 1re spé** (2026-12-17) — « DM de vacances — annales de l'épreuve anticipée » `878a43da`,
première fiche **devoir maison** (`homework`) en base, titre libre, brouillon : trois exercices d'annales
de l'épreuve anticipée, un thème chacun (Probabilités `ae50175d`, Suites `a1851367`, Second degré
`b9659276`), catégorie `synthese`, variante `guided` seule. Énoncés mot pour mot, corrigés plus détaillés
que l'original (élèves seuls). Type de source **« Épreuve anticipée »** ajouté par migration ; titres
« EAM … Ex n » — `create-dm-vacances-eam-1spe.ts` (`--essai-local` crée puis défait tout), sources dans
`data/fiches/dm-vacances-eam-1spe/`. ⚠️ `scripts/` n'est pas couvert par `check:incremental` : vérifier
le typage d'un script avec `tsgo --noEmit -p` sur un tsconfig temporaire qui l'inclut.

Première spécialité, thème Suites : **17 « grands classiques »** (2026-12-24), en deux fiches :
**« Suites · Grands classiques »** `8f3c2580` (catégorie `classics`, 4 sections, 10 ex. : Koch, Hanoï, Fibonacci…),
à part parce que trop longue (5 pages) pour la fiche Applications `2d043bf5` distribuée sur papier (13 ex.) ; et
**« Suites · Pour aller plus loin »** `11ba7893` (catégorie `going_further` : « Vers la Terminale », 4 ex. aux
points de Terminale spécialité ; « Au-delà du programme », 3 ex. à case « Hors programme »). Sources dans
`data/fiches/classiques-1spe-suites/`, modèle des autres chapitres : skill `/classiques-chapitre`, lots dans
[classiques-lots.md](../wip/classiques-lots.md), **script commun `pnpm classiques:creer <dossier>`** (`scripts/classiques/` :
simulation, `--essai-local`, `--publier` par David), qui pose aussi thèmes (ADR 0058) et titre anglais, oubliés au pilote et
rattrapés par `completer-pilote-suites.ts`. ⚠️ Pour ajouter un tag à un exercice déjà en base, insérer le
seul lien : `syncResourceTags` efface d'abord tous les tags. Et `resource_tags` n'a pas de clé
étrangère vers l'exercice : un script qui défait ses exercices supprime aussi leurs tags.
Second degré (2026-12-25, brouillons) : **« Second degré · Grands classiques »** `9e622aeb` (3 sections, 7 ex.) et
**« Second degré · Pour aller plus loin »** `30fbafc7` (2 sections, 3 ex. : Bombelli, Cardan, degré 3) — sources dans
`data/fiches/classiques-1spe-second-degre/`.

Dérivation (2026-12-25, brouillons) : **« Dérivation · Grands classiques »** `2f48f273` (3 sections, 6 ex.) et
**« Dérivation · Pour aller plus loin »** `b84af817` (2 sections, 4 ex.) — sources dans
`data/fiches/classiques-1spe-derivation/`.

Fonction exponentielle (2026-12-25, brouillons) : **« Fonction exponentielle · Grands classiques »** `61326d4f`
(2 sections, 5 ex.) et **« Fonction exponentielle · Pour aller plus loin »** `94f717ef` (2 sections, 4 ex.) — sources dans
`data/fiches/classiques-1spe-exponentielle/`.

Trigonométrie (2026-12-25, brouillons) : **« Fonctions trigonométriques · Grands classiques »** `0e6c5db7`
(2 sections, 4 ex.) et **« Fonctions trigonométriques · Pour aller plus loin »** `354947db` (2 sections, 3 ex.) — sources
dans `data/fiches/classiques-1spe-trigonometrie/`.

Produit scalaire (2026-12-25, brouillons) : **« Produit scalaire · Grands classiques »** `3bcbdb27` (2 sections, 4 ex.) et
**« Produit scalaire · Pour aller plus loin »** `133e7a08` (2 sections, 4 ex.) — sources dans
`data/fiches/classiques-1spe-produit-scalaire/`.

Équations différentielles, Terminale spécialité (2026-12-25, brouillons) : **« Équations différentielles · Grands
classiques »** `aadd874d` (2 sections, 5 ex.) et **« Équations différentielles · Pour aller plus loin »** `ddea2343`
(2 sections, 4 ex.) — sources dans `data/fiches/classiques-tspe-equations-differentielles/`.

Calcul intégral, Terminale spécialité (2026-12-25, brouillons) : **« Intégration · Grands classiques »** `460fb71a`
(2 sections, 5 ex.) et **« Intégration · Pour aller plus loin »** `104f8f49` (2 sections, 5 ex.) — sources dans
`data/fiches/classiques-tspe-integration/`.

Loi des grands nombres, Terminale spécialité (2026-12-25, brouillons) : **« Sommes et concentration · Grands
classiques »** `defe173b` (2 sections, 5 ex.) et **« Sommes et concentration · Pour aller plus loin »** `53a81cb0`
(2 sections, 2 ex.) — sources dans `data/fiches/classiques-tspe-grands-nombres/`.

Vecteurs de l'espace, Terminale spécialité (2026-12-25, brouillons) : **« Vecteurs de l'espace · Grands classiques »**
`44f19c39` (2 sections, 5 ex.) et **« Vecteurs de l'espace · Pour aller plus loin »** `47cf82bd` (2 sections, 3 ex.) —
sources dans `data/fiches/classiques-tspe-espace-vecteurs/`.

Produit scalaire dans l'espace, Terminale spécialité (2026-12-25, brouillons) : **« Orthogonalité et distances dans
l'espace · Grands classiques »** `be3bc82b` (2 sections, 4 ex.) et **« Orthogonalité et distances dans l'espace · Pour
aller plus loin »** `431a7e5a` (2 sections, 2 ex.) — sources dans `data/fiches/classiques-tspe-espace-produit-scalaire/`.

Nombres réels, 2de (2026-12-25, brouillons) : **« Ensembles de nombres · Grands classiques »** `11f9a6bc` (2 sections,
5 ex.) et **« Ensembles de nombres · Pour aller plus loin »** `c2167fb5` (1 section, 1 ex.) — sources dans
`data/fiches/classiques-2de-nombres-reels/`.

Multiples et diviseurs, Seconde (2026-12-25, brouillons) : **« Arithmétique · Grands classiques »** `51939327` (2 sections,
7 ex.) et **« Arithmétique · Pour aller plus loin »** `a20326b1` (1 section, 3 ex., hors programme) — sources dans
`data/fiches/classiques-2de-multiples-diviseurs/`.

Notion de fonction, Seconde (2026-12-25, brouillons) : **« Généralités sur les fonctions · Grands classiques »** `98c76de5`
(2 sections, 3 ex.) et **« Généralités sur les fonctions · Pour aller plus loin »** `b0704024` (1 section, 1 ex., hors
programme) — sources dans `data/fiches/classiques-2de-notion-fonction/`.

Calcul algébrique, Seconde (2026-12-25, brouillon) : **« Calcul littéral · Grands classiques »** `08acbfdb` (2 sections,
8 ex. ; pas de « Pour aller plus loin » dans la liste) — sources dans `data/fiches/classiques-2de-calcul-algebrique/`.

Équations et inéquations, Seconde (2026-12-25, brouillons) : **« Équations : premier degré · Grands classiques »** `0336a62d`
(2 sections, 5 ex.) et **« Équations : premier degré · Pour aller plus loin »** `065780ff` (1 section, 1 ex., hors programme) —
sources dans `data/fiches/classiques-2de-equations/`.

Tableaux de signes, Seconde (2026-12-25, brouillons) : **« Inéquations : produit et quotient · Grands classiques »**
`fd0864dc` (1 section, 2 ex.) et **« Inéquations : produit et quotient · Pour aller plus loin »** `e5cd1e8e` (1 section, 1 ex.,
vers la 1re) — sources dans `data/fiches/classiques-2de-tableaux-signes/`.

Vecteurs, Seconde (2026-12-25, brouillons) : **« Vecteurs · Grands classiques »** `b44fa1f5` (2 sections, 5 ex.) et
**« Vecteurs · Pour aller plus loin »** `2950e478` (1 section, 1 ex., hors programme) — sources dans
`data/fiches/classiques-2de-vecteurs/`.

Équations de droites, Seconde (2026-12-25, brouillons) : **« Équations de droites · Grands classiques »** `4cc3ec27`
(2 sections, 4 ex.) et **« Équations de droites · Pour aller plus loin »** `5aa0b5b9` (1 section, 2 ex., hors programme) —
sources dans `data/fiches/classiques-2de-droites/`.

Statistiques, Seconde (2026-12-25, brouillon) : **« Indicateurs · Grands classiques »** `4a203330` (2 sections, 5 ex. ; pas de
« Pour aller plus loin » dans la liste) — sources dans `data/fiches/classiques-2de-statistiques/`.

Suites, Terminale complémentaires (2026-12-26, brouillons) : **« Suites · Grands classiques »** `1c18297d` (2 sections,
4 ex.) et **« Suites · Pour aller plus loin »** `80671619` (1 section, 1 ex. : chaînes de Markov, points de Terminale
expertes) — sources dans `data/fiches/classiques-tcomp-suites/`.

Continuité, Terminale complémentaires (2026-12-26, brouillons) : **« Continuité · Grands classiques »** `5c401528`
(1 section, 2 ex.) et **« Continuité · Pour aller plus loin »** `9c7fcec4` (1 section, 1 ex., hors programme) — sources
dans `data/fiches/classiques-tcomp-continuite/`.

Convexité, Terminale complémentaires (2026-12-26, brouillon) : **« Convexité · Grands classiques »** `c9ad664b` (1 section,
2 ex. : courbe de Lorenz, assurance ; pas de « Pour aller plus loin » dans la liste) — sources dans
`data/fiches/classiques-tcomp-convexite/`.

Intégration, Terminale complémentaires (2026-12-26, brouillons) : **« Intégration · Grands classiques »** `ec924fc4`
(2 sections, 4 ex. : aire sous l'hyperbole, π par des rectangles, indice de Gini, surplus du consommateur) et **« Intégration ·
Pour aller plus loin »** `5de82dd4` (1 section, 1 ex. : tonneaux de Kepler) — sources dans
`data/fiches/classiques-tcomp-integration/`.

Logarithme, Terminale complémentaires (2026-12-26, brouillon) : **« Logarithmes · Grands classiques »** `27baf844` (2 sections,
3 ex. : Neper, fusée de Tsiolkovski, Weber-Fechner ; pas de « Pour aller plus loin » dans la liste) — sources dans
`data/fiches/classiques-tcomp-logarithme/`.

Loi binomiale, Terminale complémentaires (2026-12-26, brouillons) : **« Loi binomiale · Grands classiques »** `260a71fc`
(2 sections, 3 ex. : naissances d'Arbuthnot, affaire Castaneda, petits pois de Mendel) et **« Loi binomiale · Pour aller plus
loin »** `ecd174bb` (1 section, 1 ex. : intervalle de confiance d'un sondage) — sources dans
`data/fiches/classiques-tcomp-loi-binomiale/`.

Loi géométrique, Terminale complémentaires (2026-12-26, brouillons) : **« Loi géométrique · Grands classiques »** `7261131a`
(2 sections, 3 ex. : collectionneur de vignettes, naissances jusqu'à la première fille, crue centennale) et **« Loi géométrique ·
Pour aller plus loin »** `b8fca7b4` (2 sections, 2 ex. : espérance 1/p démontrée, pile-face ou pile-pile) — sources dans
`data/fiches/classiques-tcomp-loi-geometrique/`.

Lois à densité, Terminale complémentaires (2026-12-26, brouillons) : **« Probabilités · Grands classiques »** `384b4345`
(2 sections, 5 ex. : demi-vie, `random()`, paradoxe du bus, rendez-vous, bâton brisé) et **« Probabilités · Pour aller plus loin »** `9b18130e`
(2 sections, 2 ex. : loi normale, paradoxe de la corde ; hors programme) — sources dans
`data/fiches/classiques-tcomp-lois-densite/`.

Primitives et équations différentielles, Terminale complémentaires (2026-12-26, brouillon) : **« Équations différentielles ·
Grands classiques »** `1534a4bb` (1 section, 2 ex. : lumière sous l'eau, Galilée ; pas de « Pour aller plus loin » dans la
liste) — sources dans `data/fiches/classiques-tcomp-primitives/`.

Variation linéaire, 1re générale (2026-12-26, brouillon) : **« Suites arithmétiques · Fonctions affines · Grands classiques »**
`f5bff102` (2 sections, 4 ex. : somme de Gauss, carré bordé, tranches d'impôt, offre et demande ; pas de « Pour aller plus loin »
dans la liste) — sources dans `data/fiches/classiques-1gen-lineaire/`.

Suites géométriques, 1re générale (2026-12-26, brouillon) : **« Suites géométriques · Grands classiques »** `05f8c86c`
(2 sections, 6 ex. : feuille pliée jusqu'à la Lune, nénuphar, ancêtres, Ponzi, Malthus, R0 ; pas de « Pour aller plus loin »
dans la liste) — sources dans `data/fiches/classiques-1gen-suites-geometriques/`.

Ajustement affine, 1re générale (2026-12-26, brouillon) : **« Statistique à deux variables · Grands classiques »** `6c4952c2`
(2 sections, 3 ex. : Challenger, records du 100 mètres, CO₂ et niveau des océans ; données réelles, sources écrites dans
les énoncés ; pas de « Pour aller plus loin » dans la liste) — sources dans `data/fiches/classiques-1gen-ajustement/`.

Terminale spécialité : **« Continuité »** (2026-12-02, notion Continuité de la branche Fonctions) —
technique `cfc5339b` (6 sections, 12 ex.) et applications `bdd6939a` (5 sections, 6 ex., dont 3
avec une variante `autonomous` ; courbes et tableaux en blocs natifs, sans image), brouillons —
`create-continuite-tspe.ts`, sources dans `data/fiches/continuite-tspe/` (`CONVENTIONS.md` compris).
Premier script qui **range** fiches et exercices dans l'arbre (§ 2.5). La continuité sur un
intervalle est admise (hors programme) ; dichotomie et prolongement en « Pour aller plus loin ».
**« Fonction, dérivée, dérivée seconde : qui dit quoi ? »** (2026-12-16, thème `Convexité`, notion
Convexité) — **une seule fiche** `1ee7fc4e` (8 sections, 14 ex., brouillon ; E14 « Un zéro ne suffit pas » ajouté par `ajout-e14-f-fprime-fseconde-tspe.ts`), **titre libre**
(`custom_title` vrai, catégorie `technical_practice`) pour laisser libre « Convexité · Entraînement
technique » — `create-f-fprime-fseconde-tspe.ts`, sources dans `data/fiches/f-fprime-fseconde-tspe/`
(`CONVENTIONS.md`, `PLAN-EXERCICES.md`). Lire f / f′ / f″ sur leurs courbes et tableaux ; chaque
corrigé nomme « l'étage » lu. Pièges relevés : prime Unicode dans un titre de section (petites
capitales → « F´ ») ; `nom=` d'une courbe posé sur le tracé (retirer le nom) ; deux lignes d'un même
bloc `variation` partagent le domaine (une valeur de l'une = trait vertical sans 0 dans l'autre :
faire deux tableaux).

**Sources d'une fiche : sous `data/fiches/<sujet>/`, jamais dans le scratchpad ni sous `docs/`.** Le
scratchpad disparaît avec la session (les dossiers des fiches de 1re spé et de Seconde sont perdus) ;
sous `docs/`, le prettier du pre-commit réécrit les listes ubumark (« 1. a. … » sur une ligne).
`data/fiches/` est dans `.prettierignore`, et `data/` dans `.gitignore` : ajouter les sources avec
`git add -f data/fiches/<sujet>/…` (sorties de `fiche:verifier` exclues par un `.gitignore` dans le
dossier : `*.typ`, `*.pdf`, `fiche-*.png`, `corrige-*.png`, `virtual/`, cf. `data/fiches/fonctions-affines-2nde/`).

Restent (priorité) : listes Python injectées dans les thèmes, logique et ensembles, démonstrations
manquantes.

_Vérifié le 2026-12-08._ (§ 1 : chemins de scripts et dossiers `data/fiches/` confrontés ; identifiants de fiches et chiffres en base : non vérifié le 2026-12-08.) Le 2026-12-19 : fiches « Automatismes : … » confrontées à la prod (lecture seule), lignes manquantes ajoutées.

---

## 2. La démarche, pas à pas

### 2.1 Cadrer sur le programme

- Référence : **nouveau programme de 1re spécialité** (PDF fourni par David le 2026-09-25). Lire la
  section du thème : contenus, capacités attendues, algorithmes, approfondissements, et ce qui
  n'y est PAS (« hors programme » = terminale).
- Inventorier l'existant en base (MCP Supabase, lecture seule) : exercices du thème, leur auteur,
  leur présence dans des fiches, leur corrigé et leur traduction.

  ```sql
  select left(e.id::text, 8), e.title from exercises e
  join exercise_levels l on l.exercise_id = e.id
  where '1_SPE' = any(l.computed_grades || l.extra_grades)
    and exists (select 1 from exercise_versions v
                where v.exercise_id = e.id and v.variations::text ilike '%vecteur normal%');
  ```

### 2.2 Écrire les conventions du thème

Un fichier `CONVENTIONS.md` par thème, donné tel quel aux agents de rédaction. Il contient : le
programme (contenus, hors programme), les modèles à imiter (fiches déjà validées), les exercices
existants à ne pas dupliquer, la **notation vérifiée** (§ 4), les blocs spéciaux du thème (arbre,
tableau de loi…), les consignes d'anglais et les vérifications obligatoires. Partir de la dernière
version et l'adapter.

### 2.3 Faire rédiger (deux agents en parallèle)

Agents `pedagogy-expert`, modèle **Opus**, un par fiche. Le brief fixe **les mathématiques**
(exercice par exercice : données, questions, résultats attendus) — l'agent rédige, il ne choisit
pas le contenu. Disposition de sortie :

```
<dossier>/
  md/  sol/  en/  sol-en/        énoncés FR, corrigés FR, énoncés EN, corrigés EN
  titles.txt                      (technique)   un titre FR par ligne → md/01.md…
  plan.json                       (applications) sections {id,title,position,en}, exercices {key,section,title,en_title}
                                                 → md/<CLÉ>-guided.md (+ -autonomous.md)
  generic.txt                     « CLÉ: C,P » lettres déclarées comme fonctions (sinon vide)
  verif/assert_all.py             sympy / Fraction : UNE assertion par résultat des corrigés
```

L'agent doit rendre : `assert_all.py` qui passe, `pnpm check:ubumark <dossier>` à 0 problème, et
la liste de ses écarts au plan. **Relire ces écarts** : un agent a déjà corrigé une erreur du plan
(parabole y = x²/2 + 1/2, pas x²/4 + 1/2).

### 2.4 Vérifier le rendu

```bash
python3 -m venv scripts/fiches/.venv && scripts/fiches/.venv/bin/pip install pymupdf   # une fois
pnpm fiche:verifier <dossier> "Titre de la fiche"
```

Enchaîne : Typst par le vrai générateur (FR/EN, énoncé/corrigé) → compilation par le compilateur
**exact** de la production → débords de colonne (texte et tracés) → pages en PNG.
Les illustrations citées par leur URL du bucket (pas encore envoyées) sont prises dans
`<dossier>/images/` par leur nom de fichier et copiées sous `<dossier>/virtual/images/`
(`scripts/fiches/images-locales.ts`) ; une image citée absente du dossier est signalée (⛔).

`generic.txt` est lu : chaque exercice reçoit ses lettres déclarées comme fonctions, comme en base
(`B'(x)` d'un exercice qui déclare B ne s'affiche plus « Unexpected token »). Le détecteur de débords
ignore l'en-tête pleine largeur de la 1re page jusqu'à 180 pt (bandeau CORRECTION, titre et filet
du corrigé descendent à ~174 pt ; à 150 pt, le filet sortait en faux débord).

Puis **relire les pages**. Les détecteurs ne voient pas : une chaîne d'égalités fausse, un vecteur
minuscule, une ligne justifiée étirée par du code, un renvoi « question 3.a » alors que l'affichage
numérote a) 1), un identifiant Python passé en italique. Chacun de ces défauts a été trouvé à l'œil.

Un défaut du **générateur** (pas du contenu) se corrige dans le code — voir § 2.7.

### 2.5 Écrire en base

Copier le script du thème le plus proche (`scripts/create-*-1spe.ts`), adapter `TOPIC`, `DIR`,
titres FR/EN des fiches, et les exercices existants à inclure (`EXISTANTS_APRES` : après quel
exercice neuf ; `EXISTANTS_SECTION` : fin de section).

```bash
pnpm tsx scripts/create-<thème>-1spe.ts            # simulation : Zod, collisions de titres, existants
pnpm tsx scripts/create-<thème>-1spe.ts --publier  # écrit en prod
```

Garde-fous du modèle : base = prod vérifiée ; tout validé par Zod avant la moindre écriture ;
arrêt si un titre existe déjà dans le thème ou si une fiche de même titre existe ; existants
retrouvés par préfixe d'id **et** titre ; chaque écriture doit rendre sa ligne (`.select()`) ; en
cas d'échec, tout ce qui a été créé est supprimé.

⚠️ **Versions d'un exercice (ADR 0044, depuis la PR 1 du chantier `versions-exercices`)** : le
contenu d'un exercice (`variations`, `shared`, `generic_functions`) vit dans `exercise_versions`,
plus sur `exercises`. Les scripts `create-*.ts` d'avant le 2026-11-25 ne se copient pas tels quels :

- créer un exercice : `createExercise` (il écrit la version 1), avec `generic_functions` dans le
  même appel — plus d'`update` de `generic_functions` sur `exercises` ;
- retoucher un contenu : `writeVersionContent` de `src/lib/server/exercise-versions.ts` ;
- ajouter une ligne de fiche : `exercise_version_id: await latestVersionId(supabase, exerciseId)`
  (colonne obligatoire) ;
- lire le contenu d'une fiche : la jointure `WORKSHEET_LINE_VERSION` (comme
  `scripts/fiches/regen-depuis-base.ts`).

⚠️ **Rangement dans l'arbre** (ADR 0019, 0041) : depuis `create-continuite-tspe.ts`, le script
pose la **catégorie** de chaque fiche et sa **notion** par `prepareClassification` puis
`applyClassification` (`src/lib/server/worksheets/worksheet-classification.ts`, titre composé
« Continuité · Entraînement technique », `custom_title` faux), et range chaque exercice dans
`exercise_classifications` (champ `subnotion` du `plan.json`, résolu par nom sous la notion ;
`null` = la notion seule). Les noms de l'arbre s'écrivent avec l'apostrophe droite (« encadrement
d'une solution ») : le script s'arrête en simulation si un nom n'est pas trouvé. Un nœud
**archivé** refuse tout rangement (« lecture graphique », archivée le 2026-10-10, est devenue une
étiquette) : le script ne lit que les nœuds non archivés. Les scripts
antérieurs ne rangent rien : les fiches restaient à ranger à la main.

### 2.6 Vérifier ce qui est en base

```bash
pnpm tsx scripts/fiches/regen-depuis-base.ts <sortie> <préfixe fiche 1> <préfixe fiche 2>
node scripts/fiches/compile-prod.mjs --polices-corrige <sortie>/*.typ
scripts/fiches/.venv/bin/python scripts/fiches/debord.py <sortie>
```

Puis versionner le script de création (branche → PR), et mettre à jour ce document (§ 1).

### 2.7 Corriger le générateur PDF

1. Test d'abord (rouge), dans `src/lib/ubumark/generators/__tests__/` (`typst-authoring-defects`,
   `pdf-lisibilite`, …).
2. Correctif, suites `ubumark` + `typst` vertes, `check:incremental`.
3. **Empreinte** de tout le contenu en base, `main` puis branche :
   ```bash
   pnpm tsx scripts/fiches/empreinte-typst.ts avant.json     # depuis main
   pnpm tsx scripts/fiches/empreinte-typst.ts apres.json     # depuis la branche
   pnpm tsx scripts/fiches/empreinte-typst.ts --compare avant.json apres.json
   ```
   Chaque changement doit s'expliquer par le correctif, et seulement par lui. Si aucun texte en
   base ne contient le défaut, « 0 changement » ne prouve rien : c'est le test qui prouve.
4. Recompiler les fiches existantes les plus exposées (`regen-depuis-base.ts`).

_Vérifié le 2026-12-08 (§ 2.1 à 2.7 : scripts, options, garde-fous, ADR 0011/0019/0041/0044, fonctions citées confrontés au code)._

---

## 2 bis. Fiches d'automatismes : séries figées de questions (ADR 0011)

Les automatismes passent par le **système de questions** (modèles paramétrés, corrigés
automatiquement, Automaths) ; la fiche en est tirée **figée par une graine** : même copie pour
toute la classe.

1. Modèles neufs : un JSON par modèle (camelCase, `testSpecs` obligatoires) dans
   `scripts/questions/<thème>/`, vérifié par `pnpm question:specs --file <json> --apercu 3`, puis
   créé en brouillon par `pnpm tsx scripts/create-questions.ts --dir <dossier> [--publier]`
   (`--mettre-a-jour` pour corriger un modèle encore en brouillon). Les modèles d'autres niveaux
   se réutilisent tels quels (pas de niveau ajouté).
2. Fiche : script sur le modèle de `scripts/create-automatismes-droites-1spe.ts` — chaque
   **série** est un exercice listant des (modèle, graine) ; `buildSerie`
   (`src/lib/worksheets/serie-automatismes.ts`) met les cases en pointillés et les réponses en gras
   au corrigé, et convertit chaque formule maison `~…~` / `~~…~~` en LaTeX `$…$` / `$$…$$` avec
   les fonctions déclarées par **le modèle de la question** (formule illisible : série refusée).
   L'exercice figé n'a donc pas de `generic_functions` : l'écran et le PDF ne relisent jamais une
   formule LaTeX avec la liste d'un exercice. **Relire les séries en simulation** et changer une
   graine qui tombe sur un cas limite (coefficient 0) ou sur une question déjà posée (refusé
   automatiquement). ⚠️ Deux modèles **différents** d'une même famille (lire / compléter un tableau
   croisé ; chemin / probabilités totales sur un arbre) tirent les **mêmes données** à graine égale,
   ce que le refus automatique ne voit pas : la graine 1 partout faisait livrer à une question les
   réponses d'une autre (lot « Probabilités »). Varier les graines dans une famille.
3. Vérifier comme au § 2.6 (`regen-depuis-base.ts`, compilation, débords, pages). Le corrigé se
   compile avec `compile-prod.mjs --polices-corrige`, sinon « current font does not support math ».

Un exercice figé ne suit plus son modèle : corriger un modèle ne corrige pas une fiche déjà créée.

_Vérifié le 2026-12-08 (commandes, options, `buildSerie`, `create-questions.ts`)._

### Rattacher un modèle aux points du programme

Dans la **page d'édition admin du modèle** (un choix par programme, parmi les points du nœud où le
modèle est rangé ou de sa notion ; modèle non rangé → « rangez d'abord ce modèle »). Les `grades`
d'un modèle publié se changent aussi là.

Le champ `"points"` des JSON (codes des anciens points du référentiel) est **abandonné** (arbre des
notions, étape 3) : `create-questions.ts` et `question:specs` refusent un fichier qui le porte, et
`link-template-points.ts` a été retiré. `create-questions.ts --mettre-a-jour` réécrit toujours le
contenu, la description, le délai et les `grades` d'un **brouillon** (comparés comme un ensemble) ; un modèle publié n'est
jamais touché.

_Vérifié le 2026-12-08 (page admin, refus de `points`)._

### Déclarer des fonctions dans un modèle (`shared.genericFunctions`)

Par défaut, seules f, g, h, u, v, w, F, G, H sont des fonctions : dans un modèle, `P(x)` ou
`C(q)` sont lus comme des **produits** et `P'(2)`, `C'(x)` ne se lisent pas du tout (erreur
rouge dans `~…~`, réponse de l'élève jamais comprise). Déclarer les lettres utilisées :

```json
"shared": { "genericFunctions": ["P", "C"] }
```

(éditeur : champ **Fonctions**, `P, C`). La liste **complète** les défauts (f reste une
fonction ; différence avec `generic_functions` d'un exercice, qui les remplace) ; dérivées
(`P'`, `P''`) et réciproque (`P^{-1}`) comprises. Une lettre par nom, ni `e` ni `i`, au plus 10.
Vaut pour tout le modèle : énoncé, choix, réponses attendues, correction (y compris les étapes
générées), réponse de l'élève, barème serveur, `testSpecs`, et la question figée dans une série
(`buildSerie` convertit ses `~…~` en LaTeX avec la liste DE SON modèle : `P` déclaré par un
modèle reste un produit dans `P(1+t)` d'une autre question de la série ; la série ne porte aucune
liste). Un motif `requiredForm` les lit aussi : `a:integer*C(b:integer)` reconnaît `3C(2)`.

Le contrôle de forme relit aussi la réponse avec ces fonctions : `P'(2)` tapé (ou saisi
`P'\left(2\right)` par MathLive) est juste sans `form: "off"` ; `P'(1+1)` a la bonne valeur
mais pas la forme attendue, comme pour toute autre réponse.

_Vérifié le 2026-12-08._

### Nettoyer les coefficients tirés (`shared.cleanCoefficients`)

Un modèle à coefficients tirés (`{{a}}x+({{b}})y+{{c}}=0`) affiche « 1x », « (-1)y », « +0 »
selon le tirage. Plutôt que d'exclure ±1 et 0 des tirages :

```json
"shared": { "cleanCoefficients": true }
```

(éditeur : case **Nettoyer les coefficients (1x → x, +0)**). Après le tirage, chaque formule
`$…$` / `$$…$$` en syntaxe maison de l'énoncé, de la correction (étapes, feedback), des choix de
QCM, et la réponse attendue des cases mathématiques (sans unité ; ni `intervalles`, ni vecteur,
ni matrice ; une droite paramétrique ligne par ligne) passent par 4
étapes du contrôle de forme : 0·x → 0, x + 0 → x, signes (`(-1)y` → `-y`, `- (-3)` → `+ 3`),
1·x → x. `1x+(-1)y+0=0` s'affiche `x - y = 0`, et la réponse attendue devient `x-y=0` (la
réponse juste de l'élève le reste ; aucun verdict ne change).

Jamais touchés : une fonction (`f(1)`, `P'(-3)`), une parenthèse ou un nombre qui suit une lettre
ou un × (`C(1)`, `x×(-7)`, `97,6×1` : seul le nombre écrit DEVANT un terme est un coefficient), le
signe d'un numérateur (`\dfrac{-10}{10}`), un + écrit (`+\infty`), une chaîne de calcul
(`r = -1 - (-4) = 3`), une relation qui deviendrait `x + 3 = x + 3`, une formule LaTeX d'auteur
illisible en syntaxe maison (`\begin{…}`, `f\left(1\right)`, et aussi `\ln(x)`, `\int`, `\mapsto`,
`\big[…\big]` : y construire les coefficients avec `{{if:…}}`, ou écrire `ln(x)` en syntaxe
maison) et le DSL des blocs `courbe / `figure.
Absente ou `false` : rien ne change. Les étapes générées (`generatedSteps`) partent de la formule
nettoyée (`x = 5`, pas `1x + 0 = 5`) ; une parenthèse devenue inutile disparaît (`(x+0)^2` →
`x^2`, `2(x+0)` → `2x` ; `C(x)` et `2(3)` restent) ; une réponse attendue écrite en LaTeX
(`x^2+{{b}}x\leqslant 2`) est nettoyée et reste en LaTeX (`x^2 + x \leqslant 2`).
Autour d'une exponentielle aussi : `{{k}}e^{{{a}}x}{{b;+}}` tiré avec k = 1, a = −1, b = −3
donne `e^{-x}-3`, et la bonne réponse de l'élève est juste. Plus besoin de `{{if:k==1|…}}` pour
éviter `1e^{…}`. Une puissance nulle n'est pas réduite : `e^{0x}` devient `e^0`, comme `x^0`
reste `x^0`.

Nom devant la formule : `$\mathcal{P} : {{a}}x+({{b}})y+({{c}})z+({{d}})=0$`, et de même `P :`,
`(P) :`, `(E) :`, `d :`, `\Delta :`, `\mathcal{P}\colon`, garde le nom tel qu'écrit et nettoie la
formule qui suit (`\mathcal{P} : -x + z = 0`). Plus besoin d'écrire le nom hors de la formule
(`$\mathcal{P}$ : $…$`). Seule une relation (`=`, `<`…) après le nom est concernée.

Corrigé (#701) : `{{c;+}}` avec c = 0 écrit désormais `+0` (plus « 1y0 », lu comme un produit),
que l'option retire ; `+{{c}}` et `+({{c}})` sont nettoyés de même.

_Vérifié le 2026-12-08._

### Pièges de l'écriture d'un modèle (relevés pendant les chantiers suites et exponentielle, 2026-10)

**Variable qui peut être négative, citée sans parenthèses** : `{{a}}` est remplacé par sa valeur
telle quelle (voulu : `{{a}}x{{b}}` avec b toujours négatif donne `2x-3`). Avec a = −3,
`{{a}}^2` → `-3^2` (lu −(3²)) et `2{{a}}` → `2-3` (produit lu comme une soustraction) ; dans une
formule LaTeX que la syntaxe maison ne relit pas, le texte reste tel quel (`5\times{{a}}` →
`5\times-3`, `x-{{a}}` → `x--3`). Relue en syntaxe maison, `x-{{a}}` s'affiche `x - (-3)` et
`2^{{a}}` `2^{-3}`. Écrire `{{a;()}}` (parenthèses si
négatif) ou `{{eval:…}}` ; terme signé : `{{a;+}}`. `pnpm question:specs` **avertit**
(« Avertissement : … », exemple de rendu sur un tirage réel) sans changer le verdict : formules
seulement (`$…$`, `~…~`, réponses attendues, formats), variable négative sur au moins un tirage ;
le produit implicite (collé à un chiffre, une lettre, `)`) n'est signalé que si la variable prend
aussi des valeurs positives.

Corrigés dans le moteur le 2026-10-02 (#616 et la PR `fix/pieges-generation`), ne plus
contourner : réponse attendue réduite à `e` ou `i` ; `{{eval:…}}` contenant e (rendu
`\exponentialE`, accepté comme e) ; nom de variable avec un chiffre (`u1`, `q2`) dans une
condition ; `{{b;+}}` / `{{b;()}}` sur une variable déclarée (= `{{eval:b;+}}`) ; et (PR
`fix/pieges-rendu`) `{{eval:sqrt(21/25)}}` / `{{eval:-sqrt(2)/2}}` rendus `\dfrac{\sqrt{21}}{5}` /
`-\dfrac{\sqrt{2}}{2}` (la bonne réponse de l'élève n'est plus « mauvaise forme ») ; dans le PDF,
`\lVert … \rVert`, `\lvert … \rvert`, `\perp`, `\parallel`, `\angle`, `\triangle`.

Corrigé dans le moteur le 2026-10-05 (branche `fix/trig-moins-eval-pi-ensembles`), ne plus
contourner : un multiple rationnel de π calculé par `eval` s'écrit comme au tableau —
`{{eval:m*\pi/12}}` donne `\dfrac{\pi}{6}` (m = 2), `\dfrac{5 \pi}{6}`, `-\dfrac{2 \pi}{3}`, `\pi`,
`2 \pi`, `0` (plus `\dfrac{1}{6} \pi`). Les variables `gcd` et les `{{if:u==1|…}}` des cartes de
trigonométrie ne sont plus nécessaires (elles restent justes). Une somme (`\dfrac{3}{2} \pi + 1`)
ou `π²` gardent leur écriture.

Corrigés dans le moteur le 2026-10-02 (branche `fix/pieges-generation-2`), ne plus contourner :
dans une condition, `a % 10 != 0` (= `mod(a, 10)`, l'opérande gauche est le produit qui précède),
`and` / `or` / `not` (= `&&` / `||` / `!(…)`, `not a = 1` nie toute la comparaison ; `!a = 1` est
désormais une erreur explicite) et `\pi` (`pi` nu y est refusé, comme dans `{{eval:…}}`) ; `sign()` dans `eval` et
dans une condition (−1, 0 ou 1) ; modificateurs enchaînés en plusieurs `;` (`{{eval:E;();d}}` =
`{{eval:E;d;()}}` = `{{eval:E;d,()}}`) ; tirage dont une variable ne se calcule pas (division par
zéro, `arccos(3/2)`) relancé comme une condition fausse, échec explicite après 100 essais ; variable
de plusieurs lettres valant un multiple de π dans `round(…)` / `cos(…)` ; `x_i`, `p_i`, `u_{i+1}`
dans un énoncé (un `i` en indice est un nom d'indice ; `1+i` reste l'unité imaginaire).

Corrigé dans le moteur le 2026-10-05 (branche `feat/moteur-regles-fraction-figure`), ne plus
contourner par une variable intermédiaire : une borne ou un opérande `{{eval:…}}` (ou `{{a+1}}`)
dans une règle de validation (`range` : `"max": "{{eval:floor(S/p1)}}"`, `divisor`, `multiple`,
`custom`…) est calculé à la génération ; avant, la règle refusait toute réponse.

Corrigés dans le moteur le 2026-10-03 (branche `fix/regle-negatif-inegalite`), ne plus
contourner : dans une règle de validation (`custom`, `range`, `divisor`, `multiple`,
`equation_root`, `equivalent`), une variable négative ou une expression est substituée entre
parenthèses (`answer^2 + {{p}} < {{q}}*answer` avec p = −3, `{{p}}^2` vaut p²) ; `({{p}})` reste
accepté ; `cleanCoefficients` nettoie une inégalité écrite en LaTeX (`\leqslant`, `\geqslant`,
`\leq`, `\geq`, `\le`, `\ge`, `\neq` : `x^2+1x\leqslant2` → `x^2 + x \leqslant 2`, `\le` / `\leq`
rendus `\leqslant`) avec les mêmes gardes (chaîne `0\leqslant x\leqslant 2` laissée telle quelle,
chaque membre garde sa valeur) ; rien à nettoyer : le texte d'auteur reste intact.

Corrigés dans le moteur le 2026-10-03 (branche `fix/rendu-ensembles`), ne plus contourner :
dans le PDF, une commande collée à la suivante (`\mathbb{N}\subset\mathbb{Z}`, `𝔻\subset`,
`x\in𝔻`, `a\cdot{b}`, `\alpha2`) ne fait plus échouer la fiche ; `\mathbb{X}` pour toute lettre
(`\mathbb{D}` = 𝔻) ; `\not\subset`, `\nsubset`, `\not\subseteq`, `\nsubseteq`, `\not\supset`,
`\not\in`, `\ni`, `\not=`, `\neg` / `\lnot`, `\wedge` / `\land`, `\vee` / `\lor`,
`\complement`, `\operatorname{Card}` ; à l'écran comme au PDF, une formule réduite à `$𝔻$`
(caractère hors du plan de base) n'est plus coupée en deux caractères cassés.

Corrigés dans le moteur le 2026-10-03 (branche `fix/generation-auteurs`), ne plus contourner :
condition `a<-1` (= `a < -1`, l'espace n'est plus nécessaire ; dans un `~…~`, écrire toujours
`k< -3`) ; `{{if:condition|alors|sinon}}` dans une réponse attendue et dans l'expression d'une
variable, imbriqué ou non (`{{if:a>0|{{if:b>0|1|2}}|3}}`) — une condition qui ne porte pas sur
les variables y est une erreur explicite ; variable dont la valeur est une formule citée dans
une autre (`N = T/g` avec T = « 11\*11-3 » → `(11*11-3)/2`, parenthèses seulement quand le sens
l'exige ; `{{eval:…}}` reste nécessaire pour un NOMBRE) ; raccourci `{{b;();d}}` = `{{eval:b;();d}}`
(plusieurs modificateurs) ; faute d'écriture dans une variable (fonction ou lettre inconnue,
syntaxe, variable non déclarée) : la génération échoue au premier tirage avec son message, au
lieu de 100 relances ; une division par zéro ou un `arccos` hors domaine restent relancés ;
`cleanCoefficients` (étapes générées, `\leqslant` en réponse, `(x+0)`) et `genericFunctions`
(motifs `requiredForm`) : voir les deux sections ci-dessus.

Corrigés dans le moteur le 2026-10-03 (branche `fix/figures-pdf`), ne plus contourner :
`\iff\ &` (et tout `\ ` avant un `&`, en fin de ligne, suivi d'un retour à la ligne, ou dans un
`cases`) ne fait plus échouer la fiche ; nom de point ou d'objet en lettre grecque (`Ω`, `α`…`ω`,
`Α`…`Ω` ; `π` seul est la constante, comme `\pi`, et n'est jamais un nom) ; `texte(…, "n⃗")` (flèche
combinante U+20D7, aussi ←⃖, ↔⃡) dessine la lettre en italique surmontée de la flèche, à l'écran
comme au PDF ; `forme="croix"` / `"cercle"` / `"carre"` dessinés à l'écran comme au PDF (une forme
inconnue est une erreur) ; au PDF, un objet qui dépasse de la `fenetre:` (cercle, droite, segment,
arc, polygone) est découpé au cadre comme à l'écran, le repère, les noms et les textes restant
entiers (un nom de point hors de la fenêtre est omis).

Corrigés dans le moteur le 2026-10-03 (branche `feat/reponse-vecteur-premier`), ne plus
contourner : **vecteur colinéaire** — une case `answerKind: "vecteur"` reçoit le vecteur entier
(`(2;-3)` ou en colonne) et, avec `vectorMode: "colineaire"`, accepte tout vecteur colinéaire non
nul (vecteur normal, directeur) ; ne plus imposer une coordonnée ni demander deux cases (voir
« Case vecteur » ci-dessous) ; **`isPrime(…)`** utilisable dans une règle `custom` (voir
« Plusieurs bonnes réponses »).

Corrigés dans le moteur le 2026-10-03 (branche `feat/trous-dans-tableau`), ne plus contourner :
un trou dans une cellule de tableau (`| $P(X=x_k)$ | $0{,}2$ | $?$ |`, ou `{{blank:N}}` en texte)
est saisissable comme dans un paragraphe : numéroté dans l'ordre d'écriture (cellules de gauche à
droite, ligne après ligne, puis la suite de l'énoncé ; un tableau `:table-h` s'affiche transposé
mais garde cette numérotation), Tab passe à la case suivante dans l'ordre affiché, états juste /
faux par case, case « ? » en flash, réponse affichée en correction ; sur téléphone le tableau défile
dans son cadre. Au PDF, la cellule montre « …… » et le corrigé la réponse en gras.

Corrigés dans le moteur le 2026-10-04 (branche `fix/eval-puissance-binomial`), ne plus
contourner : **puissance d'une fraction à exposant calculé** — `{{eval:(2/3)^(n-k)}}`,
`{{eval:(1-1/q)^(n-1)}}`, `{{eval:((n-1)/n)^(n-1)}}` sortaient non calculés
(`\left(\dfrac{2}{3}\right)^{4-3}`) ; ils rendent la fraction exacte (`\dfrac{8}{27}`), un
exposant négatif aussi (`(1/2)^(1-n)` → `8`). Plus besoin d'une variable d'exposant (`h = n-k`).
Un exposant non entier donne la racine simplifiée (`(2/3)^(1/2)` → `\dfrac{\sqrt{6}}{3}`). **`factorial(n)`
et `binom(n, k)`** dans `eval` et dans une condition (noms anglais, comme `gcd`, `mod`, `sign`) :
`{{eval:factorial(5)}}` = 120, `{{eval:binom(n,k)*(2/3)^k*(1/3)^(n-k)}}` = `\dfrac{8}{81}`
(n = 4, k = 1) — plus de chaîne de `{{if}}` pour un coefficient binomial. `n` entier naturel
(sinon, dans une variable `eval:`, le tirage est relancé, puis échec explicite ; dans un
`{{eval:…}}` d'énoncé ou de réponse, la génération échoue aussitôt) ; `binom(n, k)` vaut 0 hors de 0 ⩽ k ⩽ n ;
résultat limité aux entiers exacts (≤ 2⁵³ − 1 : `factorial(18)` au plus, `binom(50,25)` passe,
`binom(60,30)` est refusé). Dans l'énoncé, `\binom{ {{n}} }{ {{k}} }` reste l'écriture LaTeX.
Depuis le 2026-10-05, `n!` et `\binom{n}{k}` se lisent aussi dans une réponse d'élève ou une
attendue, et `factorial(n)` / `binom(n, k)` s'affichent `n!` / `\binom{n}{k}` (plus
`factorial\left( n \right)`). Carte de dénombrement : `"acceptCombinatorialNotation": true` sur
la case pour que `\binom{32}{5}` ou `\frac{10!}{7!}` soit juste (sinon : calcul non effectué),
jamais sur une consigne « Calcule $\binom{n}{2}$ ». En syntaxe maison, `x!=3` est `x ≠ 3` ; entre dollars dans une question, c'est `x! = 3`.
Détail : `docs/systeme/mathast/convention-equivalence.md` (§ Notation combinatoire).

Toujours vrai :

- **`{{eval:…}}` ne calcule que des NOMBRES** : une expression en x (`{{eval:a*cos(x)}}`) fait
  échouer la génération (« Cannot evaluate: free variables: x »). Écrire l'expression avec des
  coefficients tirés, ou une variation par valeur.
- **π s'écrit `\pi` dans un calcul** (`{{eval:cos(p*\pi/d)}}`, `conditions`, variable `eval:…`) :
  `pi` nu se lirait p × i, il est refusé (« écris \pi »). `pnpm tsx scripts/inventaire-pi-nu.ts
<dossier>` les repère dans des modèles JSON.
- **Pas d'opérateur ternaire** dans `eval` (`a>0?1:3` → « Unexpected token ») : `2-a/abs(a)`.
- **Bloc ```trig** : les étiquettes sont écrites dans [0 ; 2π[ par défaut (−π/6 devient
  « 11π/6 ») ; pour un intervalle d'étude ]−π ; π], ajouter `mesures: principales` (preset,
  `angles:`, solutions et bornes étiquetées ; les points ne bougent pas). `equation:` lit une valeur
  non remarquable écrite avec une fonction : `cos(x) = cos(pi/5)`, `sin(x) > sin(2*pi/7)`, précédée
  au plus d'un moins : `sin(x) < -sin(4*pi/12)` (= `sin(-4*pi/12)`). Une borne
  d'arc n'est étiquetée que si elle figure dans le preset ou `angles:`.
- **Variable nommée `e` ou `i`** : c'est la constante (Euler, imaginaire). Ne jamais nommer ainsi.
- **Virgule décimale en dur** dans une formule (`0,1\times`) : la virgule nue est une ponctuation
  (espace après, à l'écran comme dans le PDF : « 0, 1 × 0,3 ») et reste une virgule dans un document
  anglais (« 0, 1 × 0.3 »). Écrire `{{eval:1/10;d}}` (virgule ou point selon la langue) ; `0{,}1`
  s'affiche bien en français mais reste une virgule en anglais (décision du 2026-09-25).
- **Écart-type attendu** `\frac{\sqrt{21}}{5}` : `\sqrt{0,84}` est « mauvaise forme » → annoncer la
  forme dans l'énoncé ; une valeur arrondie demande `precision`. Une réponse avec trop de
  décimales dont l'arrondi redonne l'attendu (`1,136` pour `1,14`) est « mauvaise forme » (0 point,
  spec : `bad_form` + `constraintViolations: ["rounding"]`) ; si son arrondi ne redonne pas
  l'attendu (`1,131`), elle est « incorrect ». Dans les deux cas, le message « Arrondis au
  centième. » s'affiche sous la case. Une troncature au bon nombre de décimales (`1,13`) est
  « incorrect », sans ce message. Même règle avec `orderIndependent` (une réponse exacte est
  appariée avant une réponse trop précise).
- **QCM et cases dans un même modèle** : corrigé par la case choix (bloc ` ```choix `, chantier
  figure-et-choix) — toute question est à cases, un choix est une case comme une autre
  (`blanks[i]`) et voisine avec des cases mathématiques.
- **Bloc ```figure** : repère avec `axes: oui` et `grille: oui` dans l'en-tête (pas 1 ;
  `grille: 2`, `graduations: 2`, `graduations: non` — voir `docs/systeme/geometrie/dsl-builtins.md`) ;
  sans ces clés, ni axes ni grille. `O = point(0, 0)` remplace le « O » de l'origine. Nom d'un point : `etiquette="bas-gauche"` (8
  directions `haut`, `bas`, `gauche`, `droite`, `haut-gauche`, `haut-droite` — défaut —,
  `bas-gauche`, `bas-droite` ; `"aucune"` masque le nom seul), sur `point(…)` comme sur tout point
  construit (`milieu`, `intersection`, `projection`…) ou après coup avec `style(A, etiquette=…)` ;
  plus de `masque(A)` + `texte` (corrigé le 2026-10-02 : le nom restait en haut à droite).
  Coordonnée calculée : `{{eval:x;d}}` (`texte({{eval:P1x;d}}, …)`) — sans `;d`, une valeur non
  entière s'écrit en LaTeX (`\dfrac{…}{…}`, `\sqrt{…}`), que la figure ne lit pas. Un
  `texte(x, y, "…")` est CENTRÉ sur `(x, y)` à l'écran comme au PDF ; `ancre="bas-gauche"` pose son
  coin bas-gauche sur `(x, y)`. Nombre dans un texte : l'écrire avec un POINT (`texte(3, 0.8, "0.3")`,
  `"0.{{p}}"`) ; affiché « 0,3 » en français, « 0.3 » en anglais, écran et PDF (2026-10-05) — une
  virgule en dur reste une virgule dans les deux langues. Pointillés `trait="pointilles"` / `"tirets"` (alias
  `style="pointille"`). `point(…, visible=faux)` = point masqué, utilisable dans les constructions.
- **Case équation avec `requiredForm: "centre-rayon"`** : un multiple de l'équation est
  `bad_form` (0 point), pas `unoptimal_form` (½) comme sans forme imposée.
- **Coefficients d'une équation** : `{{a}}x{{b;+}}y{{c;+}}` affiche « 1x », « -1y », et « 1y0 » si
  c = 0 → `shared.cleanCoefficients: true` (ci-dessus ; `{{c;+}}` écrit `+0` depuis #701, que
  l'option retire). Ne plus exclure ±1 et 0 des tirages pour ce seul motif.
- **`\vec` ou `\overrightarrow` dans la formule d'une case** : `$\vec{n}=?$` ou
  `$\vec{n}\begin{pmatrix}?\\?\end{pmatrix}$` n'affiche AUCUNE case à l'élève (le parseur mathAST
  ne connaît pas `\vec` : la formule est rendue statique — mesuré le 2026-10-03, test
  `FillBlanksInput-vector-keyboard`). Mettre la case seule dans sa formule :
  `un vecteur normal $\vec{n}$ : $?$`.
- **QCM et réponse « intervalles »** : corrigé par la case choix — un bloc ` ```choix ` voisine
  avec une case `answerKind: "intervalles"`, et le mélange se règle par bloc (`melanger: oui|non`),
  plus pour tout le modèle.

_Vérifié le 2026-12-08 (pièges jusqu'à « Règles d'écriture qui évitent un défaut » exclu)._

Règles d'écriture qui évitent un défaut :

- Indice variable dans un **corrigé** : `u_{ {{a}} }`, jamais `u_{{a}}` (énoncé comme corrigé, une
  formule `$…$` simple est renormalisée en `u_{10}`, mais une formule que le moteur ne relit pas,
  `$\displaystyle u_{{a}}$` par exemple, garde `u_10`, rendu « u₁0 » pour 10).
- Une spec `bad_form` / `unoptimal_form` liste ses `constraintViolations`, sinon elle est rouge.
- Case de l'énoncé : `$x=?$` (le `?` devient la case).
- Décimal exact accepté (3,5 pour 7/2) : option de case `acceptDecimal`. Probabilité ou coefficient où la fraction est aussi légitime que le décimal :
  attendue écrite EXACTE (`\frac{2}{5}`, jamais `0.4`) + `acceptDecimal` → fraction et décimal
  exact justes, arrondi faux ; aucune règle ne rend une fraction juste pour un décimal attendu
  (cartes `graphes-matrices-expertes/` B-12 à B-14). Ensemble de solutions : case `answerKind: "intervalles"`. Intervalle de croissance,
  de décroissance, de convexité : ajouter `"openableBounds": true` (case ou `blankDefaults`) —
  l'élève peut OUVRIR une borne finie fermée (`]2;+\infty[` pour `[2;+\infty[`), jamais fermer
  une borne ouverte ; JAMAIS pour l'ensemble de solutions d'une inéquation. Specs conseillées :
  « borne ouverte → correct » et « borne fermée à tort → incorrect »
  (`docs/systeme/mathast/convention-equivalence.md`, § Réponse « intervalles »).
- Nombres complexes (`docs/systeme/mathast/convention-equivalence.md`, § Nombres complexes) : « donne UN
  argument de z » → `"angleModulo": "2pi"` (case ou `blankDefaults` ; éditeur : « Angle juste à
  2π près ») : `-\frac{7\pi}{4}` juste pour `\frac{\pi}{4}`, `\frac{\pi}{4}+2\pi` de mauvaise
  forme ; sans l'option, l'argument principal est exigé. « Donne la forme exponentielle de z » :
  UNE case, `"requiredForm": "exponentielle"` (re^{iθ}, r > 0, argument libre, valeur par la
  formule d'Euler) ; forme algébrique exigée : `"requiredForm": "algebrique"`. Sans forme exigée,
  exponentielle et algébrique sont deux formes (« pas sous la forme demandée »). Ensemble de
  solutions dans ℂ : case `answerKind: "intervalles"` avec un ensemble fini (`\{1+i;1-i\}`).
- Plusieurs bonnes réponses (contre-exemple à « pour tout réel x, x² > x ») : case
  `rulesSuffice: true` + règle (`{ "type": "custom", "expression": "answer^2 <= answer" }`).
  Réponse juste dans un ensemble (« donne un k tel que f(x) = k ait exactement 2 solutions ») :
  `{ "type": "ensemble", "ensemble": "]-1;0[ \\cup ]2;3[" }`, variables en `{{m}}`, valeurs exclues
  par `\\setminus \\{…\\}` ; `description` = message de l'élève (sans elle, en `rulesSuffice`, le
  retour ordinaire d'une réponse fausse ; « Cette valeur ne convient pas. » seulement pour une
  règle qui n'est qu'une condition préalable ; jamais les bornes). Une réponse en racine reste
  refusée (forme) en `rulesSuffice`.
  `isPrime(expr)` y vaut 1 si expr est un entier premier, 0 sinon (non entier, < 2) : contre-exemple
  à « n² + n + 41 est toujours premier » → `"isPrime(answer^2+answer+41) == 0"` ; seul,
  `"isPrime(answer)"` (non nul = vrai). Au-delà de 10^12, règle non évaluable : réponse fausse
  (« Impossible de vérifier ta réponse. » affiché seulement hors `rulesSuffice`). Règles seulement : pas dans `{{eval:…}}` ni dans une
  condition (autre évaluateur). Un
  nombre simple OU une fraction (`\frac{1}{2}`, `-\frac{3}{4}`) y est accepté, valeur exacte jugée
  par les règles ; fraction à simplifier (`\frac{2}{4}`, `\frac{-3}{4}`) → `unoptimal_form`
  (`reducedFractions`), calcul non effectué (`1-1`) → `bad_form` (décision du 2026-10-03). Avec
  `precision`, seul un nombre simple reste admis.
- Racine simplifiable (`\sqrt{12}` pour `2\sqrt{3}`, `\sqrt{49}` pour 7) : `unoptimal_form`
  (½, contrainte `reducedRadicals`, « La racine peut être simplifiée. », décision du 2026-10-04).
  Spec : `constraintViolations: ["reducedRadicals"]`. Exercice dont l'objet est de réduire ou de
  trouver la racine : `"constraints": { "reducedRadicals": "strict" }` dans `options` du modèle
  (`bad_form`, violations `reducedRadicals` et `form`).
- Commande LaTeX suivie de `e` : laisser l'espace (`\geqslant e^{…}`) ; collé, `\geqslante` fait
  échouer tout le PDF.
- Titre de modèle = texte brut : pas de `e^(kx)`, écrire en mots ou en exposants Unicode (`eᵏˣ`).

Équation attendue (`y=x+1`) : `y=1+x` est juste (#622) ; `x+1=y` (membres échangés) est jugé
« mauvaise forme », **décision de David du 2026-10-02** (on attend l'équation réduite `y = mx + p`).
Une valeur recopiée derrière « x = » (`x=\frac32`) est jugée sur la valeur (#624).

**Case « équation » (droite, cercle — 2026-10-03).** Sans marquage, une équation est comparée comme
une ÉCRITURE : pour `2x-y+1=0`, `y=2x+1` ou `4x-2y+2=0` sont « faux ». Pour juger l'ensemble de
points, marquer la case `answerKind: "equation"` (ou `blankDefaults`, case « Réponse : équation »
de l'éditeur) :

```json
{ "expectedAnswer": "{{a}}x-y+{{b}}=0", "answerKind": "equation" }
{ "expectedAnswer": "(x-{{a}})^2+(y-{{b}})^2={{r2}}", "answerKind": "equation", "requiredForm": "centre-rayon" }
```

- droite : toute équation proportionnelle est juste (`y=2x+1`, `-2x+y-1=0`, `x-4=0` et `2x=8`
  pour `x=4`, fractions comprises) ;
- cercle (degré 2) : forme développée ou centre-rayon (`3^2` ou `9`), membres échangés ou signes
  changés, sont justes (coefficient de x² égal à ±1) ; un multiple (`2x^2+2y^2…`) vaut ½ avec
  « Simplifie l'équation : le coefficient de x² doit valoir 1. ». L'attendue peut être écrite avec
  n'importe quel multiple, elle est ramenée au coefficient 1 (x², sinon y², sinon le premier terme
  de plus haut degré) ;
- forme exigée (`requiredForm`) : `reduite` (y = mx + p, ou x = c ; `x+1=y` refusée),
  `cartesienne` (ax + by + c = 0, membre droit 0), `centre-rayon` ; juste mais autre forme →
  `bad_form` (spec : `constraintViolations: ["form"]`, comme pour un cercle à simplifier) ;
- espace (2026-10-04) : attendue en x, y, z → plan jugé comme une droite (`2x-y+3z=4` juste pour
  `2x-y+3z-4=0`, `cartesienne` = membre droit 0), sphère comme un cercle
  (`(x-a)^2+(y-b)^2+(z-c)^2=r^2` avec `centre-rayon`, multiple → ½) ; une réponse en z dans une
  case du plan repéré est fausse, avec un message ;
- une attendue qui n'est pas une équation polynomiale en x, y (et z) fait échouer les specs du modèle.
  Règle complète : `docs/systeme/mathast/convention-equivalence.md` (§ Réponse « équation »).

**Case « vecteur » (2026-10-03).** Le vecteur dans UNE case, coordonnées exactes comparées
exactement (fractions, racines) ; option `vectorMode` (case ou `blankDefaults` ; éditeur : cases
« Réponse : vecteur » et « Vecteur : tout vecteur colinéaire non nul est juste ») :

```json
{ "expectedAnswer": "({{a}};{{b}})", "answerKind": "vecteur", "vectorMode": "colineaire" }
{ "expectedAnswer": "\\begin{pmatrix}{{eval:xb-xa}}\\\\{{eval:yb-ya}}\\end{pmatrix}", "answerKind": "vecteur" }
```

- l'élève écrit `(2;-3)` (clavier physique ; la virgule `(2,3)` est une virgule DÉCIMALE → faux,
  avec le message « Écris un vecteur : … point-virgule ») ou utilise l'onglet « Vecteur » du clavier
  virtuel (colonne à 2 ou 3 coordonnées, `(□;□)`, flèche droite pour passer à la coordonnée
  suivante) ; dimension 2 ou 3 ;
- `exact` (défaut) : mêmes coordonnées ; `colineaire` : tout multiple non nul est juste
  (`(-4;6)` pour `(2;-3)`, sans ½), le vecteur nul est faux avec un message ;
- vecteur juste : chaque coordonnée est ensuite jugée comme une case ordinaire (2026-10-04) —
  en `exact`, contre la coordonnée attendue (`(\frac{2}{4};3)` pour `(\frac{1}{2};3)` : juste avec
  « La fraction peut être simplifiée », `unoptimal_form` ; `(0.5;3)` : `bad_form`) ; en
  `colineaire`, la valeur est libre, seules les contraintes d'écriture restent (fraction
  simplifiable). Écrire l'attendue en LaTeX (`\frac{1}{2}`, pas `1/2`, sinon `\frac{1}{2}` est
  jugé de mauvaise forme, comme dans une case) ; pas de `requiredForm` ; specs : `correct`,
  `incorrect`, `unoptimal_form`, `bad_form` ;
- attendue illisible, de dimension ≠ 2 ou 3, ou nulle en mode `colineaire` → specs rouges.
  Règle complète : `docs/systeme/mathast/convention-equivalence.md` (§ Réponse « vecteur »).

**Case « matrice » (2026-10-05).** La matrice entière dans UNE case, câblée comme la case
« vecteur » (case ou `blankDefaults` ; éditeur : case « Réponse : matrice ») :

```json
{
	"expectedAnswer": "\\begin{pmatrix}{{eval:a1*b1+a2*b3}}&{{eval:a1*b2+a2*b4}}\\\\{{eval:a3*b1+a4*b3}}&{{eval:a3*b2+a4*b4}}\\end{pmatrix}",
	"answerKind": "matrice"
}
```

- l'élève utilise l'onglet « Matrice » du clavier virtuel (montré pour cette case SEULEMENT) :
  gabarits 2 × 2, 3 × 3, colonne, ligne, puis « + ligne » / « + colonne » (4 × 4 et plus) ;
  flèche droite pour passer au coefficient suivant ; `pmatrix`, `bmatrix` et `A=`, `A^{-1}=`
  devant sont lus ;
- dimensions d'abord : une mauvaise taille est fausse avec « La matrice attendue a 2 lignes et
  2 colonnes. » ; lignes de longueurs différentes, case du gabarit vide : faux avec un message ;
- facteur devant la matrice (`\frac{1}{5}\begin{pmatrix}…`, inverse ; décision du 2026-10-06) :
  facteur × matrice comparé à l'attendue ; juste → `unoptimal_form` + `form`, « Distribue le
  facteur dans la matrice. » ; faux sinon (spec conseillée, cf. B-08) ;
- `acceptDecimal` de la case vaut pour chaque coefficient : attendue exacte (fractions) →
  décimal exact juste (matrice de transition, B-12) ;
- coefficients comparés PAR VALEUR (exactement : `1+1`, `\frac{4}{2}` valent 2), puis chaque
  coefficient jugé comme une case ordinaire contre le coefficient attendu (`\frac{4}{2}` pour 2 :
  `unoptimal_form` + `reducedFractions` ; `0.6` pour `\frac{3}{5}` ou `1+6` pour 7 : `bad_form` +
  `form`, sauf `acceptDecimal`) — specs : ajouter `constraintViolations` ;
- un produit dans le mauvais ordre (BA) n'a pas de message propre : il est faux ;
- attendue illisible, non rectangulaire, de dimension > 6 ou à coefficient non défini → specs
  rouges. Règle complète : `docs/systeme/mathast/convention-equivalence.md` (§ Réponse « matrice »).
- **Matrice à trous dans un énoncé** (`$A^2=\begin{pmatrix}?&?\\?&?\end{pmatrix}$`) : une case
  par coefficient, affichées même quand la matrice a plusieurs colonnes ou pas de `\vec` devant.

**Cases « primitive » et « solution-ed » (2026-10-04).** Une primitive, ou une solution d'équation
différentielle, dans UNE case, jugée par le calcul et jamais par comparaison au texte attendu ;
champs dans la case ou dans `blankDefaults` (éditeur : cases « Réponse : primitive d'une
fonction » et « Réponse : solution d'une équation différentielle », avec leurs champs) ; les
variables tirées sont résolues dans `integrand`, `interval`, `equation`, `initial` :

```json
{ "expectedAnswer": "x^{{n}}", "answerKind": "primitive", "integrand": "{{n}}x^{{eval:{{n}}-1}}" }
{ "expectedAnswer": "\\ln(x)", "answerKind": "primitive", "integrand": "\\frac{1}{x}", "interval": "]0;+\\infty[" }
{ "expectedAnswer": "Ce^{2x}+3", "answerKind": "solution-ed", "equation": "y'=2y-6", "solutionMode": "generale" }
{ "expectedAnswer": "e^{2x}+3", "answerKind": "solution-ed", "equation": "y'=2y-6", "initial": "y(0)=4" }
```

- primitive : juste si la dérivée de la réponse vaut `integrand` ; à une constante près (`x^3+5`,
  `x^3+C`, `x^3+\lambda` : toute lettre autre que `variable`, sauf e, i, π, est une constante) ;
  la dérivée de f au lieu d'une primitive est fausse avec « C'est la dérivée de f, pas une
  primitive. » ; `interval` (facultatif) : la réponse doit y être définie (`\ln(-x)` pour 1/x sur
  ]0;+∞[ est faux, `\ln|x|` juste) ; `variable` : défaut `x` ;
- solution-ed : `y` ← réponse, `y'` ← sa dérivée, les deux membres de `equation` doivent être
  égaux pour tout x (1er ordre seulement ; `y'`, `y'(x)`, `y(x)` lus ; `function` : défaut `y`) ;
  une constante écrite est essayée avec 3 valeurs ; `solutionMode: "generale"` exige une
  constante qui compte (`5e^{2x}` pour y' = 2y : faux, « C'est une solution particulière : il
  manque la constante. ») ; `"une"` (défaut) accepte toute solution ; `initial` (mode `une`
  seulement) doit être vérifiée ; préfixe `y=` / `F(x)=` toléré ;
- réponse juste : écriture jugée comme une case ordinaire comparée à elle-même (`\frac{3x^3}{3}` :
  « La fraction peut être simplifiée », `unoptimal_form`) ; specs : `correct`, `incorrect`,
  `unoptimal_form`, `bad_form` ;
- `integrand` ou `equation` absent → la génération échoue ; attendue qui n'est pas une primitive
  (ou une solution, générale en mode `generale`), équation illisible ou du 2d ordre, condition
  initiale en mode `generale` → specs rouges. Règle complète :
  `docs/systeme/mathast/convention-equivalence.md` (§ Réponse « primitive » / « solution-ed »).

Corrigés dans le moteur (ne plus contourner) : `\frac{x^3}{3}` et `\frac{1}{3}x^3` (et
`\frac{-x^2}{4}`, `-\frac{1}{4}x^2`) sont une seule forme dans une case ordinaire, une fraction
simplifiable restant perfectible (2026-10-04) ; `\ln|x|` a la forme de `\ln(x)` quand
`options.answerAssumptions` déclare x > 0 (2026-10-04) ; `\ln 9` et `2\ln 3` (et `\ln 8` /
`3\ln 2`, `\ln\frac{1}{2}` / `-\ln 2`, `3\ln 4` / `\ln 64`) sont une seule forme : plus besoin
de `form: "off"` pour eux (2026-10-04 ; `\ln 6` / `\ln 2+\ln 3` et `\ln\frac{4}{3}` /
`\ln 4-\ln 3` restent deux formes) ; `\frac{1}{e^2}` et `e^{-2}` (et `\frac{3}{e^2}` /
`3e^{-2}`, `\frac{1}{e}` / `e^{-1}`, `\frac{1}{e^{2x}}` / `e^{-2x}`) sont une seule forme : plus
besoin de `form: "warn"` pour eux (2026-10-04 ; `\frac{e^3}{e^5}` / `e^{-2}` restent deux formes) ; notations `\exp`, `\exponentialE`, `\mathrm{e}`
(#616) ; `(x+1)/e^x`, `e×e`, `(e²)ⁿ` (#618) ; `\textcolor{#…}` dans le PDF (#602) ; tableau à
cellules `{{…}}` dans un énoncé, `\dots`, bloc de code sous « 10. » (#609) ; courbe, tableau, code
et liste dans l'énoncé d'une question à trous (#607).

_Vérifié le 2026-12-08 (de « Règles d'écriture qui évitent un défaut » à la fin des pièges)._

## 3. Choix faits avec David

- **Fiches les plus complètes possible** : elles incluent les exercices existants du thème, sans
  les modifier (ils restent aussi dans leurs fiches d'origine). Ne jamais modifier une fiche ou un
  exercice publié de David sans son accord.
- **Brouillons** (`status: draft`) : David relit et publie.
- **Thème** : un par chapitre du programme (`Suites`, `Variables aléatoires`, `Géométrie
repérée`…). Les titres d'exercices sont uniques par thème (« Bilan technique » existe dans chacun).
- **Hors programme** (nouveau programme, 2026-09-25) : dans les brouillons, un exercice entièrement
  hors programme va dans une section « Pour aller plus loin (terminale) » ; une question hors
  programme dans un exercice au programme est réécrite (#440, #441).
- **Anglais** : britannique scolaire ; titres d'exercices non traduits ; la **langue du document**
  décide du séparateur décimal : point en anglais, virgule en français (#448).
- **Lisibilité PDF** (« variante E ») : fraction et vecteur en colonne de premier niveau d'une
  formule du texte en taille normale (#436, #451).
- Numérotation affichée : **1) a) i)** (le markdown s'écrit `1.` puis `   a.`) ; une liste plate : 1) 2) 3)
  (2026-10-18 ; a) 1) i) du 2026-09-23 au 2026-10-18 : les renvois « question b) 2) » écrits
  dans cette période se lisent désormais « question 2) b) »).

_Vérifié le 2026-12-08._

---

## 4. Notation : ce qui marche (vérifié à l'écran et dans le PDF)

- `~…~` (notation maison) pour les calculs ; `$…$` (LaTeX) pour le reste : vecteurs
  (`$\overrightarrow{AB}$`, `$\vec{n}\begin{pmatrix}a\\b\end{pmatrix}$`), points
  (`$A(2\,;-1)$`), ensembles, intervalles, primes sur une autre lettre que f, g, h, u, v, w, F, G, H.
- `~…~` refuse : grec **sans** antislash (`~alpha~` = a·l·p·h·a), `\neq`, `\geq` (`>=` passe),
  `\mapsto`, les primes hors f, g, h, u, v, w, F, G, H (sauf fonctions déclarées : § 2 bis,
  `genericFunctions`), `k<-3` (écrire `k< -3`). Grec majuscule (`\Delta`, `\Omega`) : corrigé,
  accepté depuis #942.
- **Décimaux : toujours avec un point** (`~0.3~`, `$0.3$`), dans les deux langues. Jamais `0{,}3`
  (resterait une virgule en anglais).
- Jamais de crochet `[` `]` dans le texte brut (segment : `$[AB]$`, et pas dans un titre).
- Listes : `1.` seul sur sa ligne puis `   a. …` ; jamais « 1. a. texte ». Renvois : « question c) 1) ».
- Calcul sur plusieurs lignes : `$$\begin{align*} A &= B \\ C &= D \end{align*}$$` au-delà de
  ~35 caractères ou de 2 « = » ; jamais de `\quad`.
- Tableaux markdown : formules des cellules en `$…$` uniquement ; au plus 6 colonnes de valeurs.
- Arbre pondéré : bloc ` ```probtree ` (une branche par ligne, `étiquette:probabilité`, enfants
  indentés de 2 espaces ; étiquette indicée `G_1`, mot en texte droit) ; 3 épreuves au plus en arbre complet ; sous une sous-question, indenter
  le bloc de 6 espaces.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks (`` `moyenne(n)` ``).
- **Illustrations** (2026-10-12) : schémas SVG dessinés à la main, convertis en PNG de 1 200 px
  (Chromium headless de Playwright), fond blanc, version `-en.png` dès qu'il y a du texte ; envoyés
  dans le bucket `exercise-images` (`<id de David>/va-*.png`) par le script de la fiche. Dans le
  texte : `![alt](URL){size=large align=center}` — à `size=medium` (50 % d'une colonne) le texte
  d'un schéma tombe à 3-4 pt imprimé. Une image d'énoncé ne donne aucune réponse ; un graphique
  qui en donne une va au corrigé. Diagrammes et courbes : blocs natifs ` ```barres `,
  ` ```courbe `, ` ```simulation ` (pas d'image). Variable aléatoire : lettre parlante (S somme,
  G gain), jamais P, E ou V.
- **Couleurs** des blocs ` ```figure `, ` ```courbe `, des diagrammes (` ```barres `,
  ` ```histogramme `, ` ```frequences-cumulees `, option `couleur:`), ` ```line ` (droite
  graduée : `points: A=2 bleu`, `segments: [1, 3] vert`) et ` ```trig ` (`color: rouge`) : écrire un
  **nom** de la palette commune (bleu, rouge, vert, orange, violet, jaune, cyan, marron, rose,
  gris, noir, blanc), ou son nom anglais (`blue`, `red`, `green`, `purple`, `yellow`, `brown`,
  `pink`, `gray`/`grey`, `black`, `white` ; `orange` et `cyan` sont identiques). Le nom suit le
  mode clair / sombre à l'écran et s'imprime dans sa variante claire. `noir` et `blanc` suivent le
  texte et le fond de la page. Un code `#1e40af` reste figé dans les deux modes : à éviter.
- **Avertissements de couleur** (visibles du prof seulement, dans l'éditeur et l'aperçu ; le bloc
  s'affiche toujours) :
  - couleur **inconnue** (`magenta`) dans ` ```line ` ou ` ```trig ` : remplacée par la couleur
    par défaut (points de la droite : rouge ; segments : bleu ; cercle : bleu) ;
  - **code trop sombre** (`#000080`, `#1a1a1a`) dans ` ```line `, ` ```trig ` ou ` ```figure ` :
    contraste < 3:1 sur le fond sombre, ou opacité < 50 % ; le message propose le nom de la palette le plus proche
    (`bleu`, `noir`…). Le code n'est pas modifié.
  - dans ` ```figure `, une couleur inconnue reste une **erreur** (figure non dessinée).
- **Daltonisme** (décision D4, 2026-10-03) : **4 couleurs au plus** par figure ; au-delà,
  distinguer aussi par le trait (`pointillé`) ou par une étiquette, jamais par la couleur seule.
  Éviter d'opposer rouge et vert, ou bleu et violet, sans autre indice.

_Vérifié le 2026-12-08._

---

## 5. Pièges techniques rencontrés (et corrigés)

**Le PDF est compilé dans le navigateur par typst.ts 0.6.1-rc5** : une seule erreur Typst fait
échouer tout le PDF de la fiche. Depuis le 2026-12-18 (V273), l'aperçu affiche « Le PDF n'a pas
pu être généré » avec le message du compilateur et un bouton « Réessayer » ; avant, l'enseignant ne
voyait qu'un message générique, sans la cause. Le Typst CLI local (0.14) n'est pas un témoin : il échoue
sur cetz 0.3.0 et accepte ce que 0.6.1-rc5 refuse (non vérifié le 2026-12-08 : pas de Typst CLI
sur la machine). D'où `scripts/fiches/compile-prod.mjs`, qui compile avec le compilateur de la
production.

| Symptôme dans le PDF                                        | Cause                                              | PR   |
| ----------------------------------------------------------- | -------------------------------------------------- | ---- |
| fiche entière en échec après un vecteur `AB` suivi d'un nom | nom lu comme fonction                              | #437 |
| fractions minuscules dans le texte                          | Typst réduit toute fraction en ligne               | #436 |
| décimaux d'un arbre en `0″,″3` ; issue sur l'étiquette      | guillemets repassés en primes                      | #443 |
| arbre de 3 épreuves débordant sur la colonne voisine        | largeur non ajustée                                | #444 |
| `0,0 484` au lieu de `0,048 4` (écran aussi)                | décimales après `{,}` groupées comme un entier     | #445 |
| issue `RR` affichée ℝ                                       | `RR`, `NN`, `ZZ`, `QQ`, `CC` = ensembles en Typst  | #446 |
| « 0,8 » dans les fiches anglaises                           | formatage français quelle que soit la langue       | #448 |
| « 0,3 » d'un `texte` de figure en anglais (écran, PDF)      | texte de figure jamais localisé                    | #864 |
| `3p = 0,45` affiché « = 0,45 » dans un `align*`             | seule la 1re ligne gardait son membre de gauche    | #449 |
| fiche entière en échec avec `Ω(1 ; 2)`                      | `Omega(` lu comme appel de fonction, `;` = tableau | #451 |
| coordonnées de vecteur en colonne minuscules                | matrice en ligne composée en taille d'indice       | #451 |

Autres leçons :

- Un détecteur qui ne trouve rien doit prouver qu'il a regardé : l'ancien détecteur de débords
  attendait un dossier et, appelé sur des fichiers, affichait « 0 débord » sans rien analyser.
  `scripts/fiches/debord.py` refuse désormais de conclure sans PDF (code de sortie 2), et se valide
  sur un témoin fautif (non vérifié le 2026-12-08 : aucun témoin dans le dépôt).
- Les tracés (arbres cetz) ne sont pas du texte : un détecteur de texte ne voit pas leurs débords.
  Corrigé : `debord.py` lit aussi les tracés vectoriels (`page.get_drawings()`).
- `jsonb` réordonne les clés : relire une ligne écrite en comparant `JSON.stringify` échoue dès
  qu'une clé est ajoutée — comparer avec des clés triées.
- `worksheet_sections` a une contrainte d'unicité sur la position dans une version de la fiche
  (`worksheet_version_id`, position) : réordonner via une position temporaire. Même chose pour
  `worksheet_exercises`, unique par **(version de la fiche, section, position)** : ranger une
  fiche existante en sections demande d'abord de passer TOUS ses exercices à des positions
  provisoires (sinon un ajout heurte un exercice qui n'a pas encore bougé).
- Un sous-agent qui dit avoir « tué » un test peut laisser un `vitest` orphelin à 100 % CPU :
  `ps -axo pid,ppid,etime,%cpu,command | grep "node .*ubumaths-wt-"`.

_Vérifié le 2026-12-08._
