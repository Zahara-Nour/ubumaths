# Relevé « Symétrie axiale » de 6e (2026-11-29)

Chantier [`idees-6e-symetrie`](idees-6e-symetrie-progress.md). Lecture des 13 exercices 6G7 de l'autre plateforme
(copie locale, code lu avec les classes de base qu'ils étendent, `-old` ignorés), comparés à nos modèles de prod
(MCP, lecture seule). Points de 6e : 6-179 (définition du symétrique d'un point par rapport à une droite), 6-180
(propriétés de la symétrie axiale pour effectuer des constructions). BO :
`src/lib/server/programmes/transcriptions/cycle-3/6-espace.md` (« Symétrie axiale » : « papier quadrillé, papier
pointé, auxquels on ajoute le papier uni ») ; bornes : `docs/systeme/programmes/bornes/cycle3.json`, 6-180 :
« Supports quadrillé, pointé, uni ; instruments imposés » (exemples de réussite 6e 2025, p. 16) ; 6-179 sans borne
propre.

## Nos modèles (prod, 2026-11-29)

| Point                                 | Modèle                                                               | Variations                                                                                                                             |
| ------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 6-179                                 | 9e83ea34 Le symétrique d'un point par rapport à une droite           | 2 : la définition (choix : d est la médiatrice de [AA']) ; A' est-il le symétrique de A (figure, trois cas)                            |
| 6-180                                 | 59694d66 Construire le symétrique d'une figure                       | 3 : quadrillage (`symetrique par d`) ; papier uni, équerre et compas ; papier uni, compas seul — toujours une figure faite de segments |
| 6-180                                 | 5110b71f Reconnaître deux figures symétriques                        | 2 : dans quelle figure l'orange est le symétrique de la bleue (choix de figures) ; ces deux figures sont-elles symétriques             |
| 5-054 / 5-055                         | 0d4760f8, 017b381a, b05fcd29 (symétrie centrale)                     | construire, définir, **propriétés** (longueur, angle, image d'une droite) : le pendant de 5e de ce qui manque en 6e                    |
| CE2-072/073, CM1-106/107/108, CM2-097 | b307a9f9, 79e8e279, 49b8dc0b, f521ccf8, 74e6d19d, 452b9a91, 0cb5aa4f | axes, compléter, construire sur quadrillage (axe H / V, diagonale), placer des symétriques (`point A' = symetrie(A, d)`)               |

En 6e, rien ne fait **placer le symétrique de points** (seulement des figures faites de segments), rien n'utilise
les **propriétés de conservation** (longueur, angle, alignement : seulement en symétrie centrale, 5e), rien ne fait
**nommer l'image** d'un segment, d'une droite ou d'un angle, ni chercher une image **dans un pavage**.

Ce que nos outils savent déjà (vérifié dans `docs/systeme/questions.md` et `src/lib/questions/construction/`) :
`symetrique par d` juge les **segments** (côtés compris) sur quadrillage et sur papier uni, ou les traits entre des
points listés (`symetrique A ; B ; C par d`) ; `point A' = symetrie(A, d)` juge des points placés (non nommés,
ensemble), avec ses messages (« Le segment [AA'] doit être perpendiculaire à l'axe », « A' doit être à la même
distance de l'axe que A ») et, sur papier uni, refuse un point placé à l'œil. Ils ne jugent **ni droite, ni
demi-droite, ni cercle** image (`symmetry.ts` : seuls les segments). Papier pointé : outil n° 30 (pas encore fait).
Codes : `verifier: codes …` (#3369) code des côtés et des angles droits de polygone, pas une construction de
symétrique.

## Les exercices

| Id      | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                                                                                              | Forme chez eux                                       | Nos modèles                           | Verdict                                                                |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------- | ------------------------------------- | ---------------------------------------------------------------------- |
| 6G7A    | Placer ou construire les symétriques de 1 à 5 points nommés (3 par défaut) par rapport à (d) : axe horizontal, vertical, oblique / ou \ (à 45°). Aide au choix : quadrillage, perpendiculaires à (d) en pointillés, cercles en pointillés centrés sur (d), ou rien. Points de part et d'autre de l'axe, à 1 à 7 carreaux | points à poser sur une figure interactive            | aucun en 6e (CM : 0cb5aa4f, 452b9a91) | ❌ → N1 (placer des symétriques, les quatre aides)                     |
| 6G7B    | Quadrillage de 100 points numérotés 0 à 99 ; quatre axes par le point 44 (horizontal, vertical, deux diagonales) : donner le numéro du symétrique d'un point                                                                                                                                                             | saisie d'un numéro                                   | aucun                                 | ❌ → N1 v1-v2 (chez nous on place le point, mieux qu'un numéro)        |
| 6G7B-1  | Sur papier quadrillé (pas interactif) : reproduire, construire les symétriques de 3 points, coder la figure. Axe H ou V ; à 45° ; légère pente (droite par (0 ; a) et (6 ; b), pente 1/6 à 1/3)                                                                                                                          | papier, non noté                                     | aucun en 6e                           | ❌ → N1 ; le codage → O3                                               |
| 6G7B-2  | Même chose avec un triangle                                                                                                                                                                                                                                                                                              | papier, non noté                                     | 59694d66 v1 (quadrillage)             | ✅ (pente légère : papier uni, v2-v3) ; codage → O3                    |
| 6G7B-3  | Papier uni, axe quelconque, 1 à 5 points ; une « cible » de 4 × 4 cases autour de chaque image pour s'auto-corriger                                                                                                                                                                                                      | papier, cible lue par l'élève                        | aucun                                 | ❌ → N1 v4 (notre juge fait la correction, cible inutile)              |
| 6G7B-4  | Papier pointé (carrés, hexagones, triangles équilatéraux), axe vertical, horizontal ou oblique, centré ou non : compléter un nuage de points pour qu'il soit symétrique (cliquer les points manquants)                                                                                                                   | points cliquables                                    | CE2/CM1 : compléter (segments)        | 🟡 → N1 v5 sur quadrillage ; pointé → O2                               |
| 6G7B-5  | Pavage de triangles équilatéraux numérotés, 1 à 3 axes (d1)… : numéro de l'image d'un triangle                                                                                                                                                                                                                           | saisie d'un numéro                                   | aucun                                 | ❌ → N4                                                                |
| 6G7B-6  | Pavage carré de figures identiques numérotées, axes (d1), (d2), (d3) : numéro de la figure symétrique                                                                                                                                                                                                                    | saisie d'un numéro                                   | aucun                                 | ❌ → N4                                                                |
| 6G7B-7  | Même idée, 8 pavages (triangles, carrés, hexagones, carrés et triangles, octogones et carrés, losanges…), 1 à 3 images                                                                                                                                                                                                   | saisie d'un numéro                                   | aucun                                 | ❌ → N4 (carré et triangulaire suffisent)                              |
| 6G7B-8  | Damier 5 × 5 numéroté : passer de la figure 0 à la figure 28 par une suite de symétries d'axes donnés ; liste des figures successives                                                                                                                                                                                    | liste de numéros séparés par des points-virgules     | aucun                                 | ❌ → N4 v4 (deux symétries de suite)                                   |
| 6G7B-9  | Propriétés de conservation (axe (d)) : longueur d'un segment ; longueur d'un segment parmi d'autres ; alignement (les images sont-elles alignées ?) ; mesure d'un angle                                                                                                                                                  | saisie (longueur, angle), oui / non                  | aucun en 6e (5e : b05fcd29)           | ❌ → N2                                                                |
| 6G7B-10 | 24 points nommés et leurs images (noms quelconques, pas de primes) : quel est le symétrique du segment, de la droite, de la demi-droite, du triangle, de l'angle … ? (axe vertical, horizontal, oblique ; points de part et d'autre)                                                                                     | saisie de la notation ([EF], (EF), [EF), EFG, angle) | aucun                                 | ❌ → N3                                                                |
| 6G7B-11 | Construire l'image d'un segment, d'une droite, d'une demi-droite, d'un cercle ou d'un triangle ; mêmes aides que 6G7A ; axe H, V, oblique                                                                                                                                                                                | figure interactive                                   | 59694d66 (segments, triangle)         | 🟡 → F1 (aide des perpendiculaires) ; droite, demi-droite, cercle → O1 |

Bilan : 1 ✅, 2 🟡, 10 ❌ (dont 6G7B-1 et 6G7B-3 repris dans N1).

## Ce que leur format fait et pas le nôtre

- **Image d'une droite, d'une demi-droite, d'un cercle** tracée et jugée (6G7B-11) : notre `symetrique par d` ne juge
  que les segments → O1 (avec le n° 1 de `outils-manquants.md`).
- **Papier pointé** carré, hexagonal, triangulaire (6G7B-4) : n° 30 de la liste (carré seulement) → O2.
- **Coder la figure** (6G7B-1, -2) : sur papier chez eux, non noté. Nos codes posent des marques sur les côtés et les
  angles droits d'un polygone, pas sur le segment [AA'] et son pied sur l'axe → O3.
