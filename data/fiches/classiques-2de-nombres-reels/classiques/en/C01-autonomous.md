According to Pythagoras' theorem, the diagonal of a square with side ~1~ has length $\sqrt{2}$. Is this number equal to a fraction? We are going to answer by looking only at the last digit of whole numbers.

```figure
fenetre: -0.5 ; 1.4 ; -0.35 ; 1.2
taille: petite
description: A square with side 1 and one of its diagonals.
---
P = point(0, 0, visible=faux)
Q = point(1, 0, visible=faux)
R = point(1, 1, visible=faux)
S = point(0, 1, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(P, R, couleur="orange", epaisseur=2)
angle(P, Q, R, marque="carre", couleur="bleu")
texte(0.5, -0.17, "1")
texte(1.14, 0.5, "1")
```

A number is **rational** if it can be written $\dfrac{p}{q}$, where ~p~ and ~q~ are two integers and $q\neq0$. Otherwise, it is **irrational**. The sum, the difference, the product and the quotient of two rational numbers are rational numbers (we do not divide by ~0~).

The units digit of a product depends only on the units digit of each factor. For example, $27\times34$ ends in ~8~, like $7\times4$.

1. What can the units digit of the square of a natural number be? And the units digit of twice the square of a natural number?
2. Suppose that $\sqrt{2}=\dfrac{p}{q}$, where ~p~ and ~q~ are strictly positive integers and the fraction is in its lowest terms. By comparing the units digits of ~p^2~ and ~2q^2~, find a contradiction. Conclude.
3. Let ~a~ and ~b~ be two rational numbers.
   a. Suppose that $a+b\sqrt{2}=0$. Show that ~a=0~ and ~b=0~.
   b. Deduce all the rational numbers ~a~ and ~b~ such that $a+b\sqrt{2}=5-3\sqrt{2}$.
