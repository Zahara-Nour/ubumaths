# Relevé « Espace » de 6e (2026-11-29)

Chantier [`idees-6e-espace`](idees-6e-espace-progress.md). Les 4 exercices de la rubrique « Espace » de
6e d'une autre plateforme (codes 6G8), lus dans le code source de la copie locale, plus l'exercice 6G41
signalé par la session `idees-6e-angles` (rangé chez eux sous 6G4, retiré de leurs références
actuelles). Ils sont comparés à nos modèles de tous les niveaux, relevés en prod. Les ids sont ceux de
la plateforme. La phase 0 tirée de ce relevé est dans le journal.

## Nos modèles (prod, 2026-11-29)

Points de 6e « La vision dans l'espace » :

- **763d1183** « Dessiner une vue d'un assemblage de cubes » (6-181) : colorier la vue de face (v1),
  de dessus (v2), de droite ou de gauche (v3), case choix « quel dessin est la vue de face » (v4).
- **37c6852c** « Retrouver un assemblage de cubes d'après ses vues » (6-208) : choix (v1), hauteurs à
  écrire sur la vue de dessus d'après la vue de face (v2), d'après la face et la droite (v3).
- **ce3c4e11** « Compter les cubes d'un assemblage » (6-209) : 2 × 3 piles, ou 1 × 5, ou pavé plein.
  **Aucune variation « combien de cubes manquent pour faire un grand cube ».**

Volumes de 6e : **650dcfc6** « Volume d'un assemblage de cubes » (6-155 ; v3 : pavé auquel il manque
une rangée ou une pile, volume de ce qui reste), **0464c3f6** « Comparer les volumes de deux
assemblages » (6-154), **5db370fc** (6-153).

Nommer et décrire les solides (CM1, CM2) : **b80d1619** « Nommer un solide, prisme droit compris »
(CM1-109, CM2-098), case choix à 7 noms, prismes à base triangulaire seulement ; **af2d7e03** « Le
portrait d'un solide » (CM1-110, CM2-099) : portraits du prisme, de la pyramide (v1), du cube et du
pavé (v2), sommets et arêtes d'un prisme (v3). **Aucun portrait du cylindre, du cône ni de la boule.**
CM2-098 est relié comme **automatisme de 6e** (`curriculum_point_automatismes`, grade 6) : les modèles
qui le portent servent la 6e. Autres niveaux : e2419609 (5-144, cube ou pavé), 0ea43bcd (4-027,
pyramide, cône), 9cc1336b (5-048, lire des perspectives cavalières), b4c9a2a1 (5-049).

Bloc ` ```solide ` (`src/lib/block-catalog/solide.ts`) : prisme à base **triangulaire** seulement
(`prisme triangle`, `prisme triangle-rectangle`), pyramide à base carrée, rectangle ou triangle ; aucun
solide « couché » (axe horizontal). Bloc ` ```cubes ` : un seul angle de vue (pas deux perspectives),
`tourner: oui` montre les cubes cachés.

Case texte (`[_]` hors formule, `isFuzzyTextMatch` de `src/lib/utils/answer-validator.ts`) : casse et
accents ignorés, une lettre d'écart dès 5 lettres, **une seule réponse attendue** (« pavé droit »
refusé si l'attendu est « pavé »).

## Bornes et programme

- BO 6e (`src/lib/server/programmes/transcriptions/cycle-3/6-espace.md`, « La vision dans
  l'espace ») : solides du cours moyen **entretenus en automatismes** (« l'élève identifie […] des
  pyramides, des boules, des cubes, des cylindres, des pavés, des cônes ou des prismes droits ») ;
  assemblages de cubes : représentations planes dans les deux sens, dénombrements.
- 6-181 (`docs/systeme/programmes/bornes/cycle3.md`) : vues **de dessus, de face, de gauche, de
  droite** (accompagnement, Exemples de réussite 6e 2025 p. 17). Vues de dessous et de dos : hors
  bornes. 6-208, 6-209 : bornes générales.
- Perspective cavalière : **5e** (5-048 « construire […] des représentations en perspectives
  cavalières », 5-144), pas au programme de 6e.

## Relevé

| Id       | Ce qu'on demande                                                                                                                                                                                                                                                                               | Forme de réponse chez eux                                           | Nos modèles                                                       | Verdict                                                                                              |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 6G8A     | Empilement de cubes (2 à 6 de côté) dessiné sous deux angles : dessiner 3 vues parmi gauche, droite, dessus, dessous, face, dos                                                                                                                                                                | Papier seulement                                                    | 763d1183 (face, dessus, droite, gauche, à colorier)               | ✅ couvert ; dessous et dos hors bornes → **R**                                                      |
| 6G8A-1   | (1) Compter les cubes d'un empilement en pyramide irrégulière, de 3 à 7 cubes de côté, sous deux angles ; (2) **compter les cubes manquants pour reconstruire un grand cube** de n cubes d'arête (n³ − total) ; option : volume en cm³ (cubes de 1 cm)                                         | Nombre                                                              | ce3c4e11 (1) ; 650dcfc6 v3 (pavé incomplet)                       | 🟡 (1) ✅ ; (2) manque → **F1**                                                                      |
| 6G8A-2   | Nommer un solide d'après son portrait : cube (pavé aux arêtes égales), pavé, prisme droit, cylindre (deux disques face à face et une face courbe), pyramide (une face de plus que de côtés à la base), cône (un seul sommet), boule (ni sommet, ni arête, ni face). Point d'orthographe à part | Saisie du nom, fautes tolérées (liste), ou liste déroulante, ou QCM | af2d7e03 : prisme, pyramide, cube, pavé (choix)                   | 🟡 cylindre, cône, boule manquent → **F2** ; saisie du nom : case texte à une seule réponse → **F4** |
| 6G8autoA | Nommer un solide dessiné : prisme ou pyramide à base de **3 à 8 côtés**, l'axe tiré (prisme couché), cône, cylindre, pavé, cube, boule ; QCM en option ; « cube » ou « pavé droit » acceptés pour un cube                                                                                      | Saisie du nom (plusieurs réponses), ou QCM                          | b80d1619 (choix ; prisme à base triangulaire), 0ea43bcd, e2419609 | 🟡 couvert pour les solides que notre bloc dessine ; bases à 5, 6 côtés et solide couché → **F3**    |
| 6G41     | Compléter un cube ou un pavé en perspective cavalière (face avant et une arête fuyante tracées)                                                                                                                                                                                                | Papier seulement (tracé)                                            | 9cc1336b v3 (choisir la perspective correcte)                     | ⛔ 5e (5-048) ; geste de tracé manquant → **F5**                                                     |

## Ce que leur format fait et que le nôtre ne fait pas

- Une case texte qui accepte **plusieurs noms justes** (« pavé » ou « pavé droit », « prisme » ou
  « prisme droit », « cube » ou « pavé droit » pour un cube) → **F4**.
- Prismes et pyramides à base de 5 à 8 côtés, prisme couché → **F3**.
- Tracer les arêtes qui manquent d'une perspective commencée → **F5**.
- Deux perspectives du même assemblage côte à côte : notre `tourner: oui` fait mieux (l'élève tourne
  l'assemblage), rien à ajouter.
