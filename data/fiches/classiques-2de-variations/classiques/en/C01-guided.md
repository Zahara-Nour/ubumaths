A wooden board has the shape of a triangle $ABC$, with ~BC=12~ dm. Its height $[AH]$ is ~8~ dm. The point $H$ is on $[BC]$, with ~BH=5~ dm.

A rectangle $MNPQ$ is cut out of the board: $Q$ and $P$ are on $[BC]$, $M$ is on $[AB]$ and $N$ is on $[AC]$. Let ~x~ be the height $MQ$ of the rectangle, in dm, and ~f(x)~ its area, in dm². What is the largest possible rectangle?

```figure
fenetre: -1 ; 13 ; -2.2 ; 9
taille: moyenne
description: A triangle ABC with base BC = 12 dm. Its height AH, dashed, is 8 dm. The point H is on BC, closer to B than to C. A rectangle MNPQ, in orange, sits on BC: Q and P on BC, M on AB, N on AC. Its height MQ is marked x.
---
polygone(point(1.625, 2.6, visible=faux), point(9.725, 2.6, visible=faux), point(9.725, 0, visible=faux), point(1.625, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
polygone(point(5, 8, visible=faux), point(0, 0, visible=faux), point(12, 0, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.08, epaisseur=2)
segment(point(5, 8, visible=faux), point(5, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
angle(point(5, 8, visible=faux), point(5, 0, visible=faux), point(12, 0, visible=faux), marque="carre", couleur="gris")
A = point(5, 8, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(12, 0, etiquette="bas-droite")
H = point(5, 0, etiquette="bas")
M = point(1.625, 2.6, etiquette="haut-gauche")
N = point(9.725, 2.6, etiquette="haut-droite")
P = point(9.725, 0, etiquette="bas")
Q = point(1.625, 0, etiquette="bas")
texte(2.05, 1.3, "x")
texte(5.3, 5.2, "8 dm", ancre="gauche")
vecteur(point(6, -1.25, visible=faux), point(0, -1.25, visible=faux), couleur="gris")
vecteur(point(6, -1.25, visible=faux), point(12, -1.25, visible=faux), couleur="gris")
texte(6, -1.75, "12 dm")
```

1. The area of the rectangle. The segment $[AH]$ meets the segment $[MN]$ at a point $K$.
   a. Take ~x=2~. Work out $AK$. Using similar triangles, show that ~MN=9~. Deduce ~f(2)~.
   b. General case. What values can ~x~ take? Show that ~MN=12-1.5x~, then that ~f(x)=12x-1.5x^2~.
   c. Work out ~f(0)~ and ~f(8)~. What happens to the rectangle in these two cases?
2. A conjecture.
   a. Copy and complete the two tables.

      | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | | |

      | $x$ | $5$ | $6$ | $7$ | $8$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | |

   b. Draw the graph of ~f~. Where does ~f~ seem to be increasing? Decreasing? For which value of ~x~ does the area seem to be the largest?
3. The proof. Let ~a~ and ~b~ be two numbers in $[0\,;8]$, with ~a<b~.
   a. Show that ~f(b)-f(a)=(b-a)(12-1.5(a+b))~.
   b. Suppose that ~b<=4~. Compare ~a+b~ and ~8~. Deduce whether ~f~ is increasing or decreasing on $[0\,;4]$. Do the same on $[4\,;8]$.
   c. Draw up the table of variations of ~f~. Give the maximum area and the dimensions of the rectangle. What fraction of the area of the triangle is this?
   d. Another proof. Expand ~24-1.5(x-4)^2~. Explain how this form gives the maximum of ~f~.
4. Two requests.
   a. We want a rectangle with an area of at least ~18~ dm². Work out ~f(6)~. Using the table of variations, give all the possible heights ~x~.
   b. We want a square. What is its height? What is its area? Is it the largest rectangle? Give the percentage of the maximum area obtained.
5. Any triangle. Now let ~BC=L~ and ~AH=h~, with $H$ on $[BC]$, endpoints included. Let ~S~ be the area of the triangle.
   a. Show that $f(x)=\dfrac{Lx(h-x)}{h}$ for ~x~ in $[0\,;h]$.
   b. Show that $f(x)=\dfrac{Lh}{4}-\dfrac{L}{h}\left(x-\dfrac{h}{2}\right)^2$. Deduce the maximum area in terms of ~S~. At what height is it reached?
   c. Another board is a right-angled triangle with sides ~6~, ~8~ and ~10~ dm. The rectangle is placed on the hypotenuse, then on the side of ~8~ dm. In each case, give the dimensions, the area and the perimeter of the largest rectangle.
6. The proof by folding. Go back to the first board, drawn on paper, with ~x=4~. The three corners are folded inwards: $AMN$ along $[MN]$, $BMQ$ along $[MQ]$ and $CNP$ along $[NP]$.
   a. Show that $K$ is the midpoint of $[AH]$. Where does the point $A$ land after folding?
   b. Show that $Q$ is the midpoint of $[BH]$. Where does the point $B$ land? And the point $C$?
   c. Explain why the three corners cover the rectangle exactly, with no gap and no overlap. Which result do we find again?
