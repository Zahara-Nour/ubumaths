# Chantier `series-3e-fonctions-affines` — séries « Je vérifie que j'ai compris », Fonctions affines (3e)

## Reprendre ici

_Mis à jour le 2026-12-15._

- **État** : découpage et composition proposés sur une page unique (validations 1 et 2 réunies) · **Prochaine
  action** : à la réponse de David, phase 0 du lot (11 modèles neufs, 2 publiés complétés, correction de `b213f446`,
  migration de rangement) · **En attente de David** : « oui » ou remarques sur la page et les 5 questions ·
  **Pièges en cours** : titres de groupe du ch. 7 déjà pris (« Définition et image », « Représentation graphique ») ·
  **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Lire une droite : les fonctions affines »**, `112d8ebb-68c8-4ca2-b96a-d6f2903632fd`, grades
  `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés :
  - nœud « Fonctions affines » (`01303d39`, notion, Fonctions) : **3-044** (reconnaître une fonction affine,
    expression ou droite), **3-066** (calculer une image) ;
  - nœud « coefficient directeur et ordonnée à l'origine » (`e3f91bf9`) : **3-045** (lire graphiquement b),
    **3-067** (lire graphiquement a).
- Sous-nœuds de « Fonctions affines » : « expression et droite » (`7e573da7`), « coefficient directeur et ordonnée à
  l'origine », « équations », « variations et signe » (2de), « fonction linéaire » (ch. 7).
- BO : « Définir et utiliser les fonctions affines. Déterminer graphiquement les coefficients d'une fonction
  affine. » Aucun prolongement.

## Inventaire (prod, publiés, 2026-12-15)

3e sur les points : `2d29792b` (vocabulaire, choix, 4 var.), `0d43f797` (reconnaître sur l'expression, 12), `1c5bce2c`
(reconnaître sur la courbe, 12 images), `9414e0a3` (a et b sur l'expression, 8), `15ddcc75` (image, 6), `7c07749c`
(point sur la droite, 2), `c64028b0` (lire b, 3), `0d0e88f5` (a entier, 2), `b9771108` (a fractionnaire, 2),
`51a8db37` (expression lue sur la droite, 3), `b213f446` (tracer, 5 ; rangé sous 3-039, à déplacer), `8725107f`
(expression par deux images, 3e et 2de, point 2-322). Brouillon `27ac630c` (« Relier une droite à sa fonction
affine », chantier « associer ») en attente de l'essai de David.

Voisins lus : `c94c0a9d` (Méthode image ou antécédent avec f(x) = 3x − 2, ch. 5) ; 2de en notation mx + p (`3d2b0f2b`,
`84509189`, `912d267f`, `ddb2bf4e`, `1354f768`, `d49de3f3`, variations et signe) : non repris ; 4e `cb545bd7`,
`e678f1d0` (formules, tarifs) : déjà au ch. 5 ; 5e `d4f38d30`, `d4d56c1b` (coordonnées) pour la Préparation.
Aucun Cours ni Méthode de 3e sur les fonctions affines, aucun Problème propre.

`question:specs --template` : tout vert. Sans erreur prévue sur les variations retenues : `15ddcc75` (v0),
`d4f38d30` (v0, Préparation) → complétés dans le lot. `b213f446` v0 : point B(1 ; ±6) de la correction hors du repère
pour a = b = ±3 (alerte de la page à cocher) → corrigé dans le lot. 3-039 garde 9 modèles publiés après le
déplacement de `b213f446`.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-fonctions-affines-composition.py`](questions/series-3e-fonctions-affines-composition.py)
(`--total` : 74 questions dans le bloc et la Préparation, plus 2 cartes ; 12 séries du bloc).
Page unique : https://claude.ai/artifact/1YaiTxRbJw1tmssYT3MiXL (découpage et composition en tête, puis les 15 modèles
publiés retenus).

| Partie            | Groupe                           | Notion                                        | Types                                       |
| ----------------- | -------------------------------- | --------------------------------------------- | ------------------------------------------- |
| Fonctions affines | Expression d'une fonction affine | expression et droite                          | Cours · Méthodes · Applications · Problèmes |
| Fonctions affines | Droite d'une fonction affine     | expression et droite                          | Cours · Méthodes · Applications             |
| Fonctions affines | Coefficients lus sur la droite   | coefficient directeur et ordonnée à l'origine | Cours · Méthodes · Applications · Problèmes |
| Fonctions affines | —                                | Fonctions affines                             | Bilan (15 q.)                               |

**11 modèles à écrire** (`grades: ['3']`) : 2 cartes (C1 la fonction affine ; C4 lire a et b sur la droite), 3
vrai/faux (C2, C3, C5), 3 Méthodes (M1 à M3), 3 Problèmes (P1 tarif affine, P2 deux tarifs, P3 droite en contexte).
Préparation : « Repère et coordonnées » (4 q., 5e).

### Questions posées à David

1. Une partie, trois groupes (deux sous « expression et droite », un sous « coefficient directeur et ordonnée à
   l'origine »), un bilan sous « Fonctions affines » ? Recommandation : oui.
2. Noms de groupe distincts de ceux du ch. 7 ? Recommandation : oui.
3. Pas de « Pour aller plus loin » ; `8725107f` réduit à sa variation 0 ? Recommandation : oui.
4. Préparation « Repère et coordonnées » (5e), `niveauxPreparation` = `["5"]`, `niveauxAcceptes` vide ?
   Recommandation : oui.
5. Déplacer `b213f446` sous 3-044 et « expression et droite » dans la migration du lot ? Recommandation : oui.
