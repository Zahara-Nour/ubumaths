A square pool is surrounded by a border of paving slabs. The pool has sides of ~n~ metres, where ~n~ is a whole number. The slabs are squares with sides of ~1~ m. The border is one slab wide and goes all the way round the pool, corners included. How many slabs are needed?

```figure
fenetre: -0.2 ; 14.2 ; -1.2 ; 5.2
taille: grande
description: Three square blue pools with sides of 1, 2 and 3 metres, side by side. Each one is surrounded by a border of square orange slabs, one slab wide.
---
pour i de 0 a 2:
    polygone(point(0+i, 0, visible=faux), point(0+i+1, 0, visible=faux), point(0+i+1, 0+1, visible=faux), point(0+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(0+i, 2, visible=faux), point(0+i+1, 2, visible=faux), point(0+i+1, 2+1, visible=faux), point(0+i, 2+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 1:
    polygone(point(0, j, visible=faux), point(0+1, j, visible=faux), point(0+1, j+1, visible=faux), point(0, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(2, j, visible=faux), point(2+1, j, visible=faux), point(2+1, j+1, visible=faux), point(2, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 1:
    pour j de 1 a 1:
        polygone(point(0+i, j, visible=faux), point(0+i+1, j, visible=faux), point(0+i+1, j+1, visible=faux), point(0+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(1.5, -0.7, "n = 1")
pour i de 0 a 3:
    polygone(point(4+i, 0, visible=faux), point(4+i+1, 0, visible=faux), point(4+i+1, 0+1, visible=faux), point(4+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(4+i, 3, visible=faux), point(4+i+1, 3, visible=faux), point(4+i+1, 3+1, visible=faux), point(4+i, 3+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 2:
    polygone(point(4, j, visible=faux), point(4+1, j, visible=faux), point(4+1, j+1, visible=faux), point(4, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(7, j, visible=faux), point(7+1, j, visible=faux), point(7+1, j+1, visible=faux), point(7, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 2:
    pour j de 1 a 2:
        polygone(point(4+i, j, visible=faux), point(4+i+1, j, visible=faux), point(4+i+1, j+1, visible=faux), point(4+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(6.0, -0.7, "n = 2")
pour i de 0 a 4:
    polygone(point(9+i, 0, visible=faux), point(9+i+1, 0, visible=faux), point(9+i+1, 0+1, visible=faux), point(9+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(9+i, 4, visible=faux), point(9+i+1, 4, visible=faux), point(9+i+1, 4+1, visible=faux), point(9+i, 4+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 3:
    polygone(point(9, j, visible=faux), point(9+1, j, visible=faux), point(9+1, j+1, visible=faux), point(9, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(13, j, visible=faux), point(13+1, j, visible=faux), point(13+1, j+1, visible=faux), point(13, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 3:
    pour j de 1 a 3:
        polygone(point(9+i, j, visible=faux), point(9+i+1, j, visible=faux), point(9+i+1, j+1, visible=faux), point(9+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(11.5, -0.7, "n = 3")
```

1. Observing.
   a. Count the slabs for ~n=1~, for ~n=2~ and for ~n=3~.
   b. Draw the pool with sides of ~4~ m and its border. How many slabs are there?
2. Four ways of counting. Four pupils each suggest a formula for the number of slabs around a pool with sides of ~n~ metres.

   | Pupil | Formula |
   | --- | --- |
   | Ali | $4(n+1)$ |
   | Bruna | $2(n+2)+2n$ |
   | Chloé | $(n+2)^2-n^2$ |
   | Driss | $4(n+2)$ |

   a. Here is how three of them counted. Who is speaking each time: Ali, Bruna or Chloé?

      - First pupil: "I count two whole sides, with their corners. I add the other two sides, without the corners."
      - Second pupil: "I count the large square, pool and border together. I take away the pool."
      - Third pupil: "I go round the pool. I cut the border into four strips of the same length, with just one corner in each strip."

   b. Show that Ali's, Bruna's and Chloé's formulae are all equal to ~4n+4~.
   c. Driss counts four whole sides, with their corners. What is his mistake? How can his formula be corrected?
3. A sequence. Let ~u(n)~ be the number of slabs around the pool with sides of ~n~ metres. So ~u(n)=4n+4~.
   a. Work out ~u(n+1)-u(n)~. What type of sequence is ~u~? Use the figure to explain where the extra slabs come from when the side of the pool increases by ~1~ m.
   b. How many slabs are needed for a pool with sides of ~25~ m?
   c. On a coordinate grid, plot the points with coordinates $(n\,;u(n))$ for ~n~ from ~1~ to ~6~. What do you notice?
4. We have ~150~ slabs.
   a. What is the side of the largest pool that can be surrounded?
   b. How many slabs are then left over?
   c. With ~202~ slabs, is it possible to surround a pool using every slab?
5. Water and slabs. The area of the pool is ~n^2~ square metres.
   a. Work out this area for ~n~ from ~1~ to ~5~. Is the sequence of areas arithmetic?
   b. Compare the area of the pool with the number of slabs for ~n=4~, then for ~n=5~. What happens next, as ~n~ keeps increasing?
