1. **Affirmation 1 : vraie.**

   La fonction $f$ est deux fois dérivable sur $\mathbb{R}$. La dérivée de $x\mapsto\mathrm{e}^{\left(x^2\right)}$ est $x\mapsto2x\,\mathrm{e}^{\left(x^2\right)}$. On dérive un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&1\times\mathrm{e}^{\left(x^2\right)}+x\times2x\,\mathrm{e}^{\left(x^2\right)}\\
   &=&\left(1+2x^2\right)\mathrm{e}^{\left(x^2\right)}\end{array}$$

   On dérive encore un produit :

   $$\begin{array}{rcl}f''(x)&=&4x\,\mathrm{e}^{\left(x^2\right)}+\left(1+2x^2\right)\times2x\,\mathrm{e}^{\left(x^2\right)}\\
   &=&\left(4x+2x+4x^3\right)\mathrm{e}^{\left(x^2\right)}\\
   &=&2x\left(3+2x^2\right)\mathrm{e}^{\left(x^2\right)}\end{array}$$

   Les facteurs $3+2x^2$ et $\mathrm{e}^{\left(x^2\right)}$ sont strictement positifs, donc $f''(x)$ a le signe de $x$. Sur $]{-}\infty\,;\,0]$, $f''(x)\leqslant0$ : la fonction $f$ est concave sur cet intervalle.
2. **Affirmation 2 : vraie.**

   On forme les groupes l'un après l'autre.

   – Groupe 1 : on choisit 8 rapaces parmi 24, donc $\dbinom{24}{8}$ possibilités.

   – Groupe 2 : on choisit 8 rapaces parmi les 16 restants, donc $\dbinom{16}{8}$ possibilités.

   – Groupe 3 : il est formé des 8 derniers rapaces, donc une seule possibilité.

   D'après le principe multiplicatif, le nombre de répartitions est :

   $$\dbinom{24}{8}\times\dbinom{16}{8}=\dfrac{24!}{8!\,16!}\times\dfrac{16!}{8!\,8!}=\dfrac{24!}{(8!)^3}.$$
3. **Affirmation 3 : vraie.**

   La fonction $f$ est une solution de l'équation différentielle, donc $f'(x)=-f(x)+1$ pour tout réel $x$.

   La fonction $g$ est dérivable sur $\mathbb{R}$ et, comme la dérivée d'une constante est nulle, $g'(x)=f'(x)$. Donc, pour tout réel $x$ :

   $$\begin{array}{rcl}g'(x)&=&-f(x)+1\\
   &=&-\bigl(f(x)-1\bigr)\\
   &=&-g(x).\end{array}$$
4. **Affirmation 4 : fausse.**

   Pour tout entier $n\geqslant1$, $-1\leqslant\sin(n)\leqslant1$. On divise par $n$, qui est strictement positif :

   $$-\dfrac{1}{n}\leqslant u_n\leqslant\dfrac{1}{n}$$

   Or $\lim\limits_{n\to+\infty}\left(-\dfrac{1}{n}\right)=0$ et $\lim\limits_{n\to+\infty}\dfrac{1}{n}=0$. D'après le théorème des gendarmes, la suite $(u_n)$ converge vers $0$ : elle admet une limite.
5. **Affirmation 5 : fausse.**

   On cherche les abscisses des points d'intersection de la parabole et de la droite :

   $$\begin{array}{rcl}-x^2+4x+1=x+1&\iff&-x^2+3x=0\\
   &\iff&x(3-x)=0\end{array}$$

   Les solutions sont $0$ et $3$. Entre ces deux valeurs, $x\geqslant0$ et $3-x\geqslant0$, donc $x(3-x)\geqslant0$ : la parabole est au-dessus de la droite.

   L'aire du domaine grisé est donc l'intégrale, entre $0$ et $3$, de la différence des deux fonctions, qui est $x\mapsto-x^2+3x$ :

   $$\displaystyle\int_0^3\left(-x^2+3x\right)\mathrm{d}x=\,\Big[{-}\dfrac{x^3}{3}+\dfrac{3x^2}{2}\Big]_0^3$$

   Le crochet vaut $-9+\dfrac{27}{2}-0=4{,}5$.

   L'aire du domaine grisé est égale à $4{,}5$ unités d'aire, et non $6{,}5$.
