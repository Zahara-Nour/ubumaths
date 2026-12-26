**Partie A**

1.
   1. On a $\lim\limits_{x\to-\infty}(0{,}5x-2)=-\infty$ et $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$. Par composition :

      $$\lim\limits_{x\to-\infty}\mathrm{e}^{0{,}5x-2}=0$$

      De plus $\lim\limits_{x\to-\infty}(1+x)=-\infty$. Par somme :

      $$\lim\limits_{x\to-\infty}f(x)=-\infty.$$
   2. Soit $x$ un réel non nul. On développe le membre de droite :

      $$\begin{array}{l}1+0{,}5x\left(2-\dfrac{\mathrm{e}^{0{,}5x}}{0{,}5x}\times\mathrm{e}^{-2}\right)\\
      \;\\
      =1+x-\mathrm{e}^{0{,}5x}\times\mathrm{e}^{-2}\\
      =1+x-\mathrm{e}^{0{,}5x-2}\\
      =f(x)\end{array}$$

      L'égalité est démontrée.

      **Limite en $+\infty$.** On a $\lim\limits_{x\to+\infty}0{,}5x=+\infty$ et, par croissances comparées, $\lim\limits_{X\to+\infty}\dfrac{\mathrm{e}^X}{X}=+\infty$. Par composition :

      $$\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{0{,}5x}}{0{,}5x}=+\infty$$

      Comme $\mathrm{e}^{-2}>0$, la parenthèse tend vers $-\infty$. Or $0{,}5x$ tend vers $+\infty$. Par produit, puis par somme :

      $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
2.
   1. La dérivée de $x\mapsto\mathrm{e}^{0{,}5x-2}$ est $x\mapsto0{,}5\,\mathrm{e}^{0{,}5x-2}$. Pour tout réel $x$ :

      $$f'(x)=1-0{,}5\,\mathrm{e}^{0{,}5x-2}.$$
   2. On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}f'(x)<0&\iff&0{,}5\,\mathrm{e}^{0{,}5x-2}>1\\
      &\iff&\mathrm{e}^{0{,}5x-2}>2\\
      &\iff&0{,}5x-2>\ln(2)\\
      &\iff&0{,}5x>2+\ln(2)\\
      &\iff&x>4+2\ln(2)\end{array}$$

      L'ensemble des solutions est bien $]4+2\ln(2)\,;\,+\infty[$.
3. De la même façon, $f'(x)=0$ équivaut à $x=4+2\ln(2)$. La dérivée est donc positive avant $4+2\ln(2)$ et négative après.

   Pour $x=4+2\ln(2)$, on a $0{,}5x-2=\ln(2)$, donc $\mathrm{e}^{0{,}5x-2}=2$ et :

   $$\begin{array}{rcl}f(4+2\ln(2))&=&1+4+2\ln(2)-2\\
   &=&3+2\ln(2)\end{array}$$

   On note $\alpha=4+2\ln(2)$. Alors $f(\alpha)=3+2\ln(2)$ et le tableau de variation est :

   ```variation
   variable: x
   domain: -inf, \alpha, +inf

   sign: f'(x)
     -inf,\alpha: +
     \alpha: z
     \alpha,+inf: -

   variation: f(x)
     -inf: -inf, bottom
     \alpha: 3+2\ln 2, top
     +inf: -inf, bottom
   ```
4. La fonction $f$ est dérivable, donc continue, sur $[-1\,;\,0]$. Elle y est strictement croissante, car $0<4+2\ln(2)$. De plus :

   $$f(-1)=-\mathrm{e}^{-2{,}5}<0$$

   et

   $$f(0)=1-\mathrm{e}^{-2}>0$$

   Le nombre $0$ est compris entre $f(-1)$ et $f(0)$. D'après le corollaire du théorème des valeurs intermédiaires (cas des fonctions strictement monotones), l'équation $f(x)=0$ admet une unique solution sur $[-1\,;\,0]$.

**Partie B**

1.
   1. On note $\mathcal{P}(n)$ l'encadrement $u_n\leqslant u_{n+1}\leqslant4.$
      - **Initialisation.** $u_0=0$ et $u_1=f(0)=1-\mathrm{e}^{-2}$. Comme $0<\mathrm{e}^{-2}<1,$ on a $0\leqslant u_1\leqslant1$, donc $u_0\leqslant u_1\leqslant4$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\leqslant u_{n+1}\leqslant4$. La fonction $f$ est croissante sur $]{-}\infty\,;\,4+2\ln(2)]$, donc sur $]{-}\infty\,;\,4]$. Elle conserve l'ordre :

        $$f(u_n)\leqslant f(u_{n+1})\leqslant f(4)$$

        Or $f(4)=1+4-\mathrm{e}^0=4$. Donc $u_{n+1}\leqslant u_{n+2}\leqslant4$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $u_n\leqslant u_{n+1}\leqslant4$.
   2. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $4$. D'après le théorème de convergence des suites monotones, elle converge.
2.
   1. On résout l'équation vérifiée par $\ell$ :

      $$\begin{array}{rcl}\ell=f(\ell)&\iff&\ell=1+\ell-\mathrm{e}^{0{,}5\ell-2}\\
      &\iff&\mathrm{e}^{0{,}5\ell-2}=1\\
      &\iff&0{,}5\ell-2=0\\
      &\iff&\ell=4\end{array}$$

      Donc $\ell=4$.
   2. La boucle calcule les termes de la suite tant que $u_n\leqslant a$. La valeur renvoyée est donc le plus petit entier $n$ tel que $u_n>a.$

      Pour $a=3{,}99$, la fonction renvoie $12$. On a donc $u_{11}\leqslant3{,}99$ et $u_{12}>3{,}99$.

      La suite est croissante et majorée par sa limite $4$. À partir du rang $12$, tous ses termes sont donc compris entre $3{,}99$ et $4$ : ils sont proches de la limite à moins de $0{,}01$ près.

      *Remarque :* la fonction `exp` vient du module `math`. Pour exécuter ce programme, on écrit d'abord `from math import exp`.
