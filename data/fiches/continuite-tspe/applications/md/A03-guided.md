On considère la suite ~(u_n)~ définie par ~u_0=0~ et, pour tout entier naturel ~n~, ~u_{n+1}=sqrt(2+u_n)~.

On note ~f~ la fonction définie sur $[-2\,;+\infty[$ par ~f(x)=sqrt(2+x)~, de sorte que ~u_{n+1}=f(u_n)~. On admet que ~f~ est continue sur $[-2\,;+\infty[$.

Le graphique ci-dessous représente la courbe ~C_f~ de ~f~ et la droite ~d~ d'équation ~y=x~.

```courbe
x: -0.25 ; 2.5
y: -0.25 ; 2.5
grille: 0.5 ; 0.5
taille: grande
f(x) = sqrt(2+x)   bleu   nom=C_f
d(x) = x   noir   nom=d
description: Courbe de la fonction racine de 2 + x, croissante, et droite d'équation y = x ; elles se coupent au point de coordonnées (2 ; 2).
```

1. Étudier la fonction ~f~ sur $[0\,;2]$.
   a. Justifier que ~f~ est croissante sur $[0\,;2]$.
   b. Calculer ~f(0)~ et ~f(2)~. En déduire que, pour tout ~x~ de $[0\,;2]$, ~f(x)~ appartient à $[0\,;2]$.
2. Sur le graphique, construire sur l'axe des abscisses les termes ~u_0~, ~u_1~, ~u_2~ et ~u_3~, sans les calculer, en utilisant la courbe ~C_f~ et la droite ~d~. Quelle conjecture peut-on faire sur le sens de variation et sur la limite de la suite ~(u_n)~ ?
3. Démontrer par récurrence que, pour tout entier naturel ~n~ : ~0<=u_n<=u_{n+1}<=2~.
4. Limite de la suite.
   a. En déduire que la suite ~(u_n)~ converge. On note $\ell$ sa limite ; justifier que $\ell$ appartient à $[0\,;2]$.
   b. En utilisant la continuité de ~f~, justifier que $\ell=f(\ell)$.
   c. Résoudre cette équation et en déduire la valeur de $\ell$.
