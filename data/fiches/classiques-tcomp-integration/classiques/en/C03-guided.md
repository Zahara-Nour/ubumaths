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

1. A formula.
   a. Show that $L(x)\leqslant x$ for every $x$ in $[0\,;1]$. What does this inequality say about the poorest share $x$ of the population?
   b. Show that $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x$.
   c. Show that $0\leqslant G\leqslant1$. What are $L(x)$ and $G$ if all the inhabitants have the same income?
2. Some models.
   a. Let $n$ be an integer, $n\geqslant1$, and $L(x)=x^n$. Show that $G=\dfrac{n-1}{n+1}$. Calculate $G$ for $n=2$ and for $n=3$.
   b. What is the limit of $G$ as $n$ tends to $+\infty$? For $n=20$, what share of total income do the poorest ~90~% receive? Interpret.
   c. Now let $L(x)=x\,\mathrm{e}^{x-1}$. Check that $x\mapsto(x-1)\,\mathrm{e}^{x-1}$ is an antiderivative of $L$. Deduce the exact value of $G$, then its value rounded to three decimal places.
3. Real data. The table gives the Lorenz curve of living standards in metropolitan France in 2024 (calculated from Insee data).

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

   a. We join these points with segments. Calculate the area under the line obtained, using ~10~ trapezia. Deduce an approximate value of $G$, rounded to three decimal places.
   b. The function $L$ is convex. Is the value found too small or too large?
   c. Start again with only ~5~ trapezia, keeping every other row of the table. Is the result consistent with question b)?
   d. Is the model $x\,\mathrm{e}^{x-1}$ of question 2) more equal or less equal than France in 2024?
4. Collecting and redistributing. Each inhabitant pays the same proportion $t$ of their income, with $0\leqslant t\leqslant1$. The money is then shared equally among all the inhabitants.
   a. Explain why the new Lorenz curve is that of the function $K$ defined by $K(x)=(1-t)L(x)+tx$.
   b. Show that $x-K(x)=(1-t)\left(x-L(x)\right)$. Deduce that the new Gini index is $(1-t)G$.
   c. Which proportion $t$ brings the index from ~0.5~ down to ~0.3~?
5. One number does not say everything. In country B, the Lorenz curve is that of the function $M$ defined by $M(x)=x^2$. In country C, it is that of the function $N$ defined by $N(x)=\dfrac{x+2x^3}{3}$.
   a. Check that $N(0)=0$, that $N(1)=1$ and that $N$ is increasing and convex on $[0\,;1]$. Show that the two countries have the same Gini index.
   b. Check that $N(x)-M(x)=\dfrac{x(2x-1)(x-1)}{3}$. Deduce the relative position of the two curves.
   c. In each country, what share of total income is received by the poorest ~20~%? by the poorest half? by the richest ~10~%? Compare the two countries.
