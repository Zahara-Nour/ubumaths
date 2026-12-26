# Chantier `series-seconde-vecteurs` — séries « Je vérifie que j'ai compris », Vecteurs (2de)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4048. Chantier clos._

- **État** : 24 séries en prod, rattachées au modèle de chapitre (0 chapitre lié) · **Prochaine action** : aucune ·
  **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire un déplacement : les vecteurs »**, `9eb23326-de05-4de3-9adf-12c17027565a`, grades
  `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 33 points reliés (ADR 0055) : égalité, nul, représentants 2-287, 433, 288 ; produit, colinéarité 2-289, 290 ;
  combinaison 2-291 ; base, coordonnées, norme, AB→ 2-292, 434, 293, 294 ; déterminant 2-295, 435 ; milieu vectoriel
  2-296 ; capacités 2-297 à 303, 436, 437, 493, 494 ; **démonstrations** 2-304, 438 ; **approfondissements** 2-305 à
  310 ; automatisme périmètre 2-401.
- BO : aucun exemple d'algorithme pour cette partie ; « la relation de Chasles est abordée en classe de troisième » ;
  « la relation u→ = x i→ + y j→ est mise en évidence ».

## Inventaire (prod, publiés, 2026-12-13)

43 modèles lus variation par variation (export dans le scratchpad) : 2de, 3e (ff3bd841, d157dfb2, 787cc937), 1re et
Tle spé (barycentre dans l'espace, laissés). **Chaque point a un modèle publié de 2de, sauf 2-493.** **Aucun Cours**,
**aucune Méthode**. Laissés : 7a3b209d (alignement par équation de droite, 2-317) et 6564c2bf (alignement en Python,
2-321) → ch. 11 ; 9f4c4a19 (1re spé).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `1422eeb1`
(v0), `22e8272e` (v0, v1), `37a1b7ab` (v1, v2), `583398f7` (v0 à v3), `5a97d95a` (v0 à v2), `6514d084` (v1),
`84227334` (v1), `8d099a87` (v1), `930711ec` (v0 à v2), `b9f06686` (v0 à v3), `cf08f061` (v0 à v3), `f26e24b9` (v0 à
v2), `f53ad892` (v1), `835b0d8b` (v0, v1), `bd2b748e` (v0, v2), `6bd8366f` (v0 à v2), `d4db2207` (v0, v2), `574142b3`
(v1, v2), `b1b7bfc1` (v1), `31177044` (v2) : **20 à compléter**. `11bce2bf` : seule v5 retenue (la seule avec erreurs
prévues).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-vecteurs-composition.py`](../../wip/questions/series-seconde-vecteurs-composition.py)
(23 séries + 1 de Préparation, modèles × quantité, variations, à écrire, notes, questions). Page à cocher, une section
par série : https://claude.ai/artifact/AQXAmAkTRUJoWNZKAFvz6H (capacité `db`, page brute de `page-a-cocher.ts` sur 37
modèles, regroupée par un script jetable du scratchpad).

| Partie                  | Groupe                             | Notion                       | Types                                 |
| ----------------------- | ---------------------------------- | ---------------------------- | ------------------------------------- |
| Vecteurs et opérations  | Égalité de vecteurs et milieu      | égalité de vecteurs          | Cours · Applications                  |
| Vecteurs et opérations  | Somme de vecteurs                  | somme et relation de Chasles | Cours · Applications                  |
| Vecteurs et opérations  | Produit par un réel et colinéarité | Vecteurs                     | Cours · Applications                  |
| Vecteurs et opérations  | —                                  | Vecteurs                     | Bilan (14)                            |
| Vecteurs et opérations  | Pour aller plus loin               | Vecteurs                     | Problèmes (hors bilan)                |
| Vecteurs dans un repère | Base et coordonnées d'un vecteur   | coordonnées                  | Cours · Applications                  |
| Vecteurs dans un repère | Calculer avec des coordonnées      | Vecteurs                     | Cours · Méthodes · Applications       |
| Vecteurs dans un repère | Distance et milieu                 | milieu et distance           | Cours · Applications · Problèmes      |
| Vecteurs dans un repère | Déterminant et colinéarité         | colinéarité                  | Cours · Applications · Démonstrations |
| Vecteurs dans un repère | Problèmes de géométrie             | Vecteurs                     | Méthodes · Problèmes                  |
| Vecteurs dans un repère | —                                  | Géométrie                    | Bilan (24)                            |
| Vecteurs dans un repère | Pour aller plus loin               | Géométrie                    | Problèmes (hors bilan)                |

**16 modèles à écrire** : 7 cartes (égalité ; somme ; produit et colinéarité ; base et coordonnées ; calculer avec des
coordonnées ; distance et milieu ; déterminant), 7 vrai/faux (un par groupe de Cours), 2 Méthodes (« Quel calcul ? »
avec des coordonnées ; « Quelle méthode ? » pour un problème de géométrie, 2-493). Préparation : « Vecteurs et
translations (3e) » (6 questions).

### Questions posées à David

Réponse de David (2026-12-13) : « oui » à tout : **1. oui** (`niveauxAcceptes: ["3"]`) ; **2. oui** (bilan de la
partie 2 sous « Géométrie ») ; **3. oui** ; **4. oui** (`niveauxPreparation: ["3"]`).

1. Emprunter `d157dfb2` (3e, « Relation de Chasles ») en Applications du groupe Somme et au bilan de la partie 1,
   `niveauxAcceptes: ["3"]` ? Recommandation : oui.
2. Bilan de la partie 2 sous « Géométrie » (branche, nœud commun lu en base) ? Recommandation : oui ; sinon « Vecteurs ».
3. « Pour aller plus loin » de la partie 2 sous « Géométrie » (modèles sous Géométrie repérée, Figures planes, Aires) ?
   Recommandation : oui.
4. Préparation : une série de 3e, `niveauxPreparation: ["3"]` ? Recommandation : oui.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**16 modèles neufs**, en brouillon, `grades: ['2']`, un point de 2de par modèle, rangement = nœud du point. Formes :
**Cours** = 7 cartes à retourner (`courseCard`, chacune un modèle à part, non évaluable) et 7 vrai/faux de 5 variations ;
**Méthodes** = choix **simple** de la démarche, sans calcul. Aucun neuf n'a de case d'écriture : les erreurs prévues
sont les **pièges** des choix (dits ci-dessous). Chaque variation a un coup de pouce et une correction. Titres distincts
des modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Égalité de vecteurs et milieu**

1. C1 Carte « Égalité de vecteurs » : AB→ = déplacement de A vers B (direction, sens, longueur) ; u→ = v→ ⇔ même
   direction, même sens, même longueur ; AB→ = DC→ ⇔ ABCD parallélogramme (éventuellement aplati) ; AA→ = 0→ ; I milieu
   de [AB] ⇔ AI→ = IB→. — 2-287
2. C2 Vrai ou faux, 5 var. : AB→ = BA→ (faux) ; deux vecteurs de même longueur sont égaux (faux) ; AB→ = DC→ donc ABCD
   parallélogramme (vrai) ; AB→ = 0→ ⇔ A = B (vrai) ; I milieu de [AB] ⇔ AI→ = BI→ (faux). ×2 — 2-288

**B. Somme de vecteurs**

3. C3 Carte « Somme de vecteurs » : u→ + v→ = enchaîner les deux déplacements ; Chasles AB→ + BC→ = AC→ ; règle du
   parallélogramme AB→ + AD→ = AC→ ; −AB→ = BA→ ; u→ − v→ = u→ + (−v→). — 2-297
4. C4 Vrai ou faux, 5 var. : AB→ + BC→ = AC→ (vrai) ; AB→ + AC→ = BC→ (faux) ; ‖u→ + v→‖ = ‖u→‖ + ‖v→‖ toujours (faux) ;
   ABCD parallélogramme : AB→ + AD→ = AC→ (vrai) ; AB→ − AC→ = CB→ (vrai). ×2 — 2-297

**C. Produit par un réel et colinéarité**

5. C5 Carte « Produit par un réel, colinéarité » : k·u→ a la direction de u→, même sens si k > 0, sens contraire si
   k < 0, longueur |k| × ‖u→‖ ; colinéaires ⇔ v→ = k·u→ (u→ ≠ 0→) ; 0→ colinéaire à tout vecteur ; avec i→, j→ non
   colinéaires, tout vecteur s'écrit x·i→ + y·j→. — 2-289
6. C6 Vrai ou faux, 5 var. : −2u→ a le sens de u→ (faux) ; ‖3u→‖ = 3‖u→‖ (vrai) ; deux vecteurs colinéaires sont égaux
   (faux) ; 0→ est colinéaire à tout vecteur (vrai) ; v→ = −u→ donc colinéaires (vrai). ×2 — 2-290

**D. Base et coordonnées d'un vecteur**

7. C7 Carte « Base orthonormée et coordonnées » : base orthonormée (i→ ⊥ j→, ‖i→‖ = ‖j→‖ = 1) ; u→ = x·i→ + y·j→ ⇔
   u→(x ; y) ; lire x (déplacement horizontal) et y (vertical) ; OM→(x ; y) ⇔ M(x ; y). — 2-292
8. C8 Vrai ou faux, 5 var. : u→ = 3i→ − j→ a pour coordonnées (3 ; −1) (vrai) ; u→ = 2j→ a pour coordonnées (2 ; 0)
   (faux) ; deux vecteurs égaux ont les mêmes coordonnées (vrai) ; les coordonnées de u→ dépendent du représentant
   (faux) ; une base orthogonale est toujours orthonormée (faux). ×2 — 2-434

**E. Calculer avec des coordonnées**

9. C9 Carte « Calculer avec des coordonnées » : AB→(x_B − x_A ; y_B − y_A) ; u→ + v→(x + x' ; y + y') ; k·u→(kx ; ky) ;
   u→ = v→ ⇔ mêmes coordonnées ; base orthonormée : ‖u→‖ = √(x² + y²). — 2-300
10. C10 Vrai ou faux, 5 var. : AB→(x_A − x_B ; y_A − y_B) (faux) ; 3u→ a pour coordonnées (3x ; 3y) (vrai) ;
    ‖u→‖ = x + y (faux) ; ‖u→‖ = √(x² + y²) dans n'importe quelle base (faux) ; u→(2 ; −1) + v→(−2 ; 1) = 0→ (vrai).
    ×2 — 2-293
11. M1 « Quel calcul ? » choix simple, 5 var. : A et B connus, AB→ ? → x_B − x_A ; A et AB→ connus, B ? → x_A + x ;
    image de A par la translation de vecteur u→ → x_A + x ; D tel que ABCD parallélogramme → AB→ = DC→ ; longueur de
    u→ → √(x² + y²). Pièges : x_A − x_B, x_A − x, AB→ = CD→, x + y. ×3 — 2-294

**F. Distance et milieu**

12. C11 Carte « Distance et milieu » : repère orthonormé : AB = √((x_B − x_A)² + (y_B − y_A)²) ; milieu de [AB] :
    ((x_A + x_B)/2 ; (y_A + y_B)/2) ; ABCD parallélogramme ⇔ [AC] et [BD] ont le même milieu ; en repère non orthonormé,
    pas de formule de distance. — 2-302
13. C12 Vrai ou faux, 5 var. : AB = √((x_B − x_A)² + (y_B − y_A)²) en repère orthonormé (vrai) ;
    AB = (x_B − x_A) + (y_B − y_A) (faux) ; milieu ((x_B − x_A)/2 ; (y_B − y_A)/2) (faux) ; ABCD parallélogramme ⇔ [AC]
    et [BD] ont le même milieu (vrai) ; AB = BA (vrai). ×2 — 2-301

**G. Déterminant et colinéarité**

14. C13 Carte « Déterminant et colinéarité » : base orthonormée : det(u→, v→) = xy' − x'y ; colinéaires ⇔ det = 0 ⇔
    coordonnées proportionnelles ; A, B, C alignés ⇔ AB→, AC→ colinéaires ; (AB) ∥ (CD) ⇔ AB→, CD→ colinéaires. — 2-295
15. C14 Vrai ou faux, 5 var. : det(u→, v→) = xy' + x'y (faux) ; det = 0 ⇔ colinéaires (vrai) ;
    det(AB→, AC→) = 0 ⇔ A, B, C alignés (vrai) ; det(u→, v→) = det(v→, u→) (faux, c'est l'opposé) ; u→(2 ; 3) et
    v→(4 ; 6) colinéaires (vrai). ×2 — 2-435

**H. Problèmes de géométrie**

16. M2 « Quelle méthode ? » choix simple, 6 var. : A, B, C alignés → det(AB→, AC→) = 0 ; ABCD parallélogramme →
    AB→ = DC→ (ou même milieu des diagonales) ; triangle rectangle → trois longueurs et Pythagore ; triangle isocèle →
    deux longueurs ; (AB) ∥ (CD) → det(AB→, CD→) = 0 ; sans repère, I milieu de [AB] → AI→ = IB→ et Chasles. Pièges :
    longueurs pour l'alignement, AB→ = CD→ pour ABCD, colinéarité pour l'angle droit. ×3 — 2-493

Bilans : chaque vrai/faux et chaque Méthode y entre une fois : partie 1 → C2, C4, C6 ; partie 2 → C8, C10, M1, C12, C14,
M2.

**Publiés à compléter (20)** : erreurs prévues sur leurs cases d'écriture (export, puis `update-published-questions.ts`
lancé par David). Variations depuis 0. Une erreur qui vaut la réponse pour un tirage est retirée ou bornée par condition,
et dite au journal.

- `1422eeb1` v0 (w→ = x·i→ + y·j→ lu sur la figure) → case 1 : y (cases échangées), −x, w_x (déplacement lu sur le
  quadrillage, pas en i→) ; case 2 : x, −y, w_y.
- `22e8272e` v0 (AB→ lu) → case 1 : −a (A − B), x_B (coordonnée du point B), b (échange) ; case 2 : −b, y_B, a ; v1
  (u→ lu) → −a, b, x de l'origine ; −b, a, y de l'origine.
- `37a1b7ab` v1 (AB→ = ? AI→, AI→ = ? AB→) → l'inverse (1/2 ↔ 2), l'opposé ; v2 (BA→ = ? IA→, IA→ = ? IB→) → l'opposé,
  1/2.
- `583398f7` v0 → b, −a ; a, −b ; v1 (u→ = a·i→ ou a·j→) → a dans les deux cases, 1 pour le vecteur absent ; v2 → les
  coefficients échangés ; v3 (−p/q i→ + b j→) → p/q (signe perdu), −q/p (fraction renversée), b ; −p/q, −b.
- `5a97d95a` v0, v2 (AB→) → x_A − x_B (ordre), x_A + x_B ; idem en y ; v1 (B connaissant A et AB→) → x_A − u₁, u₁ ;
  y_A − u₂, u₂.
- `6514d084` v1 (x pour l'alignement) → k·r₁ (x_A oublié), x_A − k·r₁, x_A + r₁ (k oublié).
- `84227334` v1 (m pour la colinéarité) → u₂·v₂/v₁ (produit en croix faux), v₁·v₂/u₂, −u₂·v₁/v₂.
- `8d099a87` v1 (v→ = ? u→ sur la figure) → l'opposé (sens oublié), l'inverse (rapport renversé).
- `930711ec` v0, v1 (det) → u₁v₂ + u₂v₁, u₂v₁ − u₁v₂ (opposé), u₁v₁ − u₂v₂ ; v2 (det(AB→, AC→)) → l'opposé, x_B·y_C −
  y_B·x_C (coordonnées des points au lieu des vecteurs), la somme des produits.
- `b9f06686` v0 (u→ + v→) → u₁ − v₁, u₁ + u₂, u₁·v₁ ; v1 (u→ − v→) → v₁ − u₁, u₁ + v₁ ; v2 (AB→ + BC→) → x_A − x_C, x_C −
  x_B (BC→ seul), x_B − x_A (AB→ seul) ; v3 (p u→ + q v→) → p·u₁ + v₁ (q oublié), u₁ + q·v₁ (p oublié), p·u₁ − q·v₁.
- `cf08f061` v0 à v3 (norme) → x + y, x² + y² (racine oubliée), √(x + y) ; v3 en décimaux de même.
- `f26e24b9` v0 (k·u→) → u₂ (k sur la première seule), k + u₁ ; v1 (±p/q u→) → l'opposé, p·q·r (× p sans ÷ q) ; v2 (k tel
  que v→ = k u→) → d/n (rapport renversé), n (d oublié), −n/d.
- `f53ad892` v1 (m pour le parallélisme) → k·r₂ (y_C oublié), y_C − k·r₂, y_C + r₂.
- `835b0d8b` v0 (det = 0) → 2·u_x·u_y·k (signe) ; v1 (y = u_y k) → u_x k, k.
- `bd2b748e` v0 (u_x k) → u_x, k, u_y k ; v2 (u_x y = u_y x) → u_x x, u_y y.
- `6bd8366f` v0 (AG→ = k/(k+1) AB→) → 1/(k+1), k, (k+1)/k ; v1 (G) → x_A + m₁ (1/3 au lieu de 2/3), le milieu de [AB] ;
  v2 (isobarycentre) → la somme sans diviser, la moyenne de A et B seuls.
- `d4db2207` v0 (2) → 1, 1/2 ; v2 (2/3) → 1/3, 1/2, 2.
- `574142b3` v1 (2) → 1, 1/2 ; v2 (milieu) → (x_B − x_A)/2, x_A + x_B.
- `b1b7bfc1` v1 (−1) → 1, 2.
- `31177044` v2 (aire ab/4) → ab/2 (½ ou sin oublié), ab.

Préparation : ses deux modèles de 3e n'ont que des choix (aucune case d'écriture).

## Journal

- 2026-12-13 : chapitre retrouvé, 33 points relevés, 43 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-13 : découpage et composition validés par David (« oui »), avec les quatre recommandations ; phase 0 du lot
  proposée.
- 2026-12-13 : phase 0 du lot validée (« oui ») ; worktree ouvert.
- 2026-12-13 : lot écrit. **16 neufs** (`docs/wip/questions/series-seconde-vecteurs.py` → `scripts/questions/2-series-vecteurs/`) :
  specs vertes, aucun avertissement ; simulation contre la prod : 16 à créer, aucun titre en base ; essai en base locale
  (copie) : 16 brouillons, aperçu admin de M1 et C9 vu sur iPhone (`pnpm voir`), 0 erreur de console (verso en miroir :
  artefact connu de la capture WebKit). **20 publiés** (`docs/wip/questions/series-seconde-vecteurs-publies.py` →
  `scripts/questions/2-series-vecteurs-publies/`, lot `series-2de-vecteurs`) : 119 erreurs prévues, specs vertes, plus
  aucun avertissement ; simulation : 20 cibles, 125 preuves rouges, aucun refus ; seuls `expectedErrors` et des specs
  « incorrect » remplacées par leur version avec message changent. **Écart à la phase 0** : une erreur qui peut valoir
  la réponse pour un tirage est retirée, **sauf** dans les 13 cases qui n'en auraient sinon aucune (`b9f06686` v0, v1,
  v3 ; `583398f7` v2 ; `6bd8366f` v1 case 2, v2 ; `574142b3` v2) : le juge et le QCM l'ignorent d'eux-mêmes sur le
  tirage où elle tombe juste (`src/lib/questions/expected-errors.ts`, `choice-from-errors.ts`, vérifié). Erreurs
  retirées (collision mesurée sur 1 500 tirages) : échanges de cases quand a = b, « coordonnées des points » du
  déterminant, `x² + y²` en v3 de `cf08f061`, d/n et n de `f26e24b9` v2, etc. (liste dans le générateur). PR #4039.
- 2026-12-13 : #4039 mergée (CI verte). Worktree de rangement ouvert (`ubumaths-wt-series-seconde-vecteurs-rangement`,
  branche `feat/series-seconde-vecteurs-rangement`), qui reçoit les ids.

Écritures en prod, par David :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-vecteurs-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-seconde-vecteurs-rangement/scripts/questions/2-series-vecteurs --publier
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-vecteurs-rangement/scripts/update-published-questions.ts --lot series-2de-vecteurs --publier
```

- 2026-12-14 : 16 brouillons créés en prod par David (16 `draft` vérifiés), ids commités. Migration
  `20261214062734_questions_2de_vecteurs_rangement_tags.sql` : test 625 verts avec, 5 échecs sans ;
  `security-auditor` sans finding bloquant. PR #4041. Erreurs prévues des 20 publiés pas encore écrites
  (2/20 en ont en prod) ; le lot est sur `main` depuis #4039, commande depuis le dépôt principal :

```bash
pnpm tsx scripts/update-published-questions.ts --lot series-2de-vecteurs --publier
```

- 2026-12-14 : erreurs prévues écrites en prod par David sur les 20 publiés (20/20 vérifiés). #4041 mergée ;
  `migration list --linked` : seule `20261214062734` en attente. `db:migrate` demandé à David.
- 2026-12-14 : `db:migrate` par David ; 16/16 rangés et tagués en prod (vérifié). Relecture validée par David (« je
  valide »). Simulation de `publier-lot` : 16 brouillons passent le contrôle. Publication, par David :
  `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/2-series-vecteurs --publier`
- 2026-12-14 : `creer-series-chapitre --publier` lancé par David : 24 enregistrées, 24 rattachées, 0 publication
  (0 chapitre lié). Vérifié en prod : 24 séries rattachées au modèle, aucune sans notion ni partie, 1 en section
  Préparation. PR #4048 (fichier avec ses ids, générateur). Deux pièges ajoutés au skill (commande
  `update-published-questions` à donner depuis le dépôt principal ; `pnpm voir --ordi` pour le bas du bloc).
- Préparations des niveaux suivants : en 1re spé, deux lignes attendaient des Cours de 2de sur les vecteurs.
  - ch. 7 Produit scalaire, « Vecteurs et distances dans un repère orthonormé » (« un Cours de vecteurs ») :
    C9 `f7ed03ed` « Cours : calculer avec des coordonnées » et C7 `3d4b2216` « Cours : base orthonormée et
    coordonnées d'un vecteur » en tête. Le projeté orthogonal reste sans modèle.
  - ch. 8 Géométrie repérée, « Milieu et distance dans un repère orthonormé » : C11 `1eb05c54` « Cours : distance et
    milieu dans un repère » en tête (la ligne attendait surtout un Cours d'équations de droites, toujours absent).
    Proposé à David, à faire par le fichier de chaque chapitre (simulation, puis `--publier` par David).
- 2026-12-14 : à la demande de David, les deux Préparations de 1re spé complétées (#4052) : `--publier` par David,
  2 séries complétées, vérifiées en prod.
