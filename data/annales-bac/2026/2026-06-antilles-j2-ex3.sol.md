1.
   1. **Affirmation 1 : fausse.**

      L'équation $(E_1)$ s'écrit $y'=-2y$. Ses solutions sont les fonctions $x\mapsto C\,\mathrm{e}^{-2x}$, où $C$ est un réel. Or $f(0)=C\,\mathrm{e}^0=C$ et $f(0)=1$, donc $C=1$ et $f(x)=\mathrm{e}^{-2x}$.

      On calcule l'image de $\ln2$ :

      $$f(\ln2)=\mathrm{e}^{-2\ln2}=\dfrac{1}{\left(\mathrm{e}^{\ln2}\right)^2}=\dfrac{1}{4}$$

      Comme $\dfrac{1}{4}\neq\dfrac{1}{2}$, la courbe de $f$ ne passe pas par le point $A$.
   2. **Affirmation 2 : fausse.**

      La fonction $f$ est deux fois dérivable sur $\left[\tfrac{\pi}{2}\,;\,\pi\right]$. Pour tout $x$ de cet intervalle, $f'(x)=1+\sin(x)$ et $f''(x)=\cos(x)$.

      Sur $\left[\tfrac{\pi}{2}\,;\,\pi\right]$, on a $\cos(x)\leqslant0$, donc $f''(x)\leqslant0$ : la fonction $f$ est concave. Sa courbe est donc en dessous de ses tangentes sur cet intervalle.

      Elle n'est pas au-dessus : par exemple, la tangente au point d'abscisse $\dfrac{\pi}{2}$ a pour équation $y=2x-\dfrac{\pi}{2}$. Pour $x=\pi$, elle a pour ordonnée $\dfrac{3\pi}{2}\approx4{,}71$, alors que $f(\pi)=\pi+1\approx4{,}14$.
   3. **Affirmation 3 : vraie.**

      Pour tout réel $x$, $-1\leqslant\sin(x)\leqslant1$. On divise par $x$, qui est strictement positif, puis on ajoute $1$ :

      $$1-\dfrac{1}{x}\leqslant f(x)\leqslant1+\dfrac{1}{x}$$

      Or $\lim\limits_{x\to+\infty}\dfrac{1}{x}=0$, donc les deux membres extrêmes tendent vers $1$ en $+\infty$. D'après le théorème des gendarmes :

      $$\lim\limits_{x\to+\infty}f(x)=1.$$

      La droite d'équation $y=1$ est donc une asymptote horizontale de la courbe de $f$ en $+\infty$.
2. **Affirmation 4 : vraie.**

   La fonction $f$ est dérivable sur $\mathbb{R}$ et, pour tout réel $x$, $f'(x)=2-3\,\mathrm{e}^{3x}$. On calcule :

   $$\begin{array}{rcl}f'(x)-3f(x)&=&2-3\,\mathrm{e}^{3x}-3\left(2x-\mathrm{e}^{3x}\right)\\
   &=&2-3\,\mathrm{e}^{3x}-6x+3\,\mathrm{e}^{3x}\\
   &=&2-6x\end{array}$$

   La fonction $f$ est donc une solution de l'équation $(E_2)$.
