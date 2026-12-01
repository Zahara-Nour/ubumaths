# Relevé — automatismes du lycée, bloc « fonctions et représentations » (BROUILLON)

> Chantier `automatismes-lycee-fonctions` ([journal](automatismes-lycee-fonctions-progress.md)). Brouillon du
> 2026-12-01 : rapports bruts des agents (exercices `1A-F01` à `1A-F08` de l'autre plateforme, les 58, copie locale), à
> relire dans le code et à mettre en forme ligne du BO par ligne (modèle : relevé du bloc des évolutions).

## Les lignes du BO

| Ligne | Texte                                                                                    | BO           |
| ----- | ---------------------------------------------------------------------------------------- | ------------ |
| L1    | Déterminer graphiquement des images et des antécédents                                   | 2            |
| L2    | Exploiter une équation de courbe (appartenance d'un point, calcul de coordonnées)        | 2            |
| L3    | Reconnaître l'expression d'une fonction linéaire, affine ; leur courbe est une droite    | 2            |
| L4    | Résoudre graphiquement une équation, une inéquation du type f(x) = k, f(x) < k, etc.     | 1_SPE, 1_GEN |
| L5    | Déterminer graphiquement le signe d'une fonction ou son tableau de variations            | 1_SPE, 1_GEN |
| L6    | Tracer une droite donnée par son équation réduite ou par un point et son coef. directeur | 1_SPE, 1_GEN |
| L7    | Lire graphiquement l'équation réduite d'une droite                                       | 1_SPE, 1_GEN |
| L8    | Déterminer le coefficient directeur d'une droite à partir de deux de ses points          | 1_SPE, 1_GEN |

## Renvois en prod (MCP, 2026-12-01)

- Liste 2 : 2-491, 2-492, 3-040, 2-331, 2-447, 3-041, 3-044, 5-096, 5-143 (et 5-047, 5-128 de repérage).
- Listes 1_SPE, 1_GEN, T_SPE, T_COMP : en plus 2-336, 2-448, 1SPE-432 (1GEN-062), 2-328, 2-329, 2-330, 2-349,
  2-316, 1SPE-433 (1GEN-063), 2-314, 2-315, 3-045, 3-067, 1SPE-434 (1GEN-064). 1_GEN seule : 2-347, 2-348, 2-352.
- Dans aucune liste, mais dans le bloc : 2-338 (f(x) = g(x) graphiquement, 406fd9a8), 2-453 (f(x) < g(x),
  7efd2e76), 2-350 (extremums lus, 39154ac5), 2-473 (lire un tableau de variations), 2-439 (équation réduite),
  2-441 (point et pente), 2-442 (pente lue sur l'équation), 2-313 (pente).

## Nos modèles publiés

## Lignes du BO

- 2de L1 images/antécédents graphiquement : 2-491 cc88ebd3 « Déterminer graphiquement des images » (2) · 2-492 17809937 « … antécédents » (5) · 3-040 d820232a « Image et antécédent » (11), 6897aa8b « Traduire f(a)=b » (4), 7c7b7593 « image ou antécédent avec une formule » (7) · 2-327 42c19a19 « Point d'une courbe : image et antécédent » (2) · 5-096 6f3c6c5f « Lire un graphique cartésien » (2) · 5-143 832df844 (2)
- 2de L2 équation de courbe (appartenance, coordonnées) : 2-331 bcfbf5f8 « Un point est-il sur la courbe ? (calcul) » (4) · 2-447 ddc60d24 « Coordonnées d'un point de la courbe » (5) · 3-066 7c07749c « point sur la droite d'une fonction affine » (2), 15ddcc75 « image par une fonction affine » (4) · 3-064 81dda1bd « image par une fonction linéaire » (4)
- 2de L3 reconnaître linéaire/affine, droite : 3-041 0612be84 (3) · 3-044 2d29792b « Vocabulaire des fonctions affines » (4), 0d43f797 (9), 1c5bce2c (12) « Reconnaître une fonction affine », 9414e0a3 « coefficients sur l'expression » (8) · 3-043 45247528 « linéaire et proportionnalité » (7)
- 1re L4 résoudre graphiquement f(x)=k, f(x)<k : 2-336 2a249385 (4, algébrique, fonction de référence) · 2-448 d86c9577 (3, algébrique), 95ee57c8 « f(x)<k sur une courbe » (2) · 3-042 eb04ebf7 (2) · 3-065 77500c81 (2) · 2-339 75fe996a (30) · 2-341 9c4f6b4f (2) · 2-456 a55ad3b4 (2) · 2-462 08c059b8 (3) · 2-338 406fd9a8 « f(x)=g(x) graphiquement » (3) · 2-453 7efd2e76 « f(x)<g(x) » (3)
- 1re L5 signe / tableau de variations graphiquement : 1SPE-432 33dffa7a « Signe lu sur la courbe » (3), 5397c20f « tableau de signes lu sur la courbe » (2) · 2-349 7f82d15a « tableau de variations lu sur la courbe » (2), 3810a06c « Relier courbe et tableau de variations » (2) · 2-328 bba95c2d (20), 0f673c27 (3) · 2-329 0cecc7f2 (5) · 2-345 93bc8b5e (4) · 2-350 39154ac5 « Extremums lus » (3) · 2-473 9e35f8ba « Lire un tableau de variations » (2), 852e04db (3) · 2-348 7c0ee046 (9) · 2-352 6670b161 (3)
- 1re L6 tracer une droite (équation réduite ; point + coefficient directeur) : 2-316 8d4bd94d (2) · 1SPE-433 dc5d7cb6 (2) · 2-313 1354f768 (2)
- 1re L7 lire graphiquement l'équation réduite : f5585668 « Lire l'équation réduite d'une droite sur un graphique » (3, tagué 2-314) · 2-315 f381c646 « pente sur un graphique » (3) · 3-045 c64028b0 (3) · 3-067 0d0e88f5 (2), b9771108 (2), 51a8db37 « expression d'une fonction affine sur sa droite » (3) · 2-439 7f308eb4 (4) · 2-442 49df6491 (2)
- 1re L8 coefficient directeur par deux points : 1SPE-434 / 2-313 7d6cf480 (3) · 2-314 6e074f0e « équation par deux points » (4) · 2-441 e6552232 (4) · 2-347 09f0c9ec (30) · 2-474 ae0ad163 (30) · 2-322 8725107f (5)
- Autres : 2-318 c23f5a94 (3), 336451af (6) parallèles ou sécantes · 2-319 718b7183 (3), b04072b2 (3) intersection

## Rapports bruts des agents

A (F01, F02-1..9) :
F01-1 image lue (spline) ✅ cc88ebd3 vérifié (parabole) ; 🟡 courbe libre, x à 0,5 près.
F01-2 antécédents 0/1/2+ ✅ 17809937 (titre) ; 🟡 cas sans antécédent / plusieurs, à vérifier.
F01-3 QCM phrase juste image/antécédent sur graphique ; 🟡 6897aa8b (non vérifié).
F01-4 f(x1)±f(x2) lus sur la courbe, QCM ; ❌ neuf.
F02-1 image par second degré (canonique, factorisée, ax²+b) ; 🟡 piège (-x)².
F02-2 image affine, coef fractionnaire ✅ 15ddcc75 vérifié ; 🟡 (m/n)x+y.
F02-3 image d'une fraction par affine ; 🟡 15ddcc75.
F02-4 image forme canonique a-(p/q)(x-b)² QCM ; 🟡.
F02-5 image de -5/4 par 2x²+5x+8 ; 🚀/meilleurs.
F02-6 f(x1)±×f(x2) affine, saisie ; ❌ neuf (même famille que F01-4).
F02-7 position relative de deux droites (équations), intervalle ; 7efd2e76 à vérifier (graphique ?).
F02-8 x·f(x)>0 lu sur la courbe, QCM ; ❌ neuf ou 🟡 33dffa7a.
F02-9 intersection droite / axe des abscisses (x;0) ; 718b7183/b04072b2 à vérifier.

B (F02-10..21) — lus en prod : 7efa9e79 (parabole ax² seule, 4 courbes), 7c07749c (A sur la droite de ax+b, Oui/Non).
F02-10 affine, b inconnu, A connu → ordonnée d'un autre point (QCM) ; 🟡 7c07749c / 15ddcc75.
F02-11 pente décimale, A(0;a) → ordonnée de B ; 🟡 idem.
F02-12 lire a de ax²+b sur la grille (piège f(1)=a+b) ; 🟡 129067e4 / 80489c90 ou ❌ — 1re spé second degré, hors lignes.
F02-13 parabole tracée → expression ax²+b, a(x-α)²+β (QCM) ; 🟡 7efa9e79 — second degré.
F02-14 idem forme factorisée ; 🟡 7efa9e79 — second degré.
F02-15 intersection de deux droites (produit des coordonnées) ✅ 718b7183 (titre).
F02-16 droite tracée → ordonnée en x = ±50..±100 (hors cadre) ; 🟡 f5585668.
F02-17 point au-dessus / sur / en dessous d'une droite tracée, x hors cadre ; ❌ neuf.
F02-18 point au-dessus/sur/en dessous d'une courbe donnée par expression ; 🟡 bcfbf5f8.
F02-19 antécédent de 0 par un trinôme (racines entières) ; 🟡 7c7b7593 / ✅ 1b1a6d7b.
F02-20 point sur l'hyperbole y=k/x, x fractionnaire ; ❌ neuf ou 🟡 bcfbf5f8.
F02-21 ordonnée du point d'abscisse négative sur y=ax²+bx+c ✅ ddc60d24 (titre ; à vérifier).

C (F03) — lus en prod : 0d43f797 (oui/non affine : ax, constante, x³, a/x, ax+b sous plusieurs écritures), 0612be84 (tracé « laquelle est linéaire »), 1c5bce2c (courbe affine ? oui/non, images fixes).
F03-1 QCM sur trois fonctions : x² qui s'annule après développement, (ax+b)/x, √x ; 🟡 0d43f797 « développer puis reconnaître ».
F03-2 une seule des 4 expressions est affine : a(x+b), (ax+b)/c, √a·x+b ; 🟡 0d43f797.
F03-3/4 f(x)=ax+b → choisir la droite parmi 4 (pente entière / fractionnaire ; pièges −a, 1/a, ±b) ; 🟡 f5585668 / 51a8db37 / 8d4bd94d.
F03-5 courbe tracée (droite, parabole, hyperbole, cubique) → choisir l'expression ; ❌ neuf (droite ou parabole).
F03-6 expression affine par deux points ✅ 6e074f0e (titre).
F03-7 4 courbes : laquelle est affine / linéaire / constante ; 🟡 0612be84.
F03-8 tracer f(x)=ax+b ✅ 8d4bd94d (titre).
F03-9 cases à cocher affine / linéaire / constante / pas affine ; 🟡 0d43f797 / 2d29792b.
F03-10 expression → courbe parmi 4 (affine, linéaire, constante, autre) ; 🟡 0612be84.

D (F04, F05) — modèles lus : 95ee57c8 (cubique translatée, f(x)<k 4 symboles, réunion d'intervalles), 7efd2e76 (parabole vs droite, 4 cas), 406fd9a8 (f=g parabole/droite {p;q}), 33dffa7a/5397c20f (signe cubique 3 racines, QCM puis tableau), 7f82d15a/3810a06c (variations cubique ou parabole, QCM).
F04-1 f(x)=k : nombre de solutions selon k (k à un extremum), somme/produit des solutions ; 🟡 nb de solutions selon k.
F04-2 nombre de solutions de f(x)=k sur courbe, saisie d'un entier ; ❌/🟡 à vérifier.
F04-3 QCM mixte (f(x)=0, maximum = ordonnée, signe sur intervalle) ; 🟡 piège max = ordonnée (39154ac5).
F04-4 nombre et signe des solutions de f(x)=0 ; ✅, 🟡 optionnel.
F04-5/6 f(x)⋚g(x) ✅ 7efd2e76 vérifié ; 🟡 cubique vs droite, 3 intersections, 2 intervalles.
F05-1 tableau de signes de g×h à partir de deux droites ; ❌ / prolongement.
F05-2/3 tableau signes/variations à compléter ✅ 5397c20f, 7f82d15a (QCM) ; 🟡 7f82d15a en tableau à compléter.
F05-4 tableau donné → choisir la courbe ✅ 3810a06c (parabole) ; 🟡 cubique.
F05-5 signe affine lu sur droite, tableau ✅ ; 🟡 5397c20f droite.
F05-6 signe parabole lue, tableau ; 🟡 5397c20f parabole 2 racines.

E (F06, F07, F08) — lus en prod (début des variations) : 8d4bd94d, dc5d7cb6, 1354f768, f381c646, f5585668, 7d6cf480.
F06-1 tracer y=mx+p (m entier −4..4 ou p/d) ✅ 8d4bd94d ; 🟡 y=mx (p=0) et y=p (horizontale).
F06-2 tracer par A et m entier ou fractionnaire ✅ dc5d7cb6, 1354f768 ; rien.
F07-1 m lu sur l'équation (y=b, y=x/a+b, (ax+b)/c, forme désordonnée) ; 🟡 9414e0a3 à vérifier.
F07-2 signes de m et p ↔ droite sans graduation (QCM à 4 graphiques) ; ❌ neuf.
F07-3 lire m sur un graphique ✅ f381c646 ; 🟡 droite horizontale m=0.
F07-4 lire y=mx+p sur un graphique ✅ f5585668 (requiredForm réduite) ; 🟡 horizontale.
F07-5 équation avec triangle de pente ✅ f5585668 ; forme cartésienne hors bloc.
F07-6 droite schématique → équation parmi 4 (signes de m et p, p=0 compris) ; ❌ même neuf que F07-2.
F08-1 image de x1+x2 par f affine connue par deux images ; rien (15ddcc75).
F08-2 m par deux points ✅ 7d6cf480 (coordonnées −5..5) ; 🟡 m=0, plage ±10, fraction à simplifier.
F08-3 m avec « f(2)=5 et f(6)=−3 » ; 🟡 7d6cf480 énoncé fonctionnel.
