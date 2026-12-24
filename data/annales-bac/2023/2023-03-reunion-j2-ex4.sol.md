*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : $2$.**

   On dérive un produit. Pour tout réel $x$ :

   $$f'(x)=2\,\mathrm{e}^{x}+2x\,\mathrm{e}^{x}=2(x+1)\,\mathrm{e}^{x}$$

   Comme $\mathrm{e}^{x}>0$, $f'(x)$ a le signe de $x+1$ : $f$ est strictement décroissante sur $]{-}\infty\,;\,-1]$ et strictement croissante sur $[-1\,;\,+\infty[$.

   Son minimum est $f(-1)=-\dfrac{2}{\mathrm{e}}\approx-0{,}736$, plus petit que $-0{,}73$.

   De plus, $\lim\limits_{x\to-\infty}f(x)=0$ par croissances comparées, et $\lim\limits_{x\to+\infty}f(x)=+\infty$. Ces deux limites sont plus grandes que $-0{,}73$.

   La fonction $f$ est continue. D'après le corollaire du théorème des valeurs intermédiaires, l'équation a exactement une solution sur chacun des deux intervalles, donc deux solutions sur $\mathbb{R}$.

   *Attention :* les nombres $-\dfrac{2}{\mathrm{e}}$ et $-\dfrac{73}{100}$ sont très proches. Un graphique lu trop vite peut faire croire à une seule solution.
2. **Réponse a) : $-\infty$.**

   On a $\lim\limits_{x\to-\infty}(x+1)=-\infty$. De plus, $\lim\limits_{x\to-\infty}\mathrm{e}^{x}=0$ avec $\mathrm{e}^{x}>0$. Par quotient, $\lim\limits_{x\to-\infty}g(x)=-\infty$.
3. **Réponse b) : $\mathcal{C}_h$ possède un point d'inflexion en $x=3$.**

   On dérive deux fois. Pour tout réel $x$ :

   $$\begin{array}{rcl}h'(x)&=&4\,\mathrm{e}^{2x}+(4x-16)\times2\,\mathrm{e}^{2x}\\
   &=&(8x-28)\,\mathrm{e}^{2x}\end{array}$$

   puis

   $$\begin{array}{rcl}h''(x)&=&8\,\mathrm{e}^{2x}+(8x-28)\times2\,\mathrm{e}^{2x}\\
   &=&(16x-48)\,\mathrm{e}^{2x}\\
   &=&16(x-3)\,\mathrm{e}^{2x}\end{array}$$

   Comme $\mathrm{e}^{2x}>0$, $h''(x)$ a le signe de $x-3$ : $h''$ s'annule en changeant de signe en $3$, et seulement en $3$.

   *Attention :* $3{,}5$ est la valeur qui annule $h'$, et non $h''$.
4. **Réponse b) : $y=\left(\dfrac{3-\mathrm{e}}{\mathrm{e}}\right)x$.**

   Pour tout réel $x>0$, $k'(x)=\dfrac{3}{x}-1$. Donc :

   $$k'(\mathrm{e})=\dfrac{3}{\mathrm{e}}-1=\dfrac{3-\mathrm{e}}{\mathrm{e}}$$

   Comme $\ln(\mathrm{e})=1$, on a aussi $k(\mathrm{e})=3-\mathrm{e}$. La tangente a pour équation :

   $$\begin{array}{rcl}y&=&k'(\mathrm{e})(x-\mathrm{e})+k(\mathrm{e})\\
   &=&\dfrac{3-\mathrm{e}}{\mathrm{e}}\,x-(3-\mathrm{e})+(3-\mathrm{e})\\
   \;\\
   &=&\dfrac{3-\mathrm{e}}{\mathrm{e}}\,x\end{array}$$
5. **Réponse c) : $2$.**

   On pose $X=\ln(x)$. L'équation devient $X^2+10X+21=0$. Son discriminant est $\Delta=10^2-4\times21=16$. Ses solutions sont :

   $$X_1=\dfrac{-10-4}{2}=-7$$

   et

   $$X_2=\dfrac{-10+4}{2}=-3$$

   L'équation $\ln(x)=-7$ a une seule solution, $\mathrm{e}^{-7}$, et l'équation $\ln(x)=-3$ a une seule solution, $\mathrm{e}^{-3}$. Ces deux nombres sont strictement positifs et distincts : l'équation de départ a deux solutions.
