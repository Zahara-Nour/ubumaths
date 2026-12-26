According to a Greek legend, an oracle asked for the volume of a cubic altar to be doubled. If the edge of the altar has length ~1~, the edge of the new altar is the positive number $\alpha$ such that $\alpha^3=2$: it is written $\sqrt[3]{2}$. To calculate it, we use the function ~f~ defined on $]0\,;+\infty[$ by ~f(x)=x^3-2~ and its tangents. The figure shows its curve and, as a dashed line, its tangent at the point with ~x~-coordinate ~2~.

Source: Theon of Smyrna, Mathematics Useful for Understanding Plato, quoting Eratosthenes.

```courbe
x: 0 ; 2.5
y: -4 ; 8
grille: 1 ; 2
f(x) = x^3 - 2 sur ]0 ; 2.5]   bleu   nom=C_f
tangente: f ; 2
taille: moyenne
description: Curve of the function f and its tangent at the point with x-coordinate 2; the tangent crosses the x-axis slightly to the right of the curve.
```

1. The solution we are looking for.
   a. Show that ~f~ is strictly increasing on $]0\,;+\infty[$. What is the value of $f(\alpha)$?
   b. Calculate ~f(1)~ and ~f(2)~. Deduce that $1<\alpha<2$.
2. Newton's idea: replace the curve with a tangent.
   a. Find an equation of the tangent to the curve of ~f~ at the point with ~x~-coordinate ~2~. At which point does it cross the ~x~-axis?
   b. Let ~a>0~. Show that ~y=3a^2 x-2a^3-2~ is an equation of the tangent at the point with ~x~-coordinate ~a~.
   c. Show that this tangent crosses the ~x~-axis at the point with ~x~-coordinate $\dfrac{2a^3+2}{3a^2}$, and that this number is equal to $a-\dfrac{f(a)}{f'(a)}$.
3. We start again with the tangent at the new point, and so on. So let ~x_0=2~ and, for every natural number ~n~:

   $$x_{n+1}=\dfrac{2x_n^3+2}{3x_n^2}$$

   a. Calculate ~x_1~ and ~x_2~ as fractions.
   b. The function `newton(n)` must return ~x_n~. Fill in the dotted line.

      ```python
      def newton(n):
          x = 2
          for k in range(n):
              x = .........
          return x
      ```

   c. Give an approximate value of ~x_3~, ~x_4~ and ~x_5~. What can we conjecture?
4. Why the method works. We assume that all the numbers ~x_n~ are strictly positive.
   a. Let ~a>0~. Show that, for every ~x>0~, ~f(x)-(3a^2 x-2a^3-2)=(x-a)^2 (x+2a)~.
   b. Deduce the position of the curve of ~f~ relative to each of its tangents.
   c. The point of the tangent with ~x~-coordinate ~x_{n+1}~ is on the ~x~-axis. Deduce that ~f(x_{n+1})>=0~, then that $x_n\geqslant\alpha$ for every natural number ~n~.
   d. Show that $x_{n+1}-x_n=-\dfrac{f(x_n)}{f'(x_n)}$. Deduce whether the sequence ~(x_n)~ is increasing or decreasing.
5. Calculate ~1.25992^3~ and ~1.25993^3~ with a calculator. Deduce a lower and an upper bound for $\alpha$, then an upper bound for the error made when $\alpha$ is replaced with ~x_4~.
