1. **Affirmation 1 : vraie.**

   Soit $x$ un réel. On met le membre de gauche au même dénominateur :

   $$\begin{array}{rcl}1-\dfrac{1-\mathrm{e}^{x}}{1+\mathrm{e}^{x}}&=&\dfrac{1+\mathrm{e}^{x}-(1-\mathrm{e}^{x})}{1+\mathrm{e}^{x}}\\
   \;\\
   &=&\dfrac{2\,\mathrm{e}^{x}}{1+\mathrm{e}^{x}}\end{array}$$

   On multiplie ensuite le numérateur et le dénominateur par $\mathrm{e}^{-x}$, qui n'est pas nul. Comme $\mathrm{e}^{x}\times\mathrm{e}^{-x}=1$ :

   $$\dfrac{2\,\mathrm{e}^{x}}{1+\mathrm{e}^{x}}=\dfrac{2}{\mathrm{e}^{-x}+1}$$

   C'est bien le membre de droite.
2. **Affirmation 2 : vraie.**

   Pour tout réel $x$, $\mathrm{e}^{x}+1>0$. On peut donc écrire :

   $$\begin{array}{rcl}g(x)=\tfrac{1}{2}&\iff&2\,\mathrm{e}^{x}=\mathrm{e}^{x}+1\\
   &\iff&\mathrm{e}^{x}=1\\
   &\iff&x=0\end{array}$$

   L'équation admet une unique solution, qui est $0$.
3. **Affirmation 3 : vraie.**

   L'axe des abscisses est tangent à $\mathcal{C}$ au point d'abscisse $a$ lorsque $f(a)=0$ (le point est sur l'axe) et $f'(a)=0$ (la tangente est horizontale).

   Comme $\mathrm{e}^{-x}$ n'est jamais nul, $f(x)=0$ équivaut à $x^2=0$, c'est-à-dire à $x=0$. Le seul point possible est donc l'origine du repère.

   La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

   $$f'(x)=2x\,\mathrm{e}^{-x}-x^2\,\mathrm{e}^{-x}$$

   On a $f'(0)=0$ : la tangente à $\mathcal{C}$ à l'origine est horizontale, c'est l'axe des abscisses. Il est donc tangent à $\mathcal{C}$ en un seul point, l'origine.
4. **Affirmation 4 : fausse.**

   La fonction $h$ est deux fois dérivable sur $\mathbb{R}$. Pour tout réel $x$ :

   $$\begin{array}{rcl}h'(x)&=&\mathrm{e}^{x}\left(1-x^2\right)+\mathrm{e}^{x}\times(-2x)\\
   &=&\mathrm{e}^{x}\left(1-2x-x^2\right)\end{array}$$

   puis

   $$\begin{array}{rcl}h''(x)&=&\mathrm{e}^{x}\left(1-2x-x^2\right)\\
   &&+\;\mathrm{e}^{x}(-2-2x)\\
   &=&\mathrm{e}^{x}\left(-x^2-4x-1\right)\end{array}$$

   Comme $\mathrm{e}^{x}>0$, $h''(x)$ a le signe du trinôme $-x^2-4x-1$. Son discriminant est $\Delta=(-4)^2-4\times(-1)\times(-1)=12$. Il est strictement positif : le trinôme a deux racines distinctes et change de signe en chacune d'elles.

   La dérivée seconde $h''$ s'annule donc deux fois en changeant de signe : la courbe de $h$ admet deux points d'inflexion.
5. **Affirmation 5 : fausse.**

   Pour $x>0$, on divise le numérateur et le dénominateur par $\mathrm{e}^{x}$ :

   $$\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{x}+x}=\dfrac{1}{1+x\,\mathrm{e}^{-x}}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. Par somme, puis par quotient :

   $$\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{x}+x}=\dfrac{1}{1+0}=1.$$

   La limite est $1$, et non $0$.
6. **Affirmation 6 : vraie.**

   Soit $x$ un réel. On étudie le signe de la différence. Comme $\mathrm{e}^{2x}=\left(\mathrm{e}^{x}\right)^2$, on reconnaît une identité remarquable :

   $$1+\mathrm{e}^{2x}-2\,\mathrm{e}^{x}=\left(1-\mathrm{e}^{x}\right)^2$$

   Un carré est positif ou nul, donc $1+\mathrm{e}^{2x}-2\,\mathrm{e}^{x}\geqslant0$, c'est-à-dire :

   $$1+\mathrm{e}^{2x}\geqslant2\,\mathrm{e}^{x}.$$
