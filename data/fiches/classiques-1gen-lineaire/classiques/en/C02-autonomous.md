A square pool is surrounded by a border of paving slabs. The pool has sides of ~n~ metres, where ~n~ is a whole number. The slabs are squares with sides of ~1~ m. The border is one slab wide and goes all the way round the pool, corners included.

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

Let ~u(n)~ be the number of slabs needed.

1. Find a formula that gives ~u(n)~ in terms of ~n~. Explain it in two different ways, by cutting up the border in two ways.
2. A sequence.
   a. Show that the sequence ~u~ is arithmetic. Use the figure to explain its common difference.
   b. How many slabs are needed for a pool with sides of ~25~ m?
3. We have ~150~ slabs. What is the side of the largest pool that can be surrounded? How many slabs are left over?
4. One border after another. A grey slab with sides of ~1~ m is laid on the ground. It is surrounded by a first border of slabs, then the square obtained is surrounded by a second border, and so on. Let ~v(k)~ be the number of slabs in border number ~k~.
   a. Explain why border number ~k~ surrounds a square with sides of ~2k-1~ metres. Deduce ~v(k)~ in terms of ~k~, then say what type of sequence ~v~ is.
   b. ~10~ borders have been laid. What is the side of the large square obtained? How many slabs does it contain in all, including the grey one?
