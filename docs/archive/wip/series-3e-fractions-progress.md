# Chantier `series-3e-fractions` — séries « Je vérifie que j'ai compris », Fractions (3e)

## Reprendre ici

_Mis à jour le 2026-12-13, après #3930. Chantier clos._

- **État** : 14 séries en prod (12 du bloc, 2 de Préparation), rattachées au modèle de chapitre ; fichier
  `scripts/series/chapitres/3-fractions.json` sur `main` · **Prochaine action** : aucune · **En attente de David** :
  rien · **Pièges en cours** : 0 chapitre de classe lié (les séries se diffuseront au premier lien) · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Simplifier pour mieux calculer : les fractions »**, `87b2f192-2acb-4780-93b8-39d086e98fbe`,
  grades `3`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 3 points reliés (ADR 0055) : **3-001** (fraction irréductible, sous-notion « simplification »), **3-003**
  (problèmes avec des fractions, notion « Fractions : calculs »), **3-010** (décomposition en facteurs premiers,
  automatisme, sous-notion « décomposition en facteurs premiers » de la notion « Nombres premiers »,
  branche Arithmétique). 3-002 est archivé (doublon de 3-001).
- L'automatisme du BO « additionner, soustraire, multiplier et diviser des fractions » n'est pas un point de 3e :
  ses modèles sont de 4e et de 5e (4-008, 4-011 à 4-013, 5-026).

## Inventaire (prod, publiés, 2026-12-12)

14 modèles de 3e publiés : 3-001 → `acbd2280`, `90dca27a`, `c9d6c5db` ; 3-003 → `93998734`, `1764d709`, `ac63bdae`,
`eede19fb` ; 3-010 → `77ab770d`, `1550954d` ; **sans point** (arithmétique de l'ancien programme) → `415db113`
(nombre premier), `00f35c55` (labyrinthe), `f7d51551` (chiffre manquant, critère), `49a3d8ad` (lots identiques),
`f4a88e1a` (engrenages). Aucun modèle de cours, aucune Méthode. Voisins de 4e, 5e, 6e (calculs, simplifier,
égalités de fractions, multiples) lus variation par variation ; 2de écartée (année postérieure).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-3e-fractions-composition.py`](../../wip/questions/series-3e-fractions-composition.py)
(12 séries + 2 de Préparation, modèles × quantité, à écrire, notes, écartés). Page unique, découpage, questions,
composition par série et 29 fiches : https://claude.ai/artifact/52iJ1n6bpeaMWWeycTYvVe (capacité `db`, export de
`export-question-templates.ts`, page brute de `page-a-cocher.ts` complétée par un script jetable du scratchpad).

| Partie           | Groupe                            | Notion                       | Types                           |
| ---------------- | --------------------------------- | ---------------------------- | ------------------------------- |
| Nombres premiers | Nombres premiers et décomposition | Nombres premiers             | Cours · Méthodes · Applications |
| Nombres premiers | Partages et rencontres            | multiples et diviseurs       | Problèmes                       |
| Nombres premiers | —                                 | Arithmétique (branche)       | Bilan                           |
| Fractions        | Fraction irréductible             | simplification               | Cours · Méthodes · Applications |
| Fractions        | Calculer avec des fractions       | Fractions : calculs          | Applications                    |
| Fractions        | Problèmes avec des fractions      | Fractions : calculs          | Méthodes · Problèmes            |
| Fractions        | —                                 | Nombres et calculs (branche) | Bilan                           |

12 séries, ~100 questions, **17 modèles à écrire** (`grades: ['3']`) : partie 1 → 2 cartes, 2 Cours, 3 Méthodes
(3-010) ; partie 2 → 1 carte, 2 Cours, 6 Méthodes, 1 Application « calculer puis rendre irréductible » (3-001,
3-003). Ni Démonstrations ni Algorithmes (rien au BO pour ce chapitre), pas de « Pour aller plus loin » (le
prolongement ℕ, ℤ, 𝔻, ℚ n'est pas un point). Préparation : Multiples et diviseurs (5e), Fractions égales (6e, 4e).

### Questions posées à David

1. Garder les 5 modèles de 3e sans point (arithmétique) dans la partie 1, dont la série de Problèmes « Partages et
   rencontres » ? Recommandation : oui.
2. `niveauxAcceptes: ["4", "5"]` pour la série « Calculer avec des fractions » (l'automatisme du BO) ?
   Recommandation : oui.
3. Préparation : deux séries, `niveauxPreparation: ["4", "5", "6"]` ? Recommandation : oui.

### Réponse de David (2026-12-12)

« oui », en réponse au message qui reprenait les trois recommandations : **1. oui** (les 5 modèles de 3e sans point
restent, série de Problèmes « Partages et rencontres ») ; **2. oui** (`niveauxAcceptes: ["4", "5"]`) ; **3. oui**
(Préparation, `niveauxPreparation: ["4", "5", "6"]`).

## Lot des modèles : phase 0 (proposée le 2026-12-12)

17 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle. Formes : **Cours** = vrai/faux, choix,
et 3 cartes à retourner, chacune un modèle à part (`courseCard`, non évaluable) ; **Méthodes** = choix **simple**
de la démarche, sans calcul, ou étapes à ranger ; **Application** = case. Chaque variation a un coup de pouce ;
chaque case d'écriture mathématique, ses erreurs prévues. Titres distincts des modèles de la prod. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point :
3-010 → « décomposition en facteurs premiers », 3-001 → « simplification », 3-003 → « Fractions : calculs ».

**A. Nombres premiers et décomposition · Cours** (3-010)

1. C1 Carte « Nombre premier » : exactement deux diviseurs, 1 et lui-même ; 1 n'est pas premier ; 2 est le seul
   pair ; les nombres premiers jusqu'à 30.
2. C2 Carte « Décomposition en facteurs premiers » : tout entier ⩾ 2 est un produit de nombres premiers, d'une
   seule façon à l'ordre près (60 = 2² × 3 × 5), facteurs répétés en puissances.
3. C3 Vrai ou faux, 3 var. : « 1 est un nombre premier » (faux) ; « tout nombre impair est premier » (faux, contre-
   exemple 9, 15 ou 21 tiré) ; « 2 est le seul nombre premier pair » (vrai). ×2
4. C4 Vrai ou faux, 2 var. : « 2² × 15 est la décomposition de 60 en facteurs premiers » (faux, 15 n'est pas
   premier) ; « 2³ × 3² × 5 est la décomposition de 360 » (vrai, nombres tirés). ×2

**B. Nombres premiers et décomposition · Méthodes** (3-010)

1. M1 « Pour savoir si N est premier, quels diviseurs essayer ? » choix simple : les nombres premiers p tels que
   p × p ⩽ N (pièges : tous les nombres jusqu'à N ; jusqu'à N/2 ; seulement 2, 3 et 5) ; 3 var. (N = 91, 97, 143). ×2
2. M2 « Pour décomposer N, par quoi commencer ? » choix simple : diviser par le plus petit nombre premier qui divise
   N, repéré par un critère de divisibilité (pièges : par le plus grand diviseur ; par 10 ; écrire N comme un
   produit quelconque et s'arrêter) ; 2 var. (N pair, N multiple de 3 impair). ×2
3. M3 Décomposer 360 par divisions successives : 5 étapes à ranger (360 = 2 × 180, 180 = 2 × 90, 90 = 2 × 45,
   45 = 3 × 15, 15 = 3 × 5, d'où 2³ × 3² × 5). ×1

**C. Fraction irréductible · Cours** (3-001)

1. C5 Carte « Fraction irréductible » : simplifier = diviser numérateur et dénominateur par un même diviseur
   commun ; irréductible = 1 est leur seul diviseur commun positif ; exemple 84/126 = 2/3.
2. C6 Vrai ou faux, 3 var. : « 15/28 est irréductible » (vrai) ; « 21/35 est irréductible » (faux, 7) ; « 91/65 est
   irréductible » (faux, 13 caché). ×2
3. C7 « Pour simplifier 12/18, on peut… » choix : diviser les deux par 6 (pièges : soustraire 6 aux deux ; ne
   diviser que le numérateur ; diviser par 4) ; 2 var. (nombres tirés). ×1

**D. Fraction irréductible · Méthodes** (3-001)

1. M4 « On connaît A = 2² × 3 × 7 et B = 2 × 3² × 7 : comment écrire A/B sous forme irréductible ? » choix simple :
   barrer les facteurs premiers communs (pièges : barrer les puissances entières ; soustraire ; diviser par 2
   seulement) ; 2 var. ×1
2. M5 « Comment être sûr qu'une fraction est irréductible ? » choix simple : numérateur et dénominateur n'ont aucun
   facteur premier commun (pièges : le numérateur est premier ; les deux sont impairs ; le dénominateur est plus
   grand) ; 2 var. ×1
3. M6 Rendre 84/126 irréductible : 4 étapes à ranger (décomposer 84 et 126, repérer les facteurs communs 2, 3, 7,
   diviser par 42, vérifier qu'aucun facteur commun ne reste). ×1

**E. Fraction irréductible · Applications** (3-001)

1. A1 Calculer puis donner le résultat sous forme irréductible (case, `requiredForm` fraction irréductible), 3 var. :
   somme de dénominateurs quelconques (5/6 + 7/15), produit qui se simplifie (14/15 × 25/21), quotient (9/10 : 3/4).
   ×3 ici, ×1 dans « Calculer avec des fractions ».

**F. Problèmes avec des fractions · Méthodes** (3-003)

1. M7 « Quelle opération ? » choix simple, 3 var. : « les 2/3 de 60 € » → multiplier 60 par 2/3 ; « les 2/5 de la
   ficelle font 12 m, quelle longueur ? » → diviser 12 par 2/5 ; « combien de verres de 1/8 L dans 3/4 L ? » →
   diviser 3/4 par 1/8 (pièges : additionner, l'opération réciproque). ×2
2. M8 « Une fraction du reste : par quoi commencer ? » choix simple : calculer la fraction qui reste, 1 − a/b, puis
   en prendre c/d (pièges : multiplier a/b par c/d ; soustraire c/d de a/b) ; 2 var. ×1
3. M9 « Les autres : quelle fraction ? » choix simple : 1 moins la somme des fractions données (pièges : la somme ;
   le produit ; la plus grande fraction) ; 2 var. ×1

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C3, C4, M1, M2, M3 ; partie 2 → C6,
C7, M4, M5, M6, A1, M7, M8, M9.

## Journal

- 2026-12-12 : chapitre retrouvé, 3 points relevés, 52 modèles exportés et lus variation par variation (29
  retenus) ; découpage et composition publiés sur une seule page.
- 2026-12-12 : découpage, composition et les 3 recommandations validés (« oui ») ; phase 0 du lot des 17 modèles
  proposée.
- 2026-12-13 : phase 0 validée (« oui ») ; lot des 17 modèles écrit. A1 (produit) : simplifications croisées
  construites (p divise a et d, q divise c et b), les conditions seules échouaient 1 tirage sur 9. Specs vertes
  (17 fichiers), 300 tirages de A1 sans échec ; simulation contre la prod : 17 à créer, 0 homonyme ; essai en base
  locale (copie du lot) : 17 brouillons créés, aperçu de C3, M3, A1 vu à 390 px, 0 erreur de console.
- 2026-12-13 : #3920 mergée (lot des 17 modèles). Worktree de rangement ouvert sur `origin/main`
  (`data/series-3e-fractions-rangement`), simulation contre la prod refaite : 17 à créer. Commande pour David :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-3e-fractions/scripts/create-questions.ts --dir
/Users/david/Coding/js/ubumaths-wt-series-3e-fractions/scripts/questions/3-series-fractions --publier`.
- 2026-12-13 : 17 brouillons créés en prod par David (A1 `c8b439d7` … M9 `92d75bb7`, ids dans les fichiers).
  Migration de rangement générée (3-010 → « décomposition en facteurs premiers », 3-001 → « simplification »,
  3-003 → « Fractions : calculs ») ; `migrations-rangement-tags.test.ts` vert avec (489 passés), rouge sans
  (5 échecs) ; `security-auditor` : rien de bloquant (2 remarques faibles, déjà connues des migrations sœurs).
- 2026-12-13 : #3923 mergée (migration de rangement, `security-auditor` sans finding bloquant). `migration list
--linked` : seule `20261212230810` en attente. `db:migrate` demandé à David.
- 2026-12-13 : `db:migrate` passé par David ; vérifié en prod : 17 brouillons rangés et tagués (7 sous
  « décomposition en facteurs premiers » / 3-010, 7 sous « simplification » / 3-001, 3 sous « Fractions : calculs »
  / 3-003). Relecture demandée.
- 2026-12-13 : relecture validée par David (« je valide »), sans verdict par modèle en base. `publier-lot` en
  simulation : 17 brouillons passent le contrôle.
- 2026-12-13 : 17/17 publiés par David. Fichier des séries généré
  (`docs/wip/questions/series-3e-fractions-fichier.py`) : 14 séries, 108 questions. Simulation prod : 14 prêtes,
  0 refus. Essai local (classe « 3e (essai) » et modèle « Fractions 3e (essai) » créés en local, 17 brouillons
  locaux publiés, 10 modèles absents en local retirés de la copie, série « Partages et rencontres » vide donc
  ôtée) : 13 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof (`pnpm voir --compte prof`) :
  Préparation (2 séries), deux parties, groupes, bilans en fin de partie, 0 erreur de console.
  Piège de l'essai : la section « Préparation » du chapitre de classe doit avoir `source_id` = celle du modèle,
  sinon « absente du chapitre (diffusion ratée) » ; à mettre dans le skill au § 6.
- 2026-12-13 : écriture en prod par David : 14 enregistrées, 14 rattachées, 0 publication (0 chapitre lié). Vérifié
  en prod : 12 séries typées avec notion et partie, 2 de Préparation dans leur section. #3930 mergée (502 de GitHub
  sur le merge, état `MERGED` relu ; worktree et branche retirés à la main). Chantier clos, journal archivé.
