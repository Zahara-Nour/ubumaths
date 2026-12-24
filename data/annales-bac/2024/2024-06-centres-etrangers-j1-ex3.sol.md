1. Soit $y$ une fonction constante sur $\mathbb{R}$ : pour tout réel $x$, $y(x)=k$, où $k$ est un réel. Alors $y'(x)=0$ pour tout réel $x$. La fonction $y$ est solution de $(E_0)$ si et seulement si $y'(x)=y(x)$ pour tout $x$, c'est-à-dire $0=k$.

   L'unique fonction constante solution de $(E_0)$ est donc la fonction nulle.
2. L'équation $(E_0)$ est de la forme $y'=ay$ avec $a=1$. Ses solutions sont les fonctions définies sur $\mathbb{R}$ par $x\mapsto C\,\mathrm{e}^{x}$, où $C$ est un réel.
3. Pour tout réel $x$, $h'(x)=-2\sin(x)+\cos(x)$. D'autre part :

   $$\begin{array}{cl}&h(x)-\cos(x)-3\sin(x)\\
   =&2\cos(x)+\sin(x)-\cos(x)-3\sin(x)\\
   =&\cos(x)-2\sin(x)\end{array}$$

   Donc $h'(x)=h(x)-\cos(x)-3\sin(x)$ pour tout réel $x$ : $h$ est solution de $(E)$.
4. Les fonctions $f$ et $h$ sont dérivables sur $\mathbb{R}$, donc $f-h$ l'est aussi, et $(f-h)'=f'-h'$.

   La fonction $f-h$ est solution de $(E_0)$ si et seulement si, pour tout réel $x$ :

   $$f'(x)-h'(x)=f(x)-h(x)$$

   c'est-à-dire :

   $$f'(x)=f(x)+h'(x)-h(x)$$

   Or $h$ est solution de $(E)$, donc $h'(x)-h(x)=-\cos(x)-3\sin(x)$. L'égalité précédente équivaut donc à :

   $$f'(x)=f(x)-\cos(x)-3\sin(x)$$

   c'est-à-dire à « $f$ est solution de $(E)$ ». Les deux affirmations sont bien équivalentes.
5. D'après les questions 2 et 4, $f$ est solution de $(E)$ si et seulement s'il existe un réel $C$ tel que, pour tout réel $x$, $f(x)-h(x)=C\,\mathrm{e}^{x}$.

   Les solutions de $(E)$ sont donc les fonctions définies sur $\mathbb{R}$ par :

   $$x\mapsto C\,\mathrm{e}^{x}+2\cos(x)+\sin(x),\ C\in\mathbb{R}.$$
6. La fonction $g$ est solution de $(E)$, donc $g(x)=C\,\mathrm{e}^{x}+2\cos(x)+\sin(x)$ avec $C$ réel. Or :

   $$g(0)=C\,\mathrm{e}^{0}+2\cos(0)+\sin(0)=C+2$$

   La condition $g(0)=0$ équivaut à $C=-2$. L'unique solution cherchée est la fonction $g$ définie sur $\mathbb{R}$ par :

   $$g(x)=-2\,\mathrm{e}^{x}+2\cos(x)+\sin(x).$$
7. La fonction à intégrer est continue sur $\left[0\,;\,\dfrac{\pi}{2}\right]$. On en cherche une primitive terme à terme : une primitive de $\exp$ est $\exp$, une primitive de $\sin$ est $-\cos$, une primitive de $\cos$ est $\sin$. La fonction $G$ définie par

   $$G(x)=-2\,\mathrm{e}^{x}-\cos(x)+2\sin(x)$$

   est donc une primitive de la fonction à intégrer. On note $I$ l'intégrale cherchée : $I=G\left(\dfrac{\pi}{2}\right)-G(0)$.

   Comme $\cos\left(\dfrac{\pi}{2}\right)=0$ et $\sin\left(\dfrac{\pi}{2}\right)=1$, on a $G\left(\dfrac{\pi}{2}\right)=-2\,\mathrm{e}^{\frac{\pi}{2}}+2$.

   Comme $\cos(0)=1$ et $\sin(0)=0$, on a $G(0)=-2-1=-3$.

   On obtient $I=-2\,\mathrm{e}^{\frac{\pi}{2}}+2-(-3)$, donc :

   $$I=5-2\,\mathrm{e}^{\frac{\pi}{2}}.$$
