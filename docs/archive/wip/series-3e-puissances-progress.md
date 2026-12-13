# Chantier `series-3e-puissances` — séries « Je vérifie que j'ai compris », Puissances (3e)

## Reprendre ici

_Mis à jour le 2026-12-13. Chantier clos._

- **État** : 15 séries en prod (13 du bloc, 2 de Préparation), rattachées au modèle de chapitre ; fichier
  `scripts/series/chapitres/3-puissances.json` sur `main` · **Prochaine action** : aucune · **En attente de David** :
  rien · **Pièges en cours** : 0 chapitre de classe lié (les séries se diffuseront au premier lien) · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Écrire l'infiniment grand et petit : les puissances »**,
  `b2604d73-b9ca-4269-9411-52d42af5529d`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **3-004** (exposant négatif, sous-notion « définition »), **3-005** (multiplier, « produit de
  puissances »), **3-052** (diviser, « quotient de puissances »), **3-006** (notation scientifique), **3-007**
  (problèmes, « notation scientifique »). Notions : « Puissances : sens et écritures » (`81bb757f`) et
  « Puissances : calculs » (`0440f40d`), branche « Nombres et calculs » (`ba60d71a`).
- Automatismes du BO de 3e (pas des points) : multiplication itérée ; produit de puissances d'un nombre ; produit
  de puissances de même exposant de deux nombres. Prolongements : échiquier de Sissa, papyrus de Rhind (historiques,
  pas d'approfondissement → pas de « Pour aller plus loin »).

## Inventaire (prod, publiés, 2026-12-13)

18 modèles de 3e : 3-004 → `15368b02`, `65110463` ; 3-005 → `bb9cff7b`, `5b627bb7` ; 3-052 → `18761148`,
`8b213d74`, `1db08bdc`, `743c0809`, `8ac99be4`, `dc68386c` ; 3-006 → `953574d4`, `9f380957` ; 3-007 → `3a27da01`,
`f0ad3ff0`, `d95b5eff`, `65d05984`, `35f82aad` ; sans point → `cf4468c3` (puissance d'une puissance). Aucun
modèle de cours, aucune Méthode, aucun modèle de 10⁻ⁿ ↔ écriture décimale. Aucun modèle de puissances rangé
ailleurs. Voisins de 4e (4-010, 4-011, 4-015 à 4-018) et de 5e lus variation par variation ; 2de écartée.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-3e-puissances-composition.py`](../../wip/questions/series-3e-puissances-composition.py).
Page unique : https://claude.ai/artifact/VqmpcvZudT3ejzjmc2E859 (page brute de `page-a-cocher.ts` sur les 26
modèles retenus, découpage et composition en tête).

| Partie                | Groupe                             | Notion                       | Types                           |
| --------------------- | ---------------------------------- | ---------------------------- | ------------------------------- |
| Puissances            | Exposants négatifs                 | définition                   | Cours · Applications            |
| Puissances            | Calculer avec des puissances       | Puissances : calculs         | Cours · Méthodes · Applications |
| Puissances            | —                                  | puissances de 10             | Applications                    |
| Puissances            | —                                  | Nombres et calculs (branche) | Bilan                           |
| Notation scientifique | —                                  | notation scientifique        | Cours · Méthodes · Applications |
| Notation scientifique | Problèmes et notation scientifique | notation scientifique        | Méthodes · Problèmes            |
| Notation scientifique | —                                  | notation scientifique        | Bilan                           |

13 séries, ~110 questions, **18 modèles à écrire** (`grades: ['3']`) : 3 cartes, 6 Cours, 8 Méthodes, 1 Application
(A1 : 10⁻ⁿ ↔ écriture décimale). Préparation : « Puissances d'exposant positif » (7 q.), « Inverse d'un nombre »
(3 q.), modèles de 4e.

### Questions posées à David

1. Écarter « Puissance d'une puissance » (`cf4468c3`, 3e sans point ; (aᵐ)ⁿ est de 2de) ? Recommandation : oui.
2. `niveauxAcceptes: ["4"]` pour « Puissance d'un produit » (`2e9b26b0`, automatisme de 3e) ? Recommandation : oui.
3. Préparation : deux séries, `niveauxPreparation: ["4"]` ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui », en réponse au message qui reprenait la page et les trois recommandations : **1. oui** (`cf4468c3` écarté) ;
**2. oui** (`niveauxAcceptes: ["4"]`) ; **3. oui** (Préparation, deux séries, `niveauxPreparation: ["4"]`).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

18 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle. Formes : **Cours** = vrai/faux, choix,
et 3 cartes à retourner, chacune un modèle à part (`courseCard`, non évaluable) ; **Méthodes** = choix **simple**
de la démarche, sans calcul, ou étapes à ranger ; **Application** = case. Chaque variation a un coup de pouce ;
chaque case d'écriture mathématique, ses erreurs prévues. Titres distincts des modèles de la prod. Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud du point :
3-004 → « définition », 3-005 → « produit de puissances », 3-052 → « quotient de puissances », 3-006 et 3-007 →
« notation scientifique ».

**A. Exposants négatifs · Cours** (3-004)

1. C1 Carte « Puissance d'exposant négatif » : pour a ≠ 0 et n entier positif, a⁻ⁿ = 1/aⁿ ; a⁰ = 1 ; a⁻¹ est
   l'inverse de a ; 10⁻ⁿ = 0,0…01 (n zéros, celui des unités compris) ; exemple 2⁻³ = 1/8.
2. C2 Vrai ou faux, 4 var. : « 2⁻³ est un nombre négatif » (faux) ; « 5⁰ = 0 » (faux) ; « 10⁻² = 0,01 » (vrai) ;
   « 7⁻¹ est l'inverse de 7 » (vrai) ; bases et exposants tirés. ×2
3. C3 « 10⁻³ est égal à… » choix simple : 0,001 (pièges : −1 000 ; 0,0001 ; −30) ; 2 var. (10⁻ⁿ, n tiré ; 4⁻² =
   1/16, pièges −16, −8, 1/8). ×1

**B. Exposants négatifs / Puissances de 10 · Application** (3-004)

1. A1 Case, 2 var. : écrire 10⁻ⁿ en écriture décimale (n de 2 à 6) ; écrire 0,0…01 comme une puissance de 10.
   Erreurs prévues : 0,0…01 avec un zéro de trop ou de moins, 10ⁿ au lieu de 10⁻ⁿ. ×2 dans « Exposants négatifs »,
   ×1 dans « Puissances de 10 ».

**C. Calculer avec des puissances · Cours** (3-005, 3-052)

1. C4 Carte « Règles de calcul » : aᵐ × aⁿ = aᵐ⁺ⁿ ; aᵐ / aⁿ = aᵐ⁻ⁿ (a ≠ 0) ; aⁿ × bⁿ = (a × b)ⁿ ; aucune règle
   pour aᵐ + aⁿ ; exemples chiffrés. Point 3-005.
2. C5 Choix simple, 3 var. : « a³ × a⁴ = » (a⁷ ; pièges a¹², 2a⁷, a³⁴) ; « a⁹ / a³ = » (a⁶ ; pièges a³, a¹², 1⁶) ;
   « 2⁵ × 3⁵ = » (6⁵ ; pièges 6¹⁰, 5¹⁰, 6²⁵) ; exposants tirés. ×2 — 3-005
3. C6 Vrai ou faux, 4 var. : « 2³ × 3² = 6⁵ » (faux) ; « 2³ + 2⁴ = 2⁷ » (faux) ; « 5⁶ / 5² = 5³ » (faux) ;
   « 3⁴ × 3⁻⁴ = 1 » (vrai) ; nombres tirés. ×2 — 3-052

**D. Calculer avec des puissances · Méthodes** (3-005, 3-052)

1. M1 « Quelle règle utiliser ? » choix simple, 4 var. : 2⁵ × 2⁻³ → ajouter les exposants ; 7⁸ / 7³ → soustraire
   les exposants ; 2⁴ × 5⁴ → regrouper en (2 × 5)⁴ ; 2³ + 2⁵ → aucune règle, calculer chaque puissance (les
   quatre démarches en options). ×2 — 3-005
2. M2 Écrire (3⁵ × 3⁻²) / 3⁴ sous une seule puissance : 4 étapes à ranger (produit au numérateur : 3⁵⁺⁽⁻²⁾ = 3³ ;
   quotient : 3³⁻⁴ ; résultat 3⁻¹ ; vérifier qu'il ne reste qu'une puissance). ×1 — 3-052
3. M3 « Calculer 2⁷ × 5⁷ sans calculatrice : par quoi commencer ? » choix simple : regrouper en (2 × 5)⁷ = 10⁷
   (pièges : calculer 2⁷ puis 5⁷ ; ajouter les exposants ; multiplier 2 par 5 et les exposants entre eux) ; 2 var.
   (2ⁿ × 5ⁿ, 4ⁿ × 25ⁿ). ×1 — 3-005

**E. Notation scientifique · Cours** (3-006)

1. C7 Carte « Notation scientifique » : a × 10ⁿ avec 1 ⩽ a < 10 et n entier relatif ; 3 200 = 3,2 × 10³ ;
   0,0045 = 4,5 × 10⁻³ ; un nombre plus petit que 1 a un exposant négatif.
2. C8 Vrai ou faux « est-ce une notation scientifique ? », 4 var. : 32 × 10⁴ (non) ; 0,5 × 10³ (non) ;
   7,1 × 10⁻⁶ (oui) ; 1 × 10⁵ (oui) ; nombres tirés. ×2
3. C9 Choix simple, 2 var. : « 0,000 3 s'écrit en notation scientifique avec un exposant… » (négatif ; pièges :
   positif, nul, cela dépend du chiffre) ; même question pour 52 000 (positif). ×1

**F. Notation scientifique · Méthodes** (3-006)

1. M4 « Écrire 45 × 10³ en notation scientifique : par quoi commencer ? » choix simple : écrire 45 = 4,5 × 10¹,
   puis ajouter les exposants (pièges : écrire 4,5 × 10³ ; écrire 45 000 et s'arrêter ; diviser l'exposant par 10) ; 2 var. (45 × 10³, 0,6 × 10⁻², nombres tirés). ×1
2. M5 Écrire 0,036 × 10⁵ en notation scientifique : 3 étapes à ranger (0,036 = 3,6 × 10⁻² ; 3,6 × 10⁻² × 10⁵ =
   3,6 × 10⁻²⁺⁵ ; résultat 3,6 × 10³). ×1
3. M6 « Comparer deux nombres positifs en notation scientifique : par quoi commencer ? » choix simple : comparer
   les exposants, puis les nombres a si les exposants sont égaux (pièges : comparer les a d'abord ; compter les
   chiffres ; le plus long est le plus grand). ×1

**G. Problèmes et notation scientifique · Méthodes** (3-007)

1. M7 « Quelle opération ? » choix simple, 3 var. : masse de 5 × 10⁶ molécules de 3 × 10⁻²⁶ kg → multiplier ;
   « combien de fois le proton est-il plus lourd que l'électron ? » → diviser la masse du proton par celle de
   l'électron ; temps mis par la lumière → distance ÷ vitesse (pièges : l'opération réciproque, additionner). ×2
2. M8 « La lumière va à 3 × 10⁵ km/s, la sonde est à 6 × 10⁸ m : avant de calculer, que faut-il faire ? » choix
   simple : écrire les deux grandeurs dans la même unité (pièges : diviser tout de suite ; arrondir ; ajouter les
   exposants) ; 2 var. (km et m ; Go et Mo). ×1

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, C3, A1, C5, C6, M1, M2, M3 ;
partie 2 → C8, C9, M4, M5, M6, M7, M8.

## Journal

- 2026-12-13 : chapitre retrouvé, 5 points relevés, 33 modèles exportés et lus variation par variation (26
  retenus) ; découpage et composition publiés sur une seule page.
- 2026-12-13 : découpage, composition et les 3 recommandations validés (« oui ») ; phase 0 du lot des 18 modèles
  proposée.
- 2026-12-13 : phase 0 validée (« oui ») ; lot des 18 modèles écrit
  ([`questions/series-3e-puissances.py`](../../wip/questions/series-3e-puissances.py)). Specs vertes (18 fichiers, 100
  tirages par variation ; C9 et M6 corrigés : `\textcolor` hors `$`) ; simulation contre la prod : 18 à créer,
  0 homonyme ; essai en base locale (copie du lot) : 18 brouillons créés, aperçu admin de A1, M2, C5, M7 vu à
  390 px, 0 erreur de console. Piège : l'aperçu prof (`/dashboard/teacher/contenu/templates/<id>/apercu`) rend 404
  sur un brouillon ; prendre `/dashboard/admin/questions/<id>/preview` avec `--compte admin`.
- 2026-12-13 : #3935 mergée (lot des 18 modèles). Worktree de rangement ouvert sur `origin/main`
  (`data/series-3e-puissances-rangement`). Création des brouillons en prod demandée à David.
- 2026-12-13 : 18 brouillons créés en prod par David (A1 `9fd3475d` … M8 `36de0e53`, ids dans les fichiers).
  Migration de rangement générée (3-004 → « définition », 3-005 → « produit de puissances », 3-052 → « quotient de
  puissances », 3-006 et 3-007 → « notation scientifique ») ; `migrations-rangement-tags.test.ts` vert avec (514
  passés), rouge sans (5 échecs).
- 2026-12-13 : `security-auditor` : rien de bloquant (corps identique aux migrations sœurs, additive, aucun accès élargi).
- 2026-12-13 : #3938 mergée ; `migration list --linked` : seule `20261213003538` en attente ; `db:migrate` passé par
  David. Vérifié en prod : 18 brouillons rangés et tagués (4 « définition » / 3-004, 4 « produit de puissances » /
  3-005, 2 « quotient de puissances » / 3-052, 6 + 2 « notation scientifique » / 3-006, 3-007). Relecture demandée.
- 2026-12-13 : relecture validée par David (« je valide »), aucun verdict en base. `publier-lot` en simulation : 18
  brouillons passent le contrôle ; `garde-niveaux-tags` : aucun niveau manquant.
- 2026-12-13 : 18/18 publiés par David. Fichier des séries généré
  ([`questions/series-3e-puissances-fichier.py`](../../wip/questions/series-3e-puissances-fichier.py)) : 15 séries, 104
  questions. Simulation prod : 15 prêtes, 0 refus. Essai local (modèle « Puissances 3e (essai) » et son chapitre dans
  la classe « 3e (essai) », section « Préparation » de `source_id` = celle du modèle ; 18 brouillons locaux publiés ;
  4 problèmes absents en local et « Puissances : bases cachées » retirés de la copie, car le titre désigne en local le
  modèle de 2de) : 15 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof : Préparation (2
  séries), deux parties, groupes, bilans en fin de partie, 0 erreur de console. Une série sans nom de groupe
  s'affiche sous le nom de sa notion, en minuscules (« puissances de 10 », « notation scientifique »).
- 2026-12-13 : écriture en prod par David : 15 enregistrées, 15 rattachées, 0 publication (0 chapitre lié). Vérifié
  en prod : 13 séries typées avec notion et partie, 2 de Préparation dans leur section. Chantier clos, journal
  archivé.
