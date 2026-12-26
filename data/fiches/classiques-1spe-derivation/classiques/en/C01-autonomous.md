According to a Greek legend, an oracle asked for the volume of a cubic altar to be doubled. If the edge of the altar has length ~1~, the edge of the new altar is the positive number $\alpha$ such that $\alpha^3=2$: it is written $\sqrt[3]{2}$. To calculate it, we use the function ~f~ defined on $]0\,;+\infty[$ by ~f(x)=x^3-2~.

Source: Theon of Smyrna, Mathematics Useful for Understanding Plato, quoting Eratosthenes.

Newton's idea is to replace the curve with a tangent. We start from ~x_0=2~. The tangent to the curve of ~f~ at the point with ~x~-coordinate ~x_0~ crosses the ~x~-axis at the point with ~x~-coordinate ~x_1~; the tangent at the point with ~x~-coordinate ~x_1~ crosses it at the point with ~x~-coordinate ~x_2~, and so on. The first tangent is drawn as a dashed line.

```courbe
x: 0 ; 2.5
y: -4 ; 8
grille: 1 ; 2
f(x) = x^3 - 2 sur ]0 ; 2.5]   bleu   nom=C_f
tangente: f ; 2
taille: moyenne
description: Curve of the function f and its tangent at the point with x-coordinate 2; the tangent crosses the x-axis slightly to the right of the curve.
```

1. Study the variations of ~f~ and show that $1<\alpha<2$. Prove that the tangent at the point with ~x~-coordinate ~a>0~ crosses the ~x~-axis at the point with ~x~-coordinate $\dfrac{2a^3+2}{3a^2}$.
2. Write a Python function `newton(n)` which returns ~x_n~. Give approximate values of ~x_1~ to ~x_5~. What can we conjecture?
3. Expand ~(x-a)^2 (x+2a)~. Deduce the position of the curve of ~f~ relative to its tangents, then prove that $x_n\geqslant\alpha$ for every natural number ~n~ and that the sequence ~(x_n)~ is decreasing. We assume that all the numbers ~x_n~ are strictly positive.
4. Using ~x_4~ and the cubes of two well-chosen decimal numbers, find two numbers that differ by ~0.00001~ and between which $\alpha$ lies.
