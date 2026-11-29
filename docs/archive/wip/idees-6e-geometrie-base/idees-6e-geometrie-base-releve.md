# Relevé « Géométrie de base » de 6e (2026-11-29)

Chantier [`idees-6e-geometrie-base`](idees-6e-geometrie-base-progress.md). J'ai lu le code des 10 exercices 6G0 de
l'autre plateforme, dans la copie locale (6G0-3 hérite de `_Utiliser_le_codage_pour_decrire`, lu aussi), et je
les ai comparés à nos modèles de prod (MCP, lecture seule).

**Aucun de ces exercices n'a de point de 6e.** Le BO de 6e (`src/lib/server/programmes/transcriptions/cycle-3/6-espace.md`)
part de ce que « le vocabulaire géométrique et certaines notations ont été introduits » au cours moyen ; ses
automatismes (lexique, codage, reconnaître carré, rectangle, triangle) n'ont pas de point. Les idées relèvent du
**CM2** (`CM2-espace.md`) : CM2-088 (notations et codes ; bornes : codes, ⊥, //, ∈, ∉), CM2-094 (construire carré,
rectangle, losange…), CM2-095 (construire une figure composée de segments, de droites…), CM2-096 (élaborer un
programme de construction, « cas simples »), CM2-099 (décrire un solide). Un modèle neuf est donc un modèle du
CM2, `grades` CM2 + 6 (comme 7685b599 et 050cfad9), tagué du point du CM2. Le BO du CM2 précise : « aucune
connaissance de ces conventions [(AB), [AB], [AB)] n'est exigible […] les consignes expliciteront donc
systématiquement les symboles utilisés » (« tracer le segment [AB] », jamais « tracer [AB] »).

## Nos modèles (prod, 2026-11-29)

| Point     | Modèle                                              | Variations                                                                                                  |
| --------- | --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| CM2-088   | 7685b599 Droite, segment, demi-droite (CM2, 6)      | 3 : quelle écriture désigne le tracé ; points de (AB) hors de [AB] ; intersection de (AB) et [CD)           |
| CM2-088   | 464b1661 Les symboles ⊥, //, ∈, ∉ (CM2)             | 3 : écriture vraie (⊥, //) ; sens d'une écriture ; coche les vraies, ∈ / ∉ sur une **droite** seulement     |
| CM2-088   | 5834743b Les codes : angles et longueurs égaux      | 3 : angle de même mesure ; ce que disent les codes d'un triangle ; coche ce que disent les codes (quadril.) |
| CM2-088   | 050cfad9 Choisir la figure bien codée (CM2, 6)      | 3 : triangle, quadrilatère, rectangle de longueur AB                                                        |
| CM2-092   | 5f2c283f Nommer une figure : du triangle à l'hexag. | 5 : d'après les codes, la définition, le nombre de côtés, les longueurs                                     |
| CM2-094   | 82351474 Construire un rectangle ou un carré        | 2 : rectangle, carré, d'après des longueurs écrites ; [AB] tracé horizontal                                 |
| CM2-095   | aucun                                               | —                                                                                                           |
| CM2-096   | aucun                                               | —                                                                                                           |
| CM2-099   | af2d7e03 Le portrait d'un solide (CM1, CM2)         | 3 : qui suis-je (faces) ; cube ou pavé ; sommets et arêtes d'un prisme droit                                |
| CE2-062   | c9d9d6d4 Compter sommets, arêtes, faces             | cube, pavé, pyramides                                                                                       |
| CE1-069   | 9733e97c Le bon mot : sommet, côté…                 | en mots, sans notation                                                                                      |
| CE2-067   | ecf4f632 Le bon mot : diagonale…                    | en mots, sans notation                                                                                      |
| CP-057/58 | b5389494, a7dfe502 Points alignés                   | à l'œil ; tracer la droite pour vérifier (Oui / Non)                                                        |

Outils livrés le 2026-11-29 que **aucun modèle n'emploie encore** (grep des variations en prod) : demi-droite et
point sous condition dans la figure à compléter (outil 85, `demidroite [CD)`, `point F sur (AB) hors de [AB]`,
sur quadrillage) ; codes et noms à poser (outil 86, `verifier: codes AB = AC ; angle droit A`).

## Les exercices

| Id     | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                      | Forme chez eux                                                        | Nos modèles                              | Verdict                                                                                           | Fiche   |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------- | ------- |
| 6G0-1  | Trois points non alignés P, Q, R reliés deux à deux par une droite, une demi-droite (dans un sens ou l'autre) ou un segment (tirage 1-1-2-3-4-4) ; compléter « Placer 3 points… puis tracer … » : nature du trait et notation, pour les 3 traits | 2 listes déroulantes par trait (nature, notation parmi 4)             | 7685b599 v1 (un seul tracé)              | ❌ compléter un programme de construction absent (CM2-096 sans modèle)                            | F2      |
| 6G0-1  | (sur papier) même programme à exécuter                                                                                                                                                                                                           | papier                                                                | aucun                                    | ❌ tracer droite, segment, demi-droite d'après un programme (CM2-095 sans modèle) ; outil 85 prêt | F1      |
| 6G0-2  | Un tracé par deux points (droite, segment, demi-droite d'un sens ou de l'autre) : cocher la description en mots **et** la notation parmi 4 + 4                                                                                                   | QCM multiple (phrase + notation)                                      | 7685b599 v1 (notation seule)             | 🟡 la description en mots manque                                                                  | F3      |
| 6G0-3  | Codage : sur un schéma codé, trouver deux segments de même longueur, un milieu, un triangle rectangle, un triangle isocèle ; nature d'un triangle, d'un quadrilatère, d'un angle ; d'un texte, faire un schéma à main levée **codé**             | papier seulement                                                      | 5834743b, 6108cc4c (lire, une figure)    | 🟡 lire les codes d'une figure **composée** ; ❌ produire un codage (outil 86 prêt)               | F7, F8  |
| 6G0-4  | Une phrase (« la demi-droite d'origine B passant par A ») : cliquer la bonne figure parmi 4 (segment, droite, deux demi-droites)                                                                                                                 | clic sur une figure                                                   | 7685b599 v1 (sens inverse)               | 🟡 de la phrase à la figure absent                                                                | F4      |
| 6G0-5  | Droite portant 6 points dans l'ordre + 2 points de part et d'autre ; 4 phrases « point … (droite / segment / demi-droite) » à compléter par ∈ ou ∉                                                                                               | liste déroulante ∈ / ∉ par phrase                                     | 464b1661 v3 (droite seule), 7685b599 v2  | 🟡 ∈ / ∉ avec un segment, une demi-droite                                                         | F5      |
| 6G0-6  | Polygone de 4 à 6 sommets : noms possibles (sens direct, sens inverse, deux leurres à lettres échangées) ; un sommet, $[BC]$ côté, $[CA]$ diagonale                                                                                              | QCM                                                                   | 9733e97c, ecf4f632 (en mots, CE1 et CE2) | ❌ nommer un polygone par ses sommets ; 🟡 côté / diagonale avec la notation                      | F6      |
| 6G0-7  | Trois points : alignés ? (le 3e à 0,5 cm de la droite pour « non »)                                                                                                                                                                              | QCM Oui / Non                                                         | b5389494, a7dfe502 (CP, CE1)             | ✅ couvert au cycle 2 ; pas de point au CM2 ni en 6e                                              | —       |
| 6G0-8  | Figure : triangles ABE et CFD, segments, demi-droites [BE), [AF), [BC) ; 8 phrases parmi 12 (E ∈ [AC], D ∉ [AF], D ∈ [AF)…) à compléter par ∈ ou ∉                                                                                               | saisie du symbole                                                     | 464b1661 v3 (droite seule)               | 🟡 ∈ / ∉ dans une figure à plusieurs traits                                                       | F5      |
| 6G0-9  | Solide composé (prisme + 1 ou 2 pyramides, 2 pyramides, 2 troncs, tronc + pyramide ; base à n sommets, n de 3 à 8) : nombre de faces (3n, 2n + 1, 2n + 2…) ou d'arêtes (5n, 4n, 3n)                                                              | saisie d'un nombre, dessin en perspective                             | af2d7e03 v3, c9d9d6d4 (solides simples)  | ❌ solide composé absent ; notre ` ```solide ` ne dessine pas d'assemblage : outil                | F9, O2  |
| 6G0-10 | Carré, rectangle ou losange d'après un schéma codé (longueurs, angle du losange de 50° à 70°) : le construire en vraie grandeur, aux instruments, avec les codes                                                                                 | figure interactive (instruments), jugée côtés + codes + angles droits | 82351474 (d'après des longueurs écrites) | 🟡 d'après un schéma codé ; losange : outil manquant                                              | F10, O1 |

## Ce que leur format fait et pas le nôtre

- **O1** : construire un **losange** aux instruments (côté et angle, ou côté et diagonale, CM2-094 « losange de
  côté 10 cm, diagonale 8 cm ») : la figure à compléter juge `carre` et `rectangle`, pas `losange`.
- **O2** : dessiner un **assemblage de solides** (prisme surmonté d'une pyramide, deux pyramides accolées, troncs)
  dans le bloc ` ```solide ` : il ne dessine qu'un solide (`cube`, `pave`, `prisme`, `pyramide`…).

Leurs deux listes par trait (6G0-1) deviennent une seule étiquette (« la demi-droite $[QP)$ ») : choisir la nature
et la notation d'un même geste, avec une demi-droite dans l'autre sens en intrus.
