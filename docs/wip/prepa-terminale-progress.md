# Préparations de Terminale (Tle spé et Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-15, écrit en prod et relu ; PR #4117 en cours de merge._

- **État** : 15 Préparations complétées en prod par David (`--publier`, 10 fichiers, 15 « complétée ») ; relu en
  prod : composition de chaque série identique au fichier, ordre compris ; journaux d'année à jour · **Prochaine
  action** : après le merge de #4117, archiver ce journal (`docs/archive/wip/`) · **En attente de David** : rien ·
  **Pièges** : Ajustement (Tle comp.) dans la PR #4114 ; quantités copiées des séries de 1re spé (2 ou 3 pour
  quelques méthodes) · **Worktree** : `../ubumaths-wt-prepa-terminale` (retiré par `pr:merger`).

---

## Origine

Recommandation validée par David le 2026-12-13 (journaux `terminale-spe-progress.md` et
`terminale-comp-progress.md`, fin de « Préparations à revoir ») : mettre les Cours de 1re spé en tête des
Préparations faites avant leur écriture, et proposer un petit lot de modèles de 1re spé pour les manques.

## Manques relus en prod (2026-12-15)

| Manque noté                                        | Constat en prod                                                                                                                                                 | Proposition                                                                |
| -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Fonction cube (Tle spé ch. 3)                      | **Comblé** en 2de : `98892db9` résoudre graphiquement x³ = k, `52e58bd6` x³ < k, `e7b37987` x³ = k, `811f6004` x³ < k                                           | Ajouter à « Fonctions de référence » (déjà `niveauxPreparation` 2de)       |
| Factoriser par la plus haute puissance (ch. 3)     | Aucun modèle de 1re ; c'est une technique de Tle (« terme prépondérant », « par quoi factoriser » déjà dans les séries des limites de Tle spé)                  | Ligne close : pas un manque de 1re                                         |
| uₙ₊₁ = f(uₙ) au niveau 1re (Tle spé ch. 1)         | 1re spé : modes de génération, relations de récurrence (cours et méthodes) ; l'étude de uₙ₊₁ = f(uₙ) (escalier, limite) n'existe qu'en Tle, où elle est traitée | Ligne close ; ajouter le Cours de 1re « deux façons de définir une suite » |
| Suites arithmético-géométriques (ch. 1, Tle comp.) | Hors programme de 1re spé ; modèles `T_SPE` et `T_COMP` publiés (méthode, cours, limite)                                                                        | Ligne close : pas un manque de 1re                                         |

Conclusion : **aucun modèle neuf à écrire** (le petit lot prévu n'a plus d'objet).

## Proposition (phase 0, à valider)

Cartes et Cours de 1re spé (2de pour la fonction cube) ajoutés **en tête** de chaque Préparation. Rien n'est retiré.

### A. Tle spé

| Préparation                                  | Ajouts proposés                                                                                                                                                              |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Suites · Notations et calcul de termes       | `57129cb5` Cours : deux façons de définir une suite                                                                                                                          |
| Suites · Suites géométriques                 | `6586e882` Démontrer qu'une suite est géométrique (étapes)                                                                                                                   |
| Suites · Seuil                               | `8222c89c` Méthode : trouver un seuil, par le calcul ou par un algorithme ?                                                                                                  |
| Limites · Fonctions de référence (2de)       | `98892db9` Résoudre graphiquement x³ = k · `52e58bd6` Résoudre graphiquement x³ < k (en fin, après la racine carrée)                                                         |
| Convexité · Dériver avec les formules de 1re | `f22234af` Cours : tableau des dérivées usuelles · `41b6bf9f` Cours : formules des opérations sur les dérivées · `685c7096` Méthode : quelle formule pour dériver ?          |
| Convexité · Tangente et sens de variation    | `8784b67b` Cours : équation de la tangente en a · `8556b0dd` Cours : signe de f′ et sens de variation                                                                        |
| Logarithme · Calculer et résoudre avec exp   | `895aad2a` Carte : propriétés algébriques de l'exponentielle · `5e1c0c60` Carte : signe et variations de exp                                                                 |
| Produit scalaire · dans le plan              | `0ebecd18` Carte : projection et cosinus · `22a2d052` Carte : base orthonormée · `697cb2b9` Carte : symétrie et bilinéarité · `11218e79` Carte : carré d'une somme et normes |
| Produit scalaire · Orthogonalité et projeté  | `5e286aae` Carte : orthogonalité et produit scalaire · `008c9e6d` Carte : Al-Kashi et angle de deux vecteurs                                                                 |
| Binomiale · Variable aléatoire et loi        | `e7ee2fb2` Cours : valeurs possibles d'une variable aléatoire                                                                                                                |
| Trigo · Le cercle trigonométrique            | `9e5300fe` Carte : cercle trigonométrique, radian, longueur d'arc · `126aa951` Carte : enroulement et image d'un réel                                                        |
| Trigo · Cosinus et sinus d'un réel           | `782472cf` Carte : valeurs remarquables · `392889bd` Carte : angles associés sur le cercle                                                                                   |

Inchangées : Sens de variation, Notion de limite (Cours déjà en tête) ; Calculer avec l'exponentielle (3 Cours) ;
Équations de droites, Équa. diff. (cartes déjà en tête) ; Dénombrement, Vecteurs, Systèmes (2de, aucune carte de
1re qui convienne).

### B. Tle comp.

| Préparation                         | Ajouts proposés                                                                                                                                                                                          |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Suites géométriques                 | `8222c89c` Méthode : trouver un seuil, par le calcul ou par un algorithme ?                                                                                                                              |
| Dérivées et variations (continuité) | `f22234af` Cours : tableau des dérivées usuelles · `821df556` Cours : dérivée d'un produit · `8556b0dd` Cours : signe de f′ et sens de variation · `d9b413d1` Méthode : étapes de l'étude des variations |
| La fonction exponentielle (ln)      | `895aad2a` Carte : propriétés algébriques de l'exponentielle                                                                                                                                             |

Inchangées : Binomiale, Convexité, Géométrique, Équa. diff., Densité (Cours déjà en tête) ; Intégration (5e, pas
de Cours de 1re) ; Ajustement (PR #4114).

### C. Journaux d'année

Lignes « À revoir quand » mises à jour (Tle spé ch. 1 et 3, Tle comp. ch. 1) ; paragraphe « 1re spé complète »
clos par un renvoi à ce journal.

## Journal

- 2026-12-15 : inventaire, relecture des manques en prod, phase 0 écrite.
- 2026-12-15 : phase 0 validée par David (« je valide ») ; ajouts écrits par script, simulation : 15 séries « à
  compléter », 0 refus.
- 2026-12-15 : `--publier` lancé par David, 15 séries complétées ; relecture en prod : 15 compositions conformes.
