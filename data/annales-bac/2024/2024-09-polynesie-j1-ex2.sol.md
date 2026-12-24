1. **Affirmation A : vraie.**

   **Variations.** La fonction $f$ est dérivable sur $\mathbb{R}$ comme somme de fonctions dérivables. Pour tout réel $x$, $f'(x)=\mathrm{e}^x+1$. Comme $\mathrm{e}^x>0$, on a $f'(x)>0$ : $f$ est strictement croissante sur $\mathbb{R}$.

   **Limite en $-\infty$.** On a $\lim\limits_{x\to-\infty}\mathrm{e}^x=0$ et $\lim\limits_{x\to-\infty}x=-\infty$. Par somme, $\lim\limits_{x\to-\infty}f(x)=-\infty$.

   **Limite en $+\infty$.** On a $\lim\limits_{x\to+\infty}\mathrm{e}^x=+\infty$ et $\lim\limits_{x\to+\infty}x=+\infty$. Par somme, $\lim\limits_{x\to+\infty}f(x)=+\infty$.

   Le tableau de variations est donc correct.

   **Affirmation B : fausse.**

   La fonction $f$ est continue (car dérivable) et strictement croissante sur $\mathbb{R}$. Ses limites sont $-\infty$ en $-\infty$ et $+\infty$ en $+\infty$, et $-2$ est compris entre ces limites. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=-2$ admet une **unique** solution dans $\mathbb{R}$, et non deux.
2. **Affirmation C : vraie.**

   Pour tout réel $x>0$, on sépare le quotient en trois :

   $$\dfrac{\ln(x)-x^2+2}{3x^2}=\dfrac{\ln(x)}{3x^2}-\dfrac{1}{3}+\dfrac{2}{3x^2}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x^2}=0$, donc le premier terme tend vers $0$. De plus, $\lim\limits_{x\to+\infty}\dfrac{2}{3x^2}=0$. Par somme, la limite cherchée est bien $-\dfrac{1}{3}$.
3. **Affirmation D : fausse.**

   Soit $K$ une primitive de $k$ sur $\mathbb{R}$. Par définition, $K'(x)=k(x)$ pour tout réel $x$.

   Or $\mathrm{e}^{-x^2+1}>0$, donc $k(x)>1>0$. La dérivée de $K$ est strictement positive : $K$ est strictement croissante sur $\mathbb{R}$. Aucune primitive de $k$ n'est donc décroissante.
4. **Affirmation E : vraie.**

   La fonction $g$ est dérivable sur $\mathbb{R}$. Pour tout réel $x$ :

   $$g'(x)=4\times\left(-\dfrac{1}{3}\right)\mathrm{e}^{-\frac{1}{3}x}=-\dfrac{4}{3}\,\mathrm{e}^{-\frac{1}{3}x}$$

   On remplace dans le membre de gauche de $(E)$ :

   $$\begin{array}{rcl}3g'(x)+g(x)&=&-4\,\mathrm{e}^{-\frac{1}{3}x}+4\,\mathrm{e}^{-\frac{1}{3}x}+1\\
   &=&1\end{array}$$

   Donc $g$ est solution de $(E)$. De plus, $g(0)=4\,\mathrm{e}^0+1=5$.
5. **Affirmation F : vraie.**

   On pose, pour tout $x\in[0\,;\,1]$ :

   $$\begin{array}{ll}u(x)=x&v'(x)=\mathrm{e}^{-x}\\
   u'(x)=1&v(x)=-\mathrm{e}^{-x}\end{array}$$

   Les fonctions $u$ et $v$ sont dérivables, et leurs dérivées sont continues sur $[0\,;\,1]$. Par intégration par parties :

   $$\begin{array}{rcl}\displaystyle\int_0^1x\,\mathrm{e}^{-x}\,\mathrm{d}x&=&\Big[{-}x\,\mathrm{e}^{-x}\Big]_0^1\,+\displaystyle\int_0^1\mathrm{e}^{-x}\,\mathrm{d}x\\
   &&\;\\
   &=&-\mathrm{e}^{-1}+\,\Big[{-}\mathrm{e}^{-x}\Big]_0^1\\
   &=&-\mathrm{e}^{-1}-\mathrm{e}^{-1}+1\\
   &=&1-2\,\mathrm{e}^{-1}.\end{array}$$
