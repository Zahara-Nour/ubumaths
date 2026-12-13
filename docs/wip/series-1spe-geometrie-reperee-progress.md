# Chantier `series-1spe-geometrie-reperee` — séries « Je vérifie que j'ai compris », Géométrie repérée (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : inventaire fait ; découpage et composition proposés sur une page à cocher · **Prochaine action** :
  réponse de David (validations 1 et 2), puis phase 0 du lot · **En attente de David** : la page
  https://claude.ai/artifact/6fLiMNfTRGN4z3J5KJtwkP et les six questions ci-dessous · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun (journal sur `main` ; worktree au premier fichier hors `docs/`).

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
[`questions/series-1spe-geometrie-reperee-composition.py`](questions/series-1spe-geometrie-reperee-composition.py).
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

## Historique

- 2026-12-13 : chapitre pris, inventaire, page de composition publiée.
