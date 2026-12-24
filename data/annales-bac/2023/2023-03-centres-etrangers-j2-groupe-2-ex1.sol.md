**Partie A**

*Aucune justification n'était demandée. Voici comment lire chaque réponse.*

1. La tangente $\mathcal{T}$ passe par $A\left(0\,;\,\dfrac{1}{2}\right)$ et $B\left(1\,;\,\dfrac{5}{4}\right)$. Son ordonnée à l'origine est $\dfrac{1}{2}$. Son coefficient directeur est :

   $$\dfrac{\frac{5}{4}-\frac{1}{2}}{1-0}=\dfrac{3}{4}$$

   L'équation réduite de $\mathcal{T}$ est $y=\dfrac{3}{4}x+\dfrac{1}{2}$.
2. La fonction $f$ semble convexe sur $]{-}\infty\,;\,0]$ et concave sur $[0\,;\,+\infty[$.

**Partie B**

1. La fonction $f$ est de la forme $\dfrac{1}{v}$, avec $v(x)=1+\mathrm{e}^{-3x}$ et $v'(x)=-3\,\mathrm{e}^{-3x}$. Or $\left(\dfrac{1}{v}\right)'=-\dfrac{v'}{v^2}$, donc pour tout réel $x$ :

   $$f'(x)=\dfrac{3\,\mathrm{e}^{-3x}}{\left(1+\mathrm{e}^{-3x}\right)^2}.$$
2. Pour tout réel $x$, $3\,\mathrm{e}^{-3x}>0$ et $\left(1+\mathrm{e}^{-3x}\right)^2>0$. Donc $f'(x)>0$ : la fonction $f$ est strictement croissante sur $\mathbb{R}$.
3.
   1. Quand $x$ tend vers $+\infty$, $-3x$ tend vers $-\infty$. Par composition, $\lim\limits_{x\to+\infty}\mathrm{e}^{-3x}=0$. Le dénominateur tend donc vers $1$. Par quotient :

      $$\lim\limits_{x\to+\infty}f(x)=1.$$
   2. Quand $x$ tend vers $-\infty$, $-3x$ tend vers $+\infty$. Par composition, $\lim\limits_{x\to-\infty}\mathrm{e}^{-3x}=+\infty$. Le dénominateur tend donc vers $+\infty$. Par quotient :

      $$\lim\limits_{x\to-\infty}f(x)=0.$$
4. On résout l'équation. Les deux membres sont strictement positifs, on peut prendre les inverses :

   $$\begin{array}{rcl}f(x)=0{,}99&\iff&1+\mathrm{e}^{-3x}=\dfrac{100}{99}\\
   \;\\
   &\iff&\mathrm{e}^{-3x}=\dfrac{1}{99}\\
   \;\\
   &\iff&-3x=\ln\left(\dfrac{1}{99}\right)\\
   \;\\
   &\iff&-3x=-\ln(99)\end{array}$$

   La solution est $\alpha=\dfrac{\ln(99)}{3}$, soit environ $1{,}53$.

**Partie C**

1. La tangente au point d'abscisse $0$ a pour équation $y=f'(0)\,x+f(0)$. Comme $\mathrm{e}^0=1$ :

   $$f(0)=\dfrac{1}{1+1}=\dfrac{1}{2}$$

   et

   $$f'(0)=\dfrac{3}{(1+1)^2}=\dfrac{3}{4}$$

   Une équation de $\mathcal{T}$ est $y=\dfrac{3}{4}x+\dfrac{1}{2}$, comme lu sur le graphique.
2. Pour tout réel $x$, $9\,\mathrm{e}^{-3x}>0$ et $\left(1+\mathrm{e}^{-3x}\right)^3>0$. Donc $f''(x)$ a le signe de $\mathrm{e}^{-3x}-1$. Comme la fonction exponentielle est strictement croissante :

   $$\begin{array}{rcl}\mathrm{e}^{-3x}-1>0&\iff&\mathrm{e}^{-3x}>\mathrm{e}^{0}\\
   &\iff&-3x>0\\
   &\iff&x<0\end{array}$$

   De même, $\mathrm{e}^{-3x}-1=0$ équivaut à $x=0$.

   ```variation
   variable: x
   domain: -inf, 0, +inf

   sign: f''(x)
     -inf,0: +
     0: z
     0,+inf: -
   ```
3.
   1. La fonction $f$ est convexe là où sa dérivée seconde est positive : $f$ est convexe sur $]{-}\infty\,;\,0]$.
   2. La dérivée seconde $f''$ s'annule en $0$ en changeant de signe, et $f(0)=\dfrac{1}{2}$. Le point $A$ est donc un point d'inflexion de la courbe $\mathcal{C}_f$.
   3. **Sur $]{-}\infty\,;\,0]$**, $f$ est convexe : sa courbe est au-dessus de ses tangentes. Donc $\mathcal{C}_f$ est au-dessus de $\mathcal{T}$.

      **Sur $[0\,;\,+\infty[$**, $f''$ est négative, donc $f$ est concave : sa courbe est en dessous de ses tangentes. Donc $\mathcal{C}_f$ est en dessous de $\mathcal{T}$.

      Au point $A$, la courbe $\mathcal{C}_f$ traverse sa tangente $\mathcal{T}$.
