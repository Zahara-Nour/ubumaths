# Chantier `series-1gen-second-degre` — séries « Je vérifie que j'ai compris », le second degré (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-16, les 12 modèles publiés, fichier des séries prêt._

- **État** : #4188 mergée, `db:migrate` fait (rangement vérifié en prod) ; les 12 modèles neufs **publiés** (12/12 relu en
  prod). Fichier `scripts/series/chapitres/1_GEN-second-degre.json` (18 séries, 132 items = 128 questions + 4 cartes)
  commité sur la branche `feat/series-1gen-second-degre-fichier` ; simulation prod 18 prêtes, essai local OK (18
  enregistrées, relance sans écriture, page prof vue, 0 erreur de console) · **Prochaine action** : `--publier` par
  David (chemins absolus du worktree), vérif prod, commit des ids, PR, merge ; puis cocher le ch. 3 dans
  `premiere-gen-progress.md` et archiver ce journal · **En attente de David** : `creer-series-chapitre --publier` ·
  **Pièges** : modèle de chapitre en brouillon et lié à 0 chapitre de classe : les séries n'atteignent aucune classe
  tant qu'il n'est pas publié et instancié · **Worktree** : `/Users/david/Coding/js/ubumaths-wt-series-1gen-second-degre-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Trouver un sommet : les fonctions du second degré »**, `3c92b11e-8268-4bf6-9442-74ea904980f0`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 11 points reliés. Arbre : Fonctions (b138aafc) › Second degré (d5dc9b32) › parabole (0bd9281a) : 022, 024, 025,
  052, 053, 054 ; › racines (b428ad5b) : 023, 026 ; › signe (c0113c26) : 027, 055 ; Fonctions › Généralités sur les
  fonctions (acb6a17e) › signe (72117e2f) : 062 (automatisme, signe lu sur une courbe).
- BO (`1_GEN.md`, « Modélisation quadratique ») : ni démonstration ni algorithme ; formes ax², ax² + c,
  a(x − x1)(x − x2) ; pour ax² + bx + c « aucune formule n'est attendue », l'axe se trouve en résolvant f(x) = c ;
  pas de discriminant ; pas de forme canonique. Contextes : mouvement parabolique, pont suspendu et arche, chiffre
  d'affaires selon le prix, population qui croît puis décroît, modèle simple de fiscalité.
- Chapitre voisin déjà fait : `1_SPE-second-degre.json` (1re spé), dont on reprend ce qui ne demande ni discriminant,
  ni forme canonique, ni −b/2a.

## Inventaire (prod, publiés, 2026-12-15)

13 modèles publiés `1_GEN` (tous les points en ont au moins un). 66 candidats exportés (1re G, 1re spé, 1re techno,
2de) et lus variation par variation (scratchpad) ; specs et tirages tous verts (`question:specs --template`).

**Erreurs prévues absentes** (12 modèles retenus, variations retenues, à compléter dans le lot) : f81b8735 (v1 à v3),
493adeb4 (v1, v2), f95f05a0 (v1, v2), 56b1803f (v3), e539088a (v1, v2), 0113c53d (v1 à v4), aab8e41c (v1, v2),
9adefa88 (v1), 82e40d16 (v2, v3), afe51ac4 (v3), 33dffa7a (v2), 5397c20f (v1 à v3).

Manquent : une carte de la parabole sans formule, les Cours de l'axe et du sommet par la symétrie, les Méthodes
(trouver l'axe ; axe par f(x) = c ; signe d'une forme factorisée), les cartes des racines et du signe sans
discriminant, des problèmes dans les contextes du BO (les problèmes de 1re spé donnent ax² + bx + c à factoriser).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-1gen-second-degre-composition.py`](questions/series-1gen-second-degre-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/KmuLdwYnYBjqxzhkEApk3k (capacité `db`).

| Partie              | Groupes · types (questions)                                                                                                                                                     | Séries | À écrire |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La parabole      | Allure de la parabole C (7 + carte) A (9) · Axe de symétrie et sommet C (3) M (4) A (9) · Tableau de variation A (6) · Modéliser par une parabole P (7) · Bilan (20)            | 8      | 7        |
| 2. Racines et signe | Racines C (5 + carte) A (8) · Signe C (3 + carte) M (4) A (8) · Signe lu sur une courbe A (4) · Signe en situation P (3) · Bilan (16)                                           | 8      | 5        |
| Préparation         | Fonction carré : 88e0b0b9 (carte) · f4fd3a1a ×2 · 602bd8d7 · a1cd5403 ×2 · 71c7933f ; Produit nul et signe d'un produit : 3cf9da89 · bb3b8e76 ×2 · f0163416 · 6bb5ff09 ×2 (2de) | 2      | 0        |

18 séries, 128 questions (script de la composition ; 4 cartes non comptées). **12 modèles à écrire**
(`grades: ['1_GEN']`) : C1 carte de la parabole (sans formule), C2 expression et parabole vrai/faux, C3 axe et
sommet vrai/faux, M1 comment trouver l'axe, M2 axe par f(x) = c (étapes), P1 atteindre un maximum (chiffre
d'affaires, projectile, population), P2 la parabole d'une arche (viaduc, pont suspendu), C4 carte des racines,
C5 carte du signe, C6 signe vrai/faux, M3 signe de a(x − x1)(x − x2) (étapes), P3 quand la grandeur est-elle
positive (bénéfice, projectile, fiscalité).

Rangement : chaque série a la notion de son groupe ; Allure, Axe et sommet, Tableau de variation, Modéliser →
parabole ; « Signe lu sur une courbe » → signe (Généralités sur les fonctions, 72117e2f) ; bilans : parabole,
Fonctions (nœud commun de Second degré et de Généralités, lu en base).

Écartés : discriminant, forme canonique, −b/2a (9f00da01, 56b1803f v1, v2), somme et produit des racines, racine
évidente, et les problèmes de 1re spé qui donnent ax² + bx + c à factoriser (5ca0aac5, 32a83509, 345fb23d).

### Questions posées à David (réponse : « oui » aux quatre, 2026-12-15)

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `1_SPE`, `1_TECHNO`, `2` ; Préparation `niveauxPreparation: ["2"]` ? Recommandation : oui.
3. Erreurs prévues des 12 modèles publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.
4. « Signe lu sur une courbe » (automatisme 062) en série à part dans la partie 2, ce qui met le bilan 2 sous
   « Fonctions » ? Recommandation : oui (ses courbes ne sont pas toutes des paraboles, et l'élève le révise d'un coup).

## Phase 0 du lot (validation 3, proposée le 2026-12-15)

Règles communes : `grades: ['1_GEN']`, niveau 1 ; chaque point est sur le nœud du modèle (`node_id` lu en base :
022, 024, 025, 052, 053, 054 → parabole 0bd9281a ; 023, 026 → racines b428ad5b ; 027, 055 → signe c0113c26).
Titres grepés en prod : aucun pris. Énoncés selon `enonces-redaction.md` : phrase à trou, consigne courte à
l'impératif ; un intervalle se donne en `S = ?` (`answerKind: 'intervalles'`). Aucune formule de sommet : l'axe vient
du milieu des racines ou de f(x) = c. Cases choix, vrai/faux et étapes : pas d'erreur prévue (le piège de chaque
option va dans la correction). Cases numériques : trois erreurs prévues, vérifiées sur les tirages par script
(aucune ne coïncide avec la réponse ni avec une autre erreur de la case).

| Id  | Titre                                                      | Série                  | Ce qu'il demande                                                                                                                                                                                                                                                                                                                                                                                                                       | Point |
| --- | ---------------------------------------------------------- | ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| C1  | Carte : la parabole d'une fonction du second degré (1re G) | Allure · C             | Carte. Recto : « la courbe de $x \mapsto ax^2 + bx + c$ ». Verso : une parabole, vers le haut si a > 0, vers le bas si a < 0 ; un axe de symétrie vertical qui passe par le sommet ; ax² : sommet O ; ax² + c : sommet (0 ; c) ; a(x − x1)(x − x2) : coupe l'axe des abscisses en x1 et x2                                                                                                                                             | 022   |
| C2  | Expression et parabole : vrai ou faux                      | Allure · C             | 3 variations, affirmation tirée vraie ou fausse : orientation selon le signe de a ; ax² + c coupe l'axe des ordonnées en c ; a(x − x1)(x − x2) coupe l'axe des abscisses en x1 et x2 (piège : −x1 et −x2)                                                                                                                                                                                                                              | 024   |
| C3  | Axe de symétrie et sommet : vrai ou faux                   | Axe et sommet · C      | 3 variations : l'axe passe par le milieu des racines ; le sommet de ax² + c est (0 ; c) ; f(p) = f(q) ⇒ axe x = (p + q)/2 (piège : x = q − p)                                                                                                                                                                                                                                                                                          | 052   |
| M1  | Méthode : trouver l'axe de symétrie, quelle démarche ?     | Axe et sommet · M      | Choix simple, une variation par forme : ax² + c → « x = 0, la fonction est paire » ; a(x − x1)(x − x2) → « le milieu des racines » ; ax² + bx + c → « résoudre f(x) = c, puis le milieu des deux solutions » ; fausses options : résoudre f(x) = 0 pour ax² + bx + c, lire c                                                                                                                                                           | 052   |
| M2  | Méthode : l'axe de symétrie en résolvant f(x) = c          | Axe et sommet · M      | 2 variations : ranger les étapes (f(x) = c ⇔ ax² + bx = 0 ⇔ x(ax + b) = 0 ⇔ x = 0 ou x = −b/a ; axe au milieu ; ordonnée du sommet = f(milieu)) ; choisir l'équation à résoudre pour f(x) = 2x² − 8x + 5 (f(x) = 5, et non f(x) = 0 ni f(x) = 2)                                                                                                                                                                                       | 025   |
| P1  | Atteindre un maximum : modèle du second degré              | Modéliser · P          | 3 variations (chiffre d'affaires R(p) = k·p(m − p) ; hauteur h(t) = −5t(t − T) ; population P(t) = −a(t − t1)(t − t2) en milliers) : la valeur de la variable au maximum, puis le maximum. Erreurs : case 1 → la racine non nulle (m, T, t2), la somme des racines, l'opposé du milieu ; case 2 → la valeur en 0, le maximum sans le coefficient, l'image de la racine non nulle prise pour le maximum… (la 3e tranchée par le script) | 053   |
| P2  | La parabole d'une arche                                    | Modéliser · P          | 2 variations : arche f(x) = a(x − x1)(x − x2) avec a < 0 (largeur au sol, hauteur) ; câble de pont suspendu f(x) = ax² + c (hauteur au plus bas, hauteur à un pylône d'abscisse donnée). Erreurs : largeur → x1 + x2, x2 seul,                                                                                                                                                                                                         | x1    | −   | x2  | ; hauteur → a·x1·x2 (valeur en 0), sans le coefficient, opposé ; câble → a, c + a, a·d² sans c | 024 |
| C4  | Carte : racines d'une forme factorisée (1re G)             | Racines · C            | Carte. Recto : « les racines de a(x − x1)(x − x2) ». Verso : x1 et x2 (un produit est nul si l'un de ses facteurs l'est) ; attention aux signes : (x + 3) s'annule en −3, (4 − x) en 4 ; sans discriminant                                                                                                                                                                                                                             | 023   |
| C5  | Carte : signe d'une forme factorisée (1re G)               | Signe · C              | Carte. Recto : « le signe de a(x − x1)(x − x2) ». Verso : du signe de a à l'extérieur des racines, du signe contraire entre elles ; nul en x1 et x2 ; le tableau de signes type                                                                                                                                                                                                                                                        | 055   |
| C6  | Signe d'une forme factorisée : vrai ou faux                | Signe · C              | 3 variations : « 2(x − 1)(x − 3) est négatif entre 1 et 3 » ; même affirmation avec a < 0 ; « −(x + 2)(x − 4) est positif pour x = 5 » ; tirées vraies ou fausses                                                                                                                                                                                                                                                                      | 027   |
| M3  | Méthode : signe de a(x − x1)(x − x2), les étapes           | Signe · M              | 2 variations : ranger les étapes (racines, les placer dans l'ordre, signe de a à l'extérieur, contraire entre, conclure) ; choix « que regarder d'abord ? » pour −3(x + 1)(x − 2) (les racines et le signe de a ; fausses options : développer, calculer Δ, regarder −3 seul)                                                                                                                                                          | 027   |
| P3  | Quand la grandeur est-elle positive ?                      | Signe en situation · P | 3 variations, `S = ?` sur l'intervalle d'étude : bénéfice B(q) = −k(q − q1)(q − q2), q ∈ [0 ; Q] ; hauteur h(t) = −5t(t − T), t ∈ [0 ; T + 1] ; évolution d'une population P(t) = −a(t − t1)(t − t2). Erreurs : le complémentaire, l'intervalle ouvert, l'ensemble sans l'intervalle d'étude (]−∞ ; …])                                                                                                                                | 027   |

Nouveaux modèles : 12 (Cours : 3 cartes et 3 vrai ou faux ; 3 Méthodes ; 3 Problèmes). Lot
`scripts/questions/1gen-series-second-degre/`, générateur `docs/wip/questions/series-1gen-second-degre.py`.

## Phase 0 des erreurs prévues des 12 modèles publiés (proposée le 2026-12-15)

Lot à part `scripts/questions/1gen-series-second-degre-erreurs/` (`export-question-templates.ts`, puis
`update-published-questions.ts --lot … --publier` par David) : seuls `expectedErrors` et leurs specs changent, contrôlé
par script. Variations numérotées depuis 1 comme l'avertissement de `question:specs`.

| Modèle                          | Variations · cases        | Erreurs prévues                                                                                                   |
| ------------------------------- | ------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| f81b8735 axe, sans formule      | v1 (milieu de r et s)     | −(r + s)/2 (signes des racines), r + s (oubli du /2), (s − r)/2 (demi-écart)                                      |
|                                 | v2 (ax² + c)              | c, −c, a                                                                                                          |
|                                 | v3 (k(u − x)(x + v))      | (−u − v)/2 (racine de u − x lue −u), (u + v)/2 (racine de x + v lue v), u − v                                     |
| 493adeb4 sommet par la symétrie | v1 case 1 / case 2        | −α, r + s, h / a·h², −h², f(0) = a·r·s                                                                            |
|                                 | v2 case 1 / case 2        | c, −c, a / −c, a + c, a                                                                                           |
| f95f05a0 f(x) = c               | v1 case 1 (2α)            | −2α, −b, α                                                                                                        |
|                                 | v1 cases 2, 3 (α)         | 2α, −α, −b/2                                                                                                      |
|                                 | v1 case 4 (β)             | c, −β, c + a·α²                                                                                                   |
|                                 | v2 (α)                    | 2α, −α, c                                                                                                         |
| 56b1803f sommet (v3)            | case 1 / case 2           | −h, r + s, d / a·d², −d², a·r·s                                                                                   |
| e539088a tableau de variation   | v1 abscisse / extremum    | −α, r + s, h / a·h², −h², a·r·s                                                                                   |
|                                 | v2 abscisse / extremum    | c, −c, a / −c, a + c, a                                                                                           |
| 0113c53d variations et extremum | v1 à v4 case 1 (−b/2a)    | b/(2a), −b/a, −b/2                                                                                                |
|                                 | v1 à v4 case 5 (extremum) | c, −extremum, c + b²/(4a)                                                                                         |
| aab8e41c polynôme s'annulant    | v1                        | a(x + r)(x + s), (x − r)(x − s), a(x − r)(x + s)                                                                  |
|                                 | v2 (a)                    | −a, a·r·s (P(0)), a·r·s − r·s                                                                                     |
| 9adefa88 factoriser (v1)        | case 1                    | a(x + r)(x + s), (x − r)(x − s), a(x + r)(x − s)                                                                  |
| 82e40d16 tableau de signes      | v2 racines                | case 1 : −s, s ; case 2 : −r, r (signes opposés, ordre inversé)                                                   |
|                                 | v3 racines                | case 1 : −u, u ; case 2 : v, −v                                                                                   |
| afe51ac4 P(x) ≤ 0 (v3)          | case 1                    | crochets ouverts, le complémentaire, [−s ; −r]                                                                    |
| 33dffa7a f(x) ≥ 0 lu (v2)       | case 1                    | crochets ouverts, le complémentaire (f ≤ 0), ensemble prolongé à l'infini au lieu de l'intervalle de définition   |
| 5397c20f tableau de signes lu   | v1 à v3 racines           | l'opposé de la racine ; pour la parabole (v2), l'abscisse du sommet ; pour la droite (v3), l'ordonnée à l'origine |

Cases à moins de trois erreurs (tableaux de signes de 82e40d16 et 5397c20f) : une racine lue ou écrite n'a que
deux erreurs d'élève réelles (signe, ordre) ; l'avertissement restant est dit ici.

## Journal

- 2026-12-15 : chapitre retrouvé, 11 points, 66 modèles exportés et lus ; composition et page publiées.
- 2026-12-15 : « oui » de David aux 4 questions (découpage, composition, niveaux, erreurs prévues, série 062) ; phases
  0 du lot et des erreurs prévues proposées.
- 2026-12-16 : « oui » de David aux phases 0 (12 modèles neufs, erreurs prévues des 12 publiés).
- 2026-12-16 : 12 neufs écrits (`series-1gen-second-degre.py`) : 76 specs vertes, 1 800 tirages, 0 avertissement ;
  erreurs des Problèmes vérifiées sur tous les tirages (2 collisions corrigées : P1 v3 → a·k², P2 v2 → j ≥ 2) ;
  simulation prod 12 à créer ; essai local, aperçus de C5, P2, P3 vus (tableau de signes de C5 corrigé : bloc
  littéral, étiquette `f(x)` pour tenir sur iPhone). Écarts à la phase 0 : vrai/faux « tirés » = 6 variations à
  vérité fixe (3 affirmations × vrai, faux) ; intention `course` / `method` (ADR 0057) au lieu de `courseQuestion`.
- 2026-12-16 : lot `-erreurs` (agent) : 12 publiés, 105 erreurs prévues, specs vertes (12 × code 0), contrôle « seuls
  `expectedErrors` et `testSpecs` changent » OK, simulation prod 12 cibles. Écarts à la phase 0 : 0113c53d v3, v4 sans
  −b/2 (vaut la réponse ou b/2a) ; afe51ac4 v3 complémentaire à crochets fermés, 33dffa7a v2 tout ouvert (reprennent
  des specs publiées) ; 5397c20f : opposé d'une racine nulle = réponse sur quelques tirages, ignoré par le juge
  (assumé). Défaut ancien hors lot : aab8e41c v4 → V312. PR #4186 ouverte.
- 2026-12-16 : PR #4186 mergée ; worktree de rangement ouvert, simulations refaites (12 à créer, 12 cibles).
- 2026-12-16 : 12 brouillons créés en prod par David ; migration de rangement générée (12 rangés), test d'intégration vert ; PR #4188.
- 2026-12-16 : `update-published-questions --lot series-1gen-second-degre --publier` par David : 12 modifiés, relus conformes.
- 2026-12-16 : relecture des 12 brouillons validée par David (« je valide »).
