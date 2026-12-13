# Chantier `series-seconde-fonctions` — séries « Je vérifie que j'ai compris », Notion de fonction (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, après #3948._

- **État** : chantier clos. 17 séries en prod (15 typées + 2 de Préparation), rattachées au modèle de chapitre
  (vérifié : notion et partie sur les 15 typées, section Préparation pour les 2) ; ids commités (#3948) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en
  `draft`, lié à aucune classe : séries publiées nulle part tant qu'une classe n'est pas liée · **Worktree / branche** :
  aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire une dépendance : la notion de fonction »**, `cba078c0-df82-4a8c-bc3f-8be528108081`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 19 points reliés (ADR 0055) : Représentation des fonctions 2-325, 326, 327, 331, 447, 495, 336, 448, 338, 452,
  453, 454 ; produit cartésien 2-205 ; algorithmique (fonctions Python) 2-229, 231, 416, 232 ; automatismes 2-491, 492. Aucune démonstration, aucun approfondissement.
- Arbre : notion « Généralités sur les fonctions » (sous-notions images et antécédents, ensemble de définition,
  appartenance à une courbe, équations et inéquations f(x) = k) ; « Fonctions Python » (Algorithmique) ; « produit
  cartésien » (Ensembles).

## Inventaire (prod, publiés, 2026-12-13)

22 modèles de 2de touchent ces points ou ces sous-notions, lus variation par variation, plus 13 du collège sous
« Généralités sur les fonctions » (3e, 4e, 5e). Aucun modèle de cours en 2de, aucune Méthode. **Aucun modèle** pour
2-452 et 2-454 (résoudre à l'aide d'un outil numérique). `af6aa5ef` (f(n + 1)) n'a pas de point.
Écartés vers d'autres chapitres : `2a249385`, `d86c9577` (f(x) = k par une fonction de référence), `1be27ddc`,
`5eec6d7d` (familles de courbes) → ch. 10 ; `4ce02817`, `f77e86cf` (Python moyenne, écart type) → ch. 9.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-fonctions-composition.py`](../../wip/questions/series-seconde-fonctions-composition.py)
(15 séries + 2 de Préparation, modèles × quantité, à écrire, notes, écartés, questions). Page à cocher, une fiche
par série : https://claude.ai/artifact/Tzt7LVrQUuUuE9uf7wo7W1 (capacité `db`, page brute de `page-a-cocher.ts` sur
25 modèles, regroupée par série par un script jetable du scratchpad).

| Partie                            | Groupe                     | Notion                            | Types                           |
| --------------------------------- | -------------------------- | --------------------------------- | ------------------------------- |
| Fonction et courbe représentative | Images et antécédents      | images et antécédents             | Cours · Méthodes · Applications |
| Fonction et courbe représentative | Ensemble de définition     | ensemble de définition            | Cours · Applications            |
| Fonction et courbe représentative | Courbe représentative      | appartenance à une courbe         | Cours · Méthodes · Applications |
| Fonction et courbe représentative | Fonctions en Python        | Fonctions Python                  | Algorithmes                     |
| Fonction et courbe représentative | —                          | Généralités sur les fonctions     | Bilan (Q3)                      |
| Résoudre graphiquement, modéliser | Équations et inéquations   | équations et inéquations f(x) = k | Cours · Méthodes · Applications |
| Résoudre graphiquement, modéliser | Modéliser par une fonction | Généralités sur les fonctions     | Problèmes                       |
| Résoudre graphiquement, modéliser | —                          | Généralités sur les fonctions     | Bilan                           |

15 séries, ~103 questions (bilans compris), **16 modèles à écrire** : Cours (7 : 4 cartes, 3 vrai/faux), Méthodes (5 : image ou antécédent, sur un graphique et avec une formule ; quel calcul pour un point de la
courbe ; graphique / algébrique / outil numérique ; quelle partie lire pour f(x) < g(x)), Applications (2 : outil
numérique, 2-452 et 2-454), Problèmes (2 : grandeur en fonction du temps ; aire en fonction d'une longueur).
Préparation : « Image et antécédent » (3e) et « Formules et grandeurs » (5e, 4e), 5 questions chacune.

### Questions posées à David

1. Écarter vers le chapitre 10 les quatre modèles de fonctions de référence ? Recommandation : oui.
2. Emprunter deux modèles de 3e (`6897aa8b` en Cours, `7c7b7593` en Applications), `niveauxAcceptes: ["3"]` ?
   Recommandation : oui.
3. Bilan de la partie 1 rangé sous « Généralités sur les fonctions » (groupe Python rangé en Algorithmique, bilan
   sans programme) ? Recommandation : oui.
4. Préparation : deux séries du collège, `niveauxPreparation: ["5", "4", "3"]` ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui », en réponse au message qui reprenait les quatre recommandations : **1. oui** (les quatre modèles de fonctions
de référence vont au ch. 10) ; **2. oui** (`6897aa8b`, `7c7b7593`, `niveauxAcceptes: ["3"]`) ; **3. oui** (bilan de
la partie 1 sous « Généralités sur les fonctions ») ; **4. oui** (Préparation, `niveauxPreparation: ["5", "4", "3"]`).
Aucun verdict dans la page à cocher : la validation porte sur toute la composition.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

16 modèles neufs, en brouillon, `grades: ['2']`, un point par modèle (codes de prod). Formes : **Cours** = 4 cartes à
retourner, chacune un modèle à part (`courseCard`, non évaluable), et 3 vrai/faux ; **Méthodes** = choix **simple**
de la démarche, jamais de calcul ; **Applications** et **Problèmes** = cases. Chaque variation a un coup de pouce ;
chaque case d'écriture mathématique, ses erreurs prévues. Courbes par le bloc `courbe` ; tableaux de valeurs
**verticaux** (une ligne par valeur de x, lisibles sur petit téléphone). Titres choisis distincts des modèles de la
prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Images et antécédents · Cours** (+ `6897aa8b` ×2 → 5)

1. Carte « une fonction f associe à chaque x de son ensemble de définition un **seul** nombre f(x) ; f(x) est l'image
   de x ; x est un antécédent de f(x) ; notation f : x ↦ f(x) ; un nombre a une seule image, mais 0, 1 ou plusieurs
   antécédents » — 2-325
2. Vrai ou faux : « un nombre a une seule image », « un nombre peut avoir plusieurs antécédents », « un nombre peut
   n'avoir aucun antécédent », « ce tableau, où x = 2 apparaît avec deux valeurs, définit une fonction » (vrai/faux,
   4 var.) ×2 — 2-325

**B. Images et antécédents · Méthodes** (4)

3. Sur un graphique, image de a ou antécédents de k : partir de a sur l'axe des abscisses, ou de k sur l'axe des
   ordonnées et prendre **tous** les points (pièges : lire l'image sur l'axe des abscisses, s'arrêter au premier
   point, confondre les deux) (choix simple, 3 var.) ×2 — 2-492
4. Avec une formule : image de a → calculer f(a) ; antécédents de k → résoudre f(x) = k (pièges : calculer f(k),
   résoudre f(x) = a) (choix simple, 3 var.) ×2 — 2-325

**C. Ensemble de définition · Cours** (3)

5. Carte « D_f, intervalle ou réunion d'intervalles ; sur une courbe, disque plein = point de la courbe, disque vide =
   exclu ; un quotient n'est pas défini là où son dénominateur s'annule ; un polynôme est défini sur ℝ » — 2-326
6. Vrai ou faux : « 1/(x − 3) est définie en 3 », « la courbe finit par un disque vide en 2 : 2 ∈ D_f », « x² − 5x est
   définie sur ℝ », « 1/(x² − 1) a pour ensemble de définition ℝ \ {−1 ; 1} » (vrai/faux, 4 var.) ×2 — 2-326

**D. Courbe représentative · Cours** (+ `42c19a19` ×2, `db8b5dc8` ×1 → 4)

7. Carte « C_f = ensemble des points M(x ; y) tels que y = f(x) ; un point = un couple (x ; y) ; A(a ; b) ∈ C_f ⟺
   f(a) = b ; l'ordonnée d'un point de C_f est l'image de son abscisse » — 2-327

**E. Courbe représentative · Méthodes** (3)

8. Quel calcul faire ? A(a ; b) sur C_f → calculer f(a), comparer à b ; ordonnée du point d'abscisse a → f(a) ;
   abscisses des points d'ordonnée k → résoudre f(x) = k ; A au-dessus ou en dessous → comparer b à f(a) (pièges :
   f(b), résoudre f(x) = a) (choix simple, 4 var.) ×3 — 2-331

**F. Équations et inéquations · Cours** (3)

9. Carte « f(x) = k : abscisses des points de C_f d'ordonnée k ; f(x) < k : abscisses des points de C_f sous la droite
   y = k ; f(x) = g(x) : abscisses des points d'intersection ; f(x) < g(x) : abscisses où C_f est sous C_g ; une lecture
   graphique donne en général des valeurs approchées » — 2-336
10. Vrai ou faux : « les solutions de f(x) = 3 se lisent sur l'axe des ordonnées », « f(x) < g(x) là où C_f est
    au-dessous de C_g », « pour f(x) ⩽ k, les bornes sont comprises », « une solution lue sur un graphique est
    toujours exacte » (vrai/faux, 4 var.) ×2 — 2-453

**G. Équations et inéquations · Méthodes** (4)

11. Graphique, algébrique ou outil numérique ? courbe donnée sans formule → graphique ; 3x − 5 = 7 → algébrique ;
    x³ + x = 5 à 0,01 près → outil numérique (choix simple, 3 var.) ×2 — 2-336
12. f(x) < g(x) (ou f(x) ⩾ k) sur un graphique : quelle partie lire ? les abscisses des points où C_f est sous C_g
    (pièges : où C_g est sous C_f, les ordonnées, les seuls points d'intersection) (choix simple, 3 var.) ×2 — 2-453

**H. Équations et inéquations · Applications** (+ `95ee57c8` ×2, `406fd9a8` ×3, `7efd2e76` ×3 → 10)

13. Outil numérique : tableau de valeurs vertical (pas 0,1) de f(x) et g(x), un changement d'ordre entre deux lignes ;
    encadrer à 0,1 près la solution de f(x) = g(x) (deux cases, 3 var. : polynôme / droite, quotient / droite, deux
    polynômes) — 2-452
14. Outil numérique : même forme de tableau ; un intervalle approché des solutions de f(x) < g(x) (case, 3 var.) — 2-454

**I. Modéliser par une fonction · Problèmes** (+ `2d014bcb` ×2 → 6)

15. Une grandeur en fonction du temps t, donnée par sa courbe (température d'un four, hauteur d'eau d'un bassin,
    population de bactéries) : lire une valeur, quand vaut-elle k, pendant combien de temps dépasse-t-elle k (trois
    cases, 3 var.) ×2 — 2-495
16. Une aire en fonction d'une longueur x (rectangle de périmètre fixé, carrés découpés aux coins d'une plaque, triangle
    dans un carré) : expression de A(x), valeurs possibles de x, x pour lequel l'aire vaut k, lu sur la courbe donnée
    (trois cases, 3 var.) ×2 — 2-495

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → 2, 3, 4, 6, 8 ; partie 2 → 10, 11, 12,
13, 14, 15, 16.

## Journal

- 2026-12-13 : chapitre retrouvé, 19 points relevés, 22 modèles de 2de et 13 du collège lus ; découpage et
  composition publiés sur une seule page.
- 2026-12-13 : découpage et composition validés par David (« oui ») ; phase 0 du lot des 16 modèles proposée.
- 2026-12-13 : phase 0 validée par David (« oui »).
- 2026-12-13 : lot des 16 modèles écrit (`docs/wip/questions/series-seconde-fonctions.py` →
  `scripts/questions/2-series-fonctions/`) ; `question:specs` 16/16 importables ; essai local (16 créés, page à cocher
  rendue à 390 px : seule alerte « sans point · sans nœud », attendue avant le rangement). Corrigé à l'écran : étapes
  numérotées deux fois (« 1. 1. ») ; grilles d'aire en pas de 4 (pas de 1 illisible jusqu'à 28), valeurs cherchées
  sur les lignes. Écart à la phase 0 : H14 (outil numérique, f(x) < g(x)) en choix simple et non en case, l'ensemble
  approché ne s'écrivant pas sans ambiguïté ; I16 sans contrainte de forme (A(x) factorisée ou développée). PR #3940.
- 2026-12-13 : #3940 mergée ; worktree de rangement ouvert ; création des brouillons en prod demandée à David.
- 2026-12-13 : 16 brouillons créés en prod par David (ids commités) ; migration de rangement
  `20261213005401_questions_series_seconde_fonctions_rangement_tags.sql` : test d'intégration vert, `security-auditor`
  sans finding bloquant ; mergée (#3942) ; `migration list --linked` : seule en attente ; `db:migrate` demandé à David.
- 2026-12-13 : `db:migrate` joué par David ; 16 modèles rangés et tagués, vérifiés en prod ; relecture demandée.
- 2026-12-13 : lot publié par David (16/16).
- 2026-12-13 : fichier des séries (17) ; simulation prod : 17 prêtes ; essai local (modèle « Notion de fonction
  (essai) » `f0f0c000…`, classe Seconde Locale ; `6897aa8b`, `af6aa5ef`, `0eb2056b`, `6afa0305`, `2d014bcb` absents en
  local, retirés de la copie) : 17 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu côté prof (iPhone) :
  Préparation, deux parties, groupes, bilans en fin de partie, 0 erreur de console.
- 2026-12-13 : 17 séries écrites en prod par David ; vérifiées (17 rattachements, 0 publication attendue) ; ids
  commités, #3948 mergée. Pièges ajoutés au skill `series-chapitre`. Chantier clos, journal archivé.
