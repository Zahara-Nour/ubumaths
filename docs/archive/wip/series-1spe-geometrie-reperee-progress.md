# Chantier `series-1spe-geometrie-reperee` — séries « Je vérifie que j'ai compris », Géométrie repérée (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-13, chantier clos._

- **État** : 16 séries écrites en prod par David, rattachées au modèle de chapitre (2 de Préparation, 0 série typée
  sans notion ni partie, 0 chapitre de classe lié) ; fichier avec ses ids commité · **Prochaine action** : aucune ·
  **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : retirés au merge.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Calculer pour démontrer : la géométrie repérée »**, `aa4c302c-bfd1-4ba3-b970-f155074f486f`,
  `1_SPE`. Chapitres de classe liés : 0. Aucune série rattachée.
- 14 points reliés (ADR 0055), tous de la rubrique « Géométrie repérée ».

## BO (transcription `1_SPE.md`)

- Contenus : vecteur normal, n⃗(a ; b) normal à ax + by + c = 0 ; projection orthogonale d'un point sur une droite ;
  équation de cercle.
- Capacités : équation par un point et un vecteur normal (330) ; coordonnées du projeté (331) ; équation d'un cercle
  par centre et rayon, l'utiliser (332, 418) ; reconnaître une équation de cercle, centre et rayon (333, 419) ;
  utiliser un repère pour étudier une configuration (437).
- **Ni démonstration ni algorithme.** Approfondissements : points équidistants de l'axe des abscisses et d'un point
  (334) ; intersection d'un cercle (335) ou d'une parabole (420) avec une droite parallèle à un axe.

## Points et rangement (prod)

| Rangement                                                     | Points                                     |
| ------------------------------------------------------------- | ------------------------------------------ |
| sous-notion vecteur normal et équation de droite (`e6186567`) | 327, 417, 330                              |
| sous-notion projeté orthogonal (`c5066dfa`)                   | 328, 331                                   |
| sous-notion équation de cercle (`d1c5d2c7`)                   | 329, 332, 418, 333, 419                    |
| notion Géométrie repérée (`41a2f42a`)                         | 437, 334 [appr.], 335 [appr.], 420 [appr.] |

## Inventaire (prod, publiés, 2026-12-13)

19 modèles publiés de 1re spé, exportés et lus variation par variation (scratchpad). Points **sans modèle** : 1SPE-417
et 1SPE-328. **Aucune carte, aucune Méthode, aucun Problème en contexte** ; un « à savoir » à choix (47d451b4) → Cours.
Aucun brouillon sur ces points. Prérequis de 2de publiés (nœuds « équations de droites », « vecteur directeur »,
« milieu et distance », « intersection de deux droites »). 9f4c4a19 (1re spé, 437) est rangé sous « milieu et
distance » (2de), dans le même sous-arbre Géométrie repérée : pas de déplacement proposé.

**Erreurs prévues** (`question:specs --file`) : 21 des retenus n'en ont pas sur au moins une case d'écriture —
15 de 1re spé (71d10661, e710f32f, 518f7f0b, 81811b59, c2add21a, 9bea5ec2, f6c423de, 3a6583b5, a6d7b414, 60a428b9,
9f4c4a19, bbafb6dd, 64f54fc1, a98fd3cf, 8cbfcf4b) et 6 de 2de en Préparation (36c21f21, d8a958ba, 7c0f1c1a,
718b7183, 59f818c4, 576e8aed). Sans avertissement : 47d451b4, 1602c40d, d7ad48d8 (choix), 75a03073.

## Découpage et composition (validations 1 et 2 réunies)

Page à cocher par série : https://claude.ai/artifact/6fLiMNfTRGN4z3J5KJtwkP (capacité `db`). Données :
[`questions/series-1spe-geometrie-reperee-composition.py`](../../wip/questions/series-1spe-geometrie-reperee-composition.py).
**14 séries en deux parties + 2 de Préparation ; 15 modèles à écrire** (4 cartes, 2 Cours à choix, 7 Méthodes dont 3
étapes à ranger, 2 Problèmes en contexte) ; **21 publiés à compléter d'erreurs prévues**.

| Partie                        | Groupe                               | Rangement                            | Nom de groupe | Types                           |
| ----------------------------- | ------------------------------------ | ------------------------------------ | ------------- | ------------------------------- |
| Droites et projeté orthogonal | Vecteur normal et équation de droite | vecteur normal et équation de droite | non           | Cours · Méthodes · Applications |
| Droites et projeté orthogonal | Projeté orthogonal                   | projeté orthogonal                   | non           | Cours · Méthodes · Applications |
| Droites et projeté orthogonal | Bilan (~11 q.)                       | Géométrie repérée                    | —             | Bilan                           |
| Cercles et configurations     | Équation de cercle                   | équation de cercle                   | non           | Cours · Méthodes · Applications |
| Cercles et configurations     | Configurations dans un repère        | Géométrie repérée                    | oui           | Méthodes · Problèmes            |
| Cercles et configurations     | Pour aller plus loin                 | Géométrie repérée                    | oui           | Problèmes (hors bilan)          |
| Cercles et configurations     | Bilan (~11 q.)                       | Géométrie repérée                    | —             | Bilan                           |

Préparation (`niveauxPreparation: ["2"]`) : « Équations de droites dans un repère » (6 q.) ; « Milieu et distance dans
un repère orthonormé » (5 q.).

Modèles à écrire : A1 carte vecteur normal, A2 normal ou directeur (417), A3 quel vecteur normal prendre, A4 étapes
(point et vecteur normal) ; B1 carte projeté (328), B2 caractériser le projeté, B3 étapes (coordonnées du projeté),
B4 distance d'un point à une droite : que calculer ; C1 carte équation de cercle, C2 lire centre et rayon, C3 étapes
(compléter les carrés), C4 équation du cercle : que calculer ; D1 choisir un repère, D2 phare et bateau, D3 route
tangente à un rond-point. Détail : page et fichier de données.

Recommandations : bilans sans carte ni étapes à ranger, sans approfondissement ; série courte acceptée (Projeté ·
Applications, 6 q.) ; au-delà d'une dizaine (12 q.) : Vecteur normal · Applications (cinq gestes), Équation de cercle
· Applications (écrire et reconnaître). Écartés : 6e074f0e, c23f5a94 (2de), 044a3ae3 (déjà au ch. 7).

### Questions (validations 1 et 2)

1. Deux parties, chacune avec son bilan (~11 q.) ? Recommandation : deux.
2. Équation de cercle en un seul groupe, ou deux (écrire ; centre et rayon) ? Recommandation : un seul.
3. Problèmes en contexte D2 (phare et bateau) et D3 (route tangente à un rond-point) ? Recommandation : les deux.
4. Méthode D1 « choisir un repère » ? Recommandation : oui.
5. Préparation : deux séries de 2de, `niveauxPreparation: ["2"]` ? Produit scalaire et forme canonique sont de la
   même année : pas en Préparation.
6. Compléter les erreurs prévues des 21 publiés retenus dans le lot (règle du 2026-12-13) ? Je le fais, sauf avis
   contraire.

## Réponse de David (validations 1 et 2, 2026-12-13)

« Je valide tes recos » : les six recommandations sont retenues — deux parties (Q1) ; équation de cercle en un seul
groupe (Q2) ; D2 et D3 (Q3) ; Méthode D1 (Q4) ; Préparation de 2de, `niveauxPreparation: ["2"]` (Q5) ; erreurs
prévues des 21 publiés complétées dans le lot (Q6).

## Lot des modèles : phase 0 (validation 3)

**15 modèles neufs**, en brouillon, `grades: ['1_SPE']`, un point de 1re spé chacun, rangés sous le nœud de leur
point (migration de rangement). Marqueur « question de cours » sur les Cours et les Méthodes ; **4 cartes**
(`courseCard`, modèles à part, jamais en bilan). Chaque variation a un coup de pouce. Méthodes : choix simple ou
étapes à ranger, sans calcul. Pas de variable `e`. Titres distincts de la prod (« Cours : », « Méthode : »).
Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).
Erreurs prévues : les cases à choix et à étapes n'en portent pas (leurs **pièges** sont les mauvais choix, chacun
avec son explication dans la correction) ; D2 et D3, trois par case d'écriture.

**A. Vecteur normal et équation de droite** (4)

1. Carte : vecteur normal (non nul, orthogonal à un vecteur directeur) ; n⃗(a ; b) normal à ax + by + c = 0 ; une
   droite de vecteur normal n⃗(a ; b) a une équation ax + by + c = 0 — 1SPE-327
2. Cours : normal ou directeur ? (ax + by + c = 0 → n⃗(a ; b), u⃗(−b ; a) ; tout vecteur non nul colinéaire à n⃗ est
   normal ; droites perpendiculaires ⇔ vecteurs normaux orthogonaux, parallèles ⇔ colinéaires ; pièges (b ; a),
   (a ; c), (−b ; a)) — choix, 3 var. — 1SPE-417
3. Méthode : quel vecteur normal prendre ? (perpendiculaire à (AB) par C → AB⃗ ; médiatrice de [AB] → AB⃗ et le
   milieu ; hauteur issue de A → BC⃗ ; tangente en A au cercle de centre Ω → ΩA⃗ ; pièges AC⃗, un vecteur directeur) —
   choix simple, 4 var. — 1SPE-330
4. Méthode : équation par un point A et un vecteur normal n⃗ — étapes à ranger, 2 var. (AM⃗·n⃗ = 0 développé ; ou
   ax + by + c = 0 puis c par A) — 1SPE-330

**B. Projeté orthogonal** (4)

1. Carte : H ∈ d et (MH) ⊥ d ; MH distance de M à d, la plus courte — 1SPE-328
2. Cours : caractériser le projeté (H ∈ d et MH⃗·u⃗ = 0 ; H ∈ d et MH⃗ colinéaire à n⃗ ; M ∈ d ⇒ H = M ; pièges
   MH⃗·n⃗ = 0, H ∈ d seul) — choix, 3 var. — 1SPE-328
3. Méthode : coordonnées du projeté — étapes à ranger, 2 var. (perpendiculaire Δ puis système ; colinéarité de MH⃗
   et n⃗ avec H ∈ d) — 1SPE-331
4. Méthode : distance de M à d, que calculer ? (MH, H projeté ; pièges MA pour A quelconque de d, norme de n⃗,
   distance OM) — choix simple, 2 var. — 1SPE-331

**C. Équation de cercle** (4)

1. Carte : ΩM² = r² ⇔ (x − a)² + (y − b)² = r² ; x² + y² + αx + βy + γ = 0 : cercle, point ou vide — 1SPE-329
2. Cours : lire centre et rayon sur (x − a)² + (y − b)² = k (centre (a ; b), rayon √k ; (x + 2)² → −2 ; k < 0 →
   aucun point ; pièges centre (−a ; −b), rayon k, rayon k/2) — choix, 3 var. — 1SPE-329
3. Méthode : centre et rayon de x² + y² + αx + βy + γ = 0 — étapes à ranger, 2 var. (regrouper, compléter les deux
   carrés, écrire (x − a)² + (y − b)² = k, conclure selon le signe de k) — 1SPE-419
4. Méthode : équation du cercle, que calculer ? (centre et point → r² = ΩA² ; diamètre → milieu et AB²/4 ; centre
   et tangente → distance du centre à la droite ; pièges r = ΩA², le milieu pris pour rayon) — choix simple,
   3 var. — 1SPE-332

**D. Configurations dans un repère** (3)

1. Méthode : choisir un repère (carré → (A ; AB⃗, AD⃗), orthonormé ; rectangle 4 × 3 → unité 1, pas (A ; AB⃗, AD⃗) ;
   triangle rectangle en A → origine A, axes sur les côtés de l'angle droit) — choix simple, 3 var. — 1SPE-437
2. Problème, phare et bateau : émetteur en Ω de portée r, route droite d'équation donnée : coordonnées du point de
   la route le plus proche (projeté), sa distance (valeur exacte), le bateau capte-t-il ? (choix) — 3 cases, 2 var.
   (équation cartésienne ; route par deux points) — 1SPE-437. Erreurs : projeté pris au pied vertical (même
   abscisse que Ω) ; distance au carré ; distance Ω-origine ; vecteur directeur pris pour normal.
3. Problème, route tangente à un rond-point : rond-point de centre Ω, la route le touche en A : équation de la route
   (vecteur normal ΩA⃗), puis l'abscisse du point où elle coupe l'axe des abscisses — 2 cases, 2 var. — 1SPE-437.
   Erreurs : ΩA⃗ pris comme directeur (droite (ΩA)) ; droite passant par Ω ; signe de c ; ordonnée à l'origine
   donnée pour l'abscisse.

**Erreurs prévues des 21 publiés** (export de la prod → `update-published-questions.ts`, lancé par David) : trois
par case d'écriture qui n'en a pas, rien d'autre ne change ; chaque erreur a sa spec `incorrect`.

| Modèle                            | Cases sans erreur                | Erreurs prévues                                                                                                                                              |
| --------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 71d10661 vecteur normal           | v1–v7                            | (−b ; a) directeur pris pour normal ; (b ; a) ; (a ; c) ou (m ; 1), (1 ; m) sur la réduite ; mauvais coefficient de colinéarité (k·a au lieu de k·b) ; signe |
| e710f32f point et normal          | v1–v3                            | n⃗ pris pour directeur (bx − ay + … = 0) ; c de signe opposé ; droite passant par l'origine (c = 0) ; pente −b/a au lieu de −a/b (réduite)                   |
| 518f7f0b perpendiculaire          | v1–v3                            | parallèle à d au lieu de perpendiculaire ; pente −m au lieu de −1/m ; pente 1/m ; droite qui ne passe pas par A (ordonnée de d gardée)                       |
| 81811b59 hauteur                  | v1–v3                            | médiatrice (passe par le milieu) ; vecteur normal pris sur le mauvais côté (AB⃗ pour la hauteur issue de B) ; côté (AC) lui-même ; signe de c                |
| c2add21a médiatrice               | v1–v3                            | droite par A (ou B) au lieu du milieu ; (AB) elle-même ; AB⃗ pris pour directeur ; pente −k/h inversée                                                       |
| 9bea5ec2 projeté                  | v1–v3 (2 cases)                  | pied vertical (même abscisse que M) ; pied horizontal ; coordonnées échangées ; symétrique de M par rapport à d                                              |
| f6c423de distance                 | v1–v3                            | MH² (sans racine) ; distance à un point de la droite (A) ;                                                                                                   | ax + by + c | sans diviser par √(a² + b²) |
| 3a6583b5 cercle centre-rayon      | v1–v3                            | signes du centre inversés ; r au lieu de r² ; 2r                                                                                                             |
| a6d7b414 centre et point          | v1–v4                            | signes inversés ; ΩA au lieu de ΩA² ; diamètre : AB² au lieu de AB²/4, centre A ; développée : carrés du centre oubliés                                      |
| 60a428b9 centre et rayon          | v1–v4 (3 cases)                  | centre de signes inversés (+α/2) ; centre α au lieu de α/2 ; rayon r² ; rayon sans le terme constant (√(a² + b²)) ; v3 : coefficient de x² non divisé        |
| 9f4c4a19 configuration            | v2, v3                           | y_J = 1/4 (BJ lu depuis C) ; IJ = √5/4 au lieu de IJ² ; IJ² = 1/2 − 1/4 (différences non élevées au carré)                                                   |
| bbafb6dd synthèse                 | 4 cases (coordonnées de I, de H) | coordonnées échangées ; H = I ; projeté pris au pied vertical                                                                                                |
| 64f54fc1 équidistants             | v1, v2                           | b au lieu de b/2 ; 2b ; −b² (signe) ; 2b²                                                                                                                    |
| a98fd3cf cercle ∩ droite          | v1–v3                            | p − √(25 − d²) (la plus petite) ; p + 25 − d² (sans racine) ; p + d ; nombre : 2 quand tangente                                                              |
| 8cbfcf4b parabole ∩ droite        | v1–v3                            | a·k + b·k + c ; la plus petite abscisse ; nombre 2 au lieu de 0 (sens de la parabole) ; 1                                                                    |
| 36c21f21 directeur (2de)          | v1–v3                            | (a ; b) (normal) ; (b ; −a) mal lu ; (m ; 1) ; (1 ; p)                                                                                                       |
| d8a958ba point et directeur (2de) | v1, v2                           | u⃗ pris pour normal (u1 x + u2 y + … = 0) ; signe de c ; y = x_A (v2)                                                                                        |
| 7c0f1c1a cartésienne (2de)        | v2–v4                            | c de signe opposé ; coordonnées échangées ; mx + y + p = 0 ; dénominateur oublié                                                                             |
| 718b7183 intersection (2de)       | v1–v3 (2 cases)                  | x seul juste, y calculé avec la mauvaise pente ; x = (p1 − p2)/(m1 − m2) (signe) ; coordonnées échangées                                                     |
| 59f818c4 milieu (2de)             | v1–v3 (2 cases)                  | demi-différence ; somme sans diviser par 2 ; B = (A + I)/2 (v2) ; moitié de x_I                                                                              |
| 576e8aed distance (2de)           | v1, v2                           | AB² sans racine ; différences non élevées au carré ; √(Δx + Δy)                                                                                              |

Les messages se recopient de `question:specs` (« obtenu »). Une case où une erreur tombe sur la bonne réponse pour
certains tirages : erreur écartée ou tirage borné, dit dans le journal.

### Question (validation 3)

Phase 0 telle que listée : 15 neufs (lettres A1 à D3) et les erreurs prévues des 21 publiés ?

## Lot : essai (2026-12-13)

- Phase 0 validée par David (« oui »). Worktree `../ubumaths-wt-series-1spe-geometrie-reperee`, branche
  `feat/series-1spe-geometrie-reperee`.
- Générateur `docs/wip/questions/series-1spe-geometrie-reperee.py` → 15 fichiers dans
  `scripts/questions/1spe-series-geometrie-reperee/`. Étapes à ranger (A4, B3, C3) : ordre affiché `['3','0','1','2']`
  relevé par `ranger-attendus.ts`. `question:specs` : 15 importables, sans avertissement. Corrigé en route : deux
  messages de D2/D3 réécrits à la résolution (`(PH)`, `[\Omega A]`) → reformulés sans parenthèses dans la formule.
- Titres : aucun des 15 n'existe en prod.
- Base locale : 15 brouillons (copie dans le scratchpad). Page à cocher tirée de la base locale :
  https://claude.ai/artifact/F78ECxaPfcEwsd98kQd1Sk (capacité `db`). Aperçu admin (serveur du worktree, `pnpm voir
--chrome`) de D2, D3, A4 : rendu correct (fraction exacte, équation), 0 erreur de console.
- **Erreurs prévues des 21 publiés** : trois générateurs `series-1spe-geometrie-reperee-erreurs-p1/p2/p3.py`
  (instantané `scripts/questions/1spe-series-geometrie-reperee-publies/` → `…-erreurs/`), **259 erreurs**, une spec
  `incorrect` chacune ; 21 importables sans avertissement ; contrôle : seuls `expectedErrors` et `testSpecs`
  changent. Lot `geometrie-reperee-erreurs-1spe` de `update-published-questions.ts` : simulation contre la prod,
  21 cibles prêtes (preuves rouges sur le contenu actuel, attendues).
- Écarts à la phase 0 (détail dans les docstrings) : pistes écartées quand l'erreur vaut toujours une bonne
  réponse acceptée — 36c21f21 (b ; −a) colinéaire au directeur, remplacée par (b ; a), (a ; −b) ; 71d10661 (b ; a)
  écartée ; 9bea5ec2, 718b7183 « coordonnées échangées » écartées ; 59f818c4 demi-différence et somme non divisée
  écartées (symétriques d'un point par rapport à l'autre à la place), 2 erreurs par case ; 718b7183 case x de v1, v3 :
  une seule erreur sûre (le signe) ; bbafb6dd : les cases 1 à 4 sont des coordonnées de vecteurs (OI⃗, OC⃗), pas de
  I et H → coordonnées échangées, vecteur opposé, vecteurs échangés ; f6c423de v2, v3 : « somme des écarts » au lieu
  de « sans diviser par la norme ». Erreurs gardées qui valent la bonne réponse sur quelques tirages : le rejeu les
  ignore alors (l'élève a juste) — e710f32f, 518f7f0b, 81811b59, c2add21a, 3a6583b5, 60a428b9, 8cbfcf4b.
- **Commande pour David** (brouillons en prod, ids écrits sur ma branche) :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-geometrie-reperee/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-1spe-geometrie-reperee/scripts/questions/1spe-series-geometrie-reperee --publier`

## Brouillons en prod et rangement (2026-12-13)

- Relecture du lot validée par David (« je valide », page à cocher).
- David a lancé `create-questions --publier` (chemin absolu du worktree) : 15 créés en brouillon, ids écrits sur la
  branche.
- `migration-rangement.ts` : 15 « rangé » (nœud + tag, un point de 1re spé chacun),
  `20261213113114_questions_1spe_series_geometrie_reperee_rangement_tags.sql`. Test
  `migrations-rangement-tags.test.ts` vert (pile de test). Question d'accès : personne ne lit rien de neuf.
- `security-auditor` (2026-12-13) : aucun finding bloquant (SQL identique à la migration sœur du produit scalaire
  hors données ; 15 ids seulement ; gardes tout-ou-rien ; rollback juste ; prod mesurée : 15 brouillons sans nœud ni
  tag, 4 nœuds et 9 points résolus).
- Fichier des séries généré (`questions/series-1spe-geometrie-reperee-fichier.py`) : 16 séries (dont 2 de
  Préparation), 108 questions (bilans 11 et 11) ; simulation contre la prod après la publication du lot.
- Commandes pour David, après le merge (avant `db:migrate` : `migration list --linked`) :
  `pnpm db:migrate` ; `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/1spe-series-geometrie-reperee --publier` ;
  `pnpm tsx scripts/update-published-questions.ts --lot geometrie-reperee-erreurs-1spe --publier`.

## Fichier des séries (2026-12-13)

- Après #3985, David a lancé `db:migrate` (« déjà à jour » : la migration était déjà passée, sans doute par le
  `db push` d'une autre session), `publier-lot --publier` et `update-published-questions --lot
geometrie-reperee-erreurs-1spe --publier` (21 modifiés, relus conformes). Vérifié en prod : migration
  `20261213113114` jouée ; 15 modèles publiés, rangés, 15 tags ; 297 erreurs prévues sur les 21 publiés.
- Simulation contre la prod : 16 séries prêtes, 0 refus ; modèle de chapitre à 0 chapitre lié.
- Essai local (copie dans le scratchpad ; modèle « … la géométrie repérée (essai) » `9e0e0000-…-0001` lié au
  chapitre « Géométrie repérée (essai) » de la classe locale 1SPE 1 ; 15 brouillons locaux publiés en local ; 2
  synthèses absentes en local ôtées de la copie) : 16 enregistrées, rattachées, publiées ; relance = 0 écriture ; vu
  côté élève (`pnpm voir --ordi --chrome --compte eleve`) : Préparation (2 séries), deux parties, groupes, bilans
  en fin de partie, 0 erreur de console. Piège : un `class_chapters` inséré à la main est caché aux élèves
  (`is_visible = false`), la page rend 500 ; `is_visible = true` en local.
- **Commande pour David** : `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-1spe-geometrie-reperee-fichier/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-1spe-geometrie-reperee-fichier/scripts/series/chapitres/1_SPE-geometrie-reperee.json --publier`

## Séries en prod (2026-12-13)

- David a lancé `creer-series-chapitre --publier` : 16 enregistrées, 16 rattachées, 0 publication (aucun chapitre
  de classe lié). Vérifié en prod : 16 rattachements, dont 2 en Préparation, 0 série typée sans notion ni partie.
- Journal d'année : ch. 8 coché, ligne « Préparations à revoir » écrite ; tous les chapitres de 1re spé ont leurs
  séries. Chantier clos, journal archivé.

## Historique

- 2026-12-13 : chapitre pris, inventaire, page de composition publiée.
- 2026-12-13 : découpage et composition validés ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 validée ; 15 neufs et 259 erreurs prévues écrits, essayés en local, simulation propre.
- 2026-12-13 : relecture validée, brouillons en prod, migration de rangement, PR.
- 2026-12-13 : #3985 mergée (CI verte, `gh pr merge` : diff trop gros pour `pr:merger`).
