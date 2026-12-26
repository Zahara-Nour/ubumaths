In 1647, the Jesuit Grégoire de Saint-Vincent published a surprising property of the areas under the hyperbola. Soon afterwards, people understood that logarithms were hidden in it.

Let $f$ be the function defined on $]0\,;+\infty[$ by $f(x)=\dfrac{1}{x}$. For $0<a<b$, let $A(a\,;b)$ be the area under the curve of $f$ between the $x$-coordinates $a$ and $b$. Do not use the function $\ln$ before question 4.

```figure
fenetre: -0.75 ; 11.5 ; -0.8 ; 6
taille: grande
description: The decreasing curve of f between 0.88 and 2.15. The interval from 1 to 2 is cut into four equal parts. On each part, a blue rectangle goes above the curve and an orange rectangle stays below it.
---
pour i de 0 a 3:
  a = 1 + i/4
  b = a + 1/4
  polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(1/a), visible=faux), point(5*a, 5*(1/a), visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
  polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(1/b), visible=faux), point(5*a, 5*(1/b), visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
pour i de 0 a 39:
  p = 0.88 + i*1.27/40
  q = p + 1.27/40
  segment(point(5*p, 5*(1/p), visible=faux), point(5*q, 5*(1/q), visible=faux), couleur="noir", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(11.35, 0, visible=faux), couleur="gris")
vecteur(point(0, 0, visible=faux), point(0, 5.9, visible=faux), couleur="gris")
segment(point(0, 5, visible=faux), point(5, 5, visible=faux), couleur="gris", trait="tirets")
texte(5, -0.45, "1")
texte(10, -0.45, "2")
texte(-0.35, 5, "1")
texte(-0.35, -0.45, "0")
```

1. We cut $[1\,;2]$ into $n$ intervals of equal width. On each one, we draw a rectangle under the curve and a rectangle that goes above it; the figure shows the case $n=4$. Express in terms of $n$ the two sums of areas, then the gap between them. Give two bounds for $A(1\,;2)$ using $n=4$. Which value of $n$ is enough for a gap of $0.001$?
2. Let $k>0$. We cut $[a\,;b]$ and $[ka\,;kb]$ into $n$ intervals of equal width, then draw the rectangles as in question 1). Compare the areas of the rectangles in the two figures. Deduce that $A(ka\,;kb)=A(a\,;b)$.
3. For $x\geqslant1$, let $L(x)=A(1\,;x)$, with $L(1)=0$. Show that $L(xy)=L(x)+L(y)$ for $x\geqslant1$ and $y\geqslant1$. Deduce that $L(2^n)\geqslant\dfrac{n}{2}$ for every integer $n\geqslant1$. Can the area $L(x)$ be greater than $1\,000$?
4. With today's tools.
   a. Express $A(a\,;b)$ and $L(x)$ using the function $\ln$. Find the property of question 2) again. For which $x$-coordinate $b>1$ is $A(1\,;b)=1$?
   b. At which $x$-coordinates should we draw vertical lines to cut the region between the $x$-coordinates $1$ and $16$ into four parts of equal area?
   c. Where should we cut the region between the $x$-coordinates $a$ and $b$ into two parts of equal area? Give the result between $1$ and $100$, and compare it with the midpoint of the interval.
