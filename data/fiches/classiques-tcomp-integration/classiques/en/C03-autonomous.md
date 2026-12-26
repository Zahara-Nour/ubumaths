To describe inequality in a country, we rank its inhabitants from the poorest to the richest. For $x$ in $[0\,;1]$, let $L(x)$ be the share of total income received by the poorest share $x$ of the population. For example, $L(0.5)=0.3$ means that the poorest half receives ~30~% of total income. The curve of $L$ is called the **Lorenz curve**.

The function $L$ is continuous, increasing and convex on $[0\,;1]$, with $L(0)=0$ and $L(1)=1$.

```courbe
x: 0 ; 1
y: 0 ; 1
grille: 0.2 ; 0.2
repere: orthonormé
axes: x = Share of the population ; y = Share of income
f(x) = x   gris
g(x) = 0.35*x + 0.65*x^4   bleu
aire: f ; g ; 0 ; 1
taille: moyenne
description: In a square of side 1, the line with equation y = x joins two opposite corners. A Lorenz curve joins the same corners and lies below the line. The region between them is shaded.
```

At the beginning of the 20th century, the Italian statistician Corrado Gini summed up this curve with a single number. The **Gini index** $G$ is the area between the line with equation $y=x$ and the Lorenz curve, divided by the area of the triangle under this line.

1. Show that $L(x)\leqslant x$ on $[0\,;1]$, then that $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x$. Between which numbers does the index $G$ lie? What does $G=0$ mean?
2. Let $n$ be an integer, $n\geqslant1$. Calculate the index $G$ of a country where $L(x)=x^n$, then its limit as $n$ tends to $+\infty$. Interpret this limit.
3. The table gives the Lorenz curve of living standards in metropolitan France in 2024 (calculated from Insee data).

   | $x$ | $L(x)$ |
   | --- | --- |
   | $0$ | $0$ |
   | $0.1$ | $0.032$ |
   | $0.2$ | $0.084$ |
   | $0.3$ | $0.146$ |
   | $0.4$ | $0.219$ |
   | $0.5$ | $0.301$ |
   | $0.6$ | $0.393$ |
   | $0.7$ | $0.495$ |
   | $0.8$ | $0.612$ |
   | $0.9$ | $0.751$ |
   | $1$ | $1$ |

   Calculate an approximate value of $G$ with the trapezium rule, rounded to three decimal places. Is it too small or too large? Check this by starting again with ~5~ trapezia.
4. Each inhabitant pays the same proportion $t$ of their income, with $0\leqslant t\leqslant1$. The money is then shared equally among all the inhabitants. Express the new Lorenz curve $K(x)$ in terms of $L(x)$, $t$ and $x$. Show that the new index is $(1-t)G$. Which proportion $t$ brings the index from ~0.5~ down to ~0.3~?
5. In country B, the Lorenz curve is that of the function $M$ defined by $M(x)=x^2$. In country C, it is that of the function $N$ defined by $N(x)=\dfrac{x+2x^3}{3}$. We accept that $N$ is increasing and convex. Compare the indices of the two countries, then study the relative position of the two curves. In each country, what share of total income is received by the poorest ~20~%, then by the richest ~10~%? What can we conclude about the Gini index?
