Ce puzzle amusait Lewis Carroll, l'auteur d'*Alice au pays des merveilles*. On découpe un carré de côté ~8~ en quatre pièces : deux triangles rectangles de côtés ~3~ et ~8~, et deux trapèzes rectangles de bases ~3~ et ~5~ et de hauteur ~5~.

```figure
fenetre: -0.4 ; 8.4 ; -0.4 ; 8.4
taille: petite
grille: 1
description: Un carré de 8 carreaux de côté, découpé en quatre pièces. En haut, deux triangles rectangles de côtés 3 et 8, numérotés 1 et 2. En bas, deux trapèzes rectangles de bases 3 et 5 et de hauteur 5, numérotés 3 et 4.
---
polygone(point(0, 5, visible=faux), point(8, 5, visible=faux), point(8, 8, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
polygone(point(0, 5, visible=faux), point(8, 8, visible=faux), point(0, 8, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
polygone(point(0, 0, visible=faux), point(5, 0, visible=faux), point(3, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
polygone(point(5, 0, visible=faux), point(8, 0, visible=faux), point(8, 5, visible=faux), point(3, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
texte(5.5, 5.95, "1")
texte(2.5, 7.05, "2")
texte(2, 2.5, "3")
texte(6, 2.5, "4")
```

On assemble les mêmes pièces autrement. Elles semblent former un rectangle de ~13~ sur ~5~.

```figure
fenetre: -0.4 ; 13.4 ; -0.4 ; 5.4
taille: moyenne
grille: 1
description: Les quatre mêmes pièces, assemblées autrement. Elles semblent former un rectangle de 13 carreaux sur 5. En bas, le triangle 1 puis le trapèze 3. En haut, le trapèze 4 puis le triangle 2. Un trait épais suit la diagonale.
---
polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
polygone(point(5, 2, visible=faux), point(13, 5, visible=faux), point(5, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
polygone(point(8, 0, visible=faux), point(13, 0, visible=faux), point(13, 5, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
polygone(point(0, 0, visible=faux), point(5, 2, visible=faux), point(5, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
segment(point(0, 0, visible=faux), point(13, 5, visible=faux), couleur="noir", epaisseur=3)
texte(5.5, 0.95, "1")
texte(7.5, 4.05, "2")
texte(10.5, 2, "3")
texte(2.5, 3, "4")
```

L'unité est le côté d'un carreau.

1. Les aires.
   a. Calculer l'aire du carré, puis celle d'un rectangle de ~13~ sur ~5~.
   b. Calculer l'aire de chacune des quatre pièces, puis leur total.
   c. Laquelle des deux aires de la question a) est celle des pièces ? Que peut-on soupçonner ?
2. Un alignement à vérifier. On choisit un repère dont l'origine est le coin en bas à gauche du rectangle. On note $A(0\,;0)$ et $C(13\,;5)$ deux coins du rectangle, et $B(5\,;2)$ le sommet commun aux pièces 2 et 4.
   a. Calculer les coordonnées des vecteurs $\overrightarrow{AB}$ et $\overrightarrow{BC}$.
   b. Calculer leur déterminant. Les points $A$, $B$ et $C$ sont-ils alignés ?
3. Un écart presque invisible.
   a. Calculer les pentes des droites $(AB)$, $(BC)$ et $(AC)$. Donner leurs valeurs décimales, arrondies au millième si besoin.
   b. Déterminer l'équation réduite de chacune de ces trois droites.
   c. Calculer l'ordonnée du point de $(AC)$ d'abscisse ~5~. Le point $B$ est-il au-dessus ou au-dessous de $(AC)$ ? De combien ?
4. Le carré en trop. On note $D(8\,;3)$ le sommet commun aux pièces 1 et 3.
   a. Le point $D$ est-il au-dessus ou au-dessous de $(AC)$ ? De combien ?
   b. Démontrer que $ABCD$ est un parallélogramme.
   c. Que représente ce parallélogramme dans le puzzle ? Quelle est son aire ? Répondre à la question du titre.
5. Un carré plus grand. On découpe de la même façon un carré de côté ~13~ : deux triangles rectangles de côtés ~5~ et ~13~, et deux trapèzes rectangles de bases ~5~ et ~8~ et de hauteur ~8~. Les pièces semblent former un rectangle de ~21~ sur ~8~. Les points sont maintenant $A(0\,;0)$, $B(8\,;3)$, $C(21\,;8)$ et $D(13\,;5)$.
   a. Comparer l'aire du carré et celle du rectangle.
   b. Montrer que $A$, $B$ et $C$ ne sont pas alignés. Le point $B$ est-il au-dessus ou au-dessous de $(AC)$ ? Et le point $D$ ?
   c. Que font les pièces cette fois ? Sur quelle aire ?
6. Un puzzle honnête ? Le carré a maintenant pour côté ~c~. On le découpe avec les longueurs ~u~ et ~c-u~, où ~c-u~ est positif et plus petit que ~u~. Le rectangle annoncé mesure ~c+u~ sur ~u~. Par exemple, le premier puzzle correspond à ~c=8~ et ~u=5~.
   a. Justifier que les deux aires sont égales quand ~c^2=u(c+u)~.
   b. On pose $r=\dfrac{c}{u}$. Montrer que cette condition s'écrit ~r^2=r+1~.
   c. Vérifier que le nombre $\dfrac{1+\sqrt{5}}{2}$, appelé nombre d'or, convient. En donner une valeur approchée au millième, puis la comparer aux valeurs de ~r~ dans les deux puzzles.
