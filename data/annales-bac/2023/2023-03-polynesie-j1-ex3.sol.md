**Affirmation 1 : vraie.**

La fonction $f$ est deux fois dérivable sur $\mathbb{R}$. Pour tout réel $x$, $f'(x)=\mathrm{e}^{x}-1$ et $f''(x)=\mathrm{e}^{x}$.

Une exponentielle est strictement positive, donc $f''(x)>0$ pour tout réel $x$. La fonction $f$ est convexe sur $\mathbb{R}$.

**Affirmation 2 : vraie.**

Un produit est nul si et seulement si l'un de ses facteurs est nul.

- Pour tout réel $x$, $\mathrm{e}^{x}>0$, donc $\mathrm{e}^{x}+2>2$ : ce facteur n'est jamais nul.
- $2\mathrm{e}^{x}-6=0$ équivaut à $\mathrm{e}^{x}=3$, c'est-à-dire à $x=\ln(3)$.

L'équation a donc $\ln(3)$ pour unique solution dans $\mathbb{R}$.

**Affirmation 3 : fausse.**

Quand $x$ tend vers $+\infty$, le quotient est une forme indéterminée. On factorise le numérateur et le dénominateur par leur terme prépondérant :

$$\mathrm{e}^{2x}-1=\mathrm{e}^{2x}\left(1-\mathrm{e}^{-2x}\right)$$

et

$$\mathrm{e}^{x}-x=\mathrm{e}^{x}\left(1-x\,\mathrm{e}^{-x}\right).$$

Comme $\dfrac{\mathrm{e}^{2x}}{\mathrm{e}^{x}}=\mathrm{e}^{x}$, on obtient pour tout réel $x$ :

$$\dfrac{\mathrm{e}^{2x}-1}{\mathrm{e}^{x}-x}=\mathrm{e}^{x}\times\dfrac{1-\mathrm{e}^{-2x}}{1-x\,\mathrm{e}^{-x}}$$

On a $\lim\limits_{x\to+\infty}\mathrm{e}^{-2x}=0$ et, par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. Le dernier quotient tend donc vers $1$. Comme $\lim\limits_{x\to+\infty}\mathrm{e}^{x}=+\infty$, on conclut par produit :

$$\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{2x}-1}{\mathrm{e}^{x}-x}=+\infty.$$

La limite n'est pas $0$.

**Affirmation 4 : vraie.**

La fonction $F$ est dérivable sur $\mathbb{R}$. On dérive un produit, avec $\left(\mathrm{e}^{3x}\right)'=3\,\mathrm{e}^{3x}$. On obtient, pour tout réel $x$ :

$$\begin{array}{rcl}F'(x)&=&2\,\mathrm{e}^{3x}+(2x+1)\times3\,\mathrm{e}^{3x}\\
&=&(2+6x+3)\,\mathrm{e}^{3x}\\
&=&(6x+5)\,\mathrm{e}^{3x}\\
&=&f(x)\end{array}$$

Donc $F$ est une primitive de $f$ sur $\mathbb{R}$. De plus, $F(0)=1\times\mathrm{e}^{0}+4=5$.

Deux primitives de $f$ diffèrent d'une constante : $F$ est donc la seule qui prend la valeur $5$ en $0$.

**Affirmation 5 : fausse.**

La boucle ajoute un par un les nombres de la liste : à la fin, `S` contient leur somme. La fonction renvoie cette somme divisée par le nombre d'éléments, c'est-à-dire la **moyenne** de la liste.

La somme des nombres de la liste est :

$$1+9+9+5+0+3+6+12+0+5=50$$

La liste contient $10$ nombres. La fonction renvoie donc $\dfrac{50}{10}=5$ (affiché `5.0` en Python), et non $50$.
