En 1647, le jésuite Grégoire de Saint-Vincent publie une propriété étonnante des aires sous l'hyperbole. Peu après, on comprend qu'elle cache les logarithmes.

Soit $f$ la fonction définie sur $]0\,;+\infty[$ par $f(x)=\dfrac{1}{x}$. Pour $0<a<b$, on note $A(a\,;b)$ l'aire sous la courbe de $f$ entre les abscisses $a$ et $b$. Avant la question 4, ne pas utiliser la fonction $\ln$.

```figure
fenetre: -0.75 ; 11.5 ; -0.8 ; 6
taille: grande
description: La courbe décroissante de f entre 0.88 et 2.15. L'intervalle de 1 à 2 est coupé en quatre parties égales. Sur chacune, un rectangle bleu dépasse la courbe et un rectangle orange reste en dessous.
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

1. On coupe $[1\,;2]$ en $n$ intervalles de même largeur. Sur chacun, on construit un rectangle sous la courbe et un rectangle qui la dépasse ; la figure montre le cas $n=4$. Exprimer en fonction de $n$ les deux sommes d'aires obtenues, puis leur écart. Encadrer $A(1\,;2)$ avec $n=4$. Quelle valeur de $n$ suffit pour un écart de $0.001$ ?
2. Soit $k>0$. On coupe $[a\,;b]$ et $[ka\,;kb]$ en $n$ intervalles de même largeur, puis on construit les rectangles comme à la question 1). Comparer les aires des rectangles des deux figures. En déduire que $A(ka\,;kb)=A(a\,;b)$.
3. Pour $x\geqslant1$, on pose $L(x)=A(1\,;x)$, avec $L(1)=0$. Montrer que $L(xy)=L(x)+L(y)$ pour $x\geqslant1$ et $y\geqslant1$. En déduire que $L(2^n)\geqslant\dfrac{n}{2}$ pour tout entier $n\geqslant1$. L'aire $L(x)$ peut-elle dépasser $1\,000$ ?
4. Avec les outils d'aujourd'hui.
   a. Exprimer $A(a\,;b)$ et $L(x)$ à l'aide de la fonction $\ln$. Retrouver la propriété de la question 2). Pour quelle abscisse $b>1$ a-t-on $A(1\,;b)=1$ ?
   b. À quelles abscisses faut-il tracer des droites verticales pour couper en quatre parts de même aire la surface comprise entre les abscisses $1$ et $16$ ?
   c. Où couper en deux parts de même aire la surface comprise entre les abscisses $a$ et $b$ ? Donner le résultat entre $1$ et $100$, et le comparer au milieu de l'intervalle.
