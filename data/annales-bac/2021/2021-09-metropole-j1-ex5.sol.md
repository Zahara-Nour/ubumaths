**Partie I**

1. Pour tout $x>0$, on écrit $\dfrac{\ln(x)}{x}=\ln(x)\times\dfrac{1}{x}$.

   Quand $x$ tend vers $0$ par valeurs positives, $\ln(x)$ tend vers $-\infty$ et $\dfrac{1}{x}$ tend vers $+\infty$. Par produit, $\dfrac{\ln(x)}{x}$ tend vers $-\infty$. Par somme :

   $$\lim\limits_{x\to0}h(x)=-\infty.$$
2. Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}h(x)=1.$$
3. La fonction $h$ est dérivable sur $]0\,;\,+\infty[$ comme somme et quotient de fonctions dérivables. On dérive le quotient $\dfrac{u}{v}$ avec $u(x)=\ln(x)$ et $v(x)=x$. Pour tout $x>0$ :

   $$h'(x)=\dfrac{\tfrac{1}{x}\times x-\ln(x)\times1}{x^2}=\dfrac{1-\ln(x)}{x^2}.$$
4. Comme $x^2>0$, $h'(x)$ a le signe de $1-\ln(x).$ Or, la fonction $\ln$ étant strictement croissante :

   $$1-\ln(x)>0\iff\ln(x)<1\iff x<\mathrm{e}$$

   De plus, $h'(\mathrm{e})=0$ et $h(\mathrm{e})=1+\dfrac{\ln(\mathrm{e})}{\mathrm{e}}=1+\dfrac{1}{\mathrm{e}}$, soit environ $1{,}37$.

   ```variation
   variable: x
   domain: 0, \mathrm{e}, +inf

   sign: h'(x)
     0: ||
     0,\mathrm{e}: +
     \mathrm{e}: z
     \mathrm{e},+inf: -

   variation: h(x)
     0: ||, right, -inf, bottom
     \mathrm{e}: h(\mathrm{e}), top
     +inf: 1, bottom
   ```
5. On étudie l'équation sur deux intervalles.

   **Sur $]0\,;\,\mathrm{e}]$.** La fonction $h$ est dérivable, donc continue, et strictement croissante. De plus, $\lim\limits_{x\to0}h(x)=-\infty$ et $h(\mathrm{e})=1+\dfrac{1}{\mathrm{e}}$, qui est strictement positif. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $h(x)=0$ a une unique solution $\alpha$ dans cet intervalle.

   **Sur $[\mathrm{e}\,;\,+\infty[$.** La fonction $h$ est décroissante et a pour limite $1$ en $+\infty$. Donc $h(x)\geqslant1$ : l'équation $h(x)=0$ n'a pas de solution.

   L'équation $h(x)=0$ admet donc une unique solution $\alpha$ dans $]0\,;\,+\infty[$.

   **Encadrement.** À la calculatrice, $h(0{,}5)\approx-0{,}39$ et $h(0{,}6)\approx0{,}15$. Ainsi $h(0{,}5)<h(\alpha)<h(0{,}6)$. Les nombres $0{,}5$, $\alpha$ et $0{,}6$ sont dans $]0\,;\,\mathrm{e}]$, où $h$ est strictement croissante. Donc :

   $$0{,}5<\alpha<0{,}6.$$

**Partie II**

1. Le coefficient directeur de $D_a$ est $g'(a)$. Or $g(x)=\ln(x)$, donc $g'(x)=\dfrac{1}{x}$ pour tout $x>0.$ Le coefficient directeur de $D_a$ est bien $\dfrac{1}{a}$.
2. Le coefficient directeur de $T_a$ est $f'(a)$. On dérive $f$, qui contient un produit. Pour tout $x>0$ :

   $$f'(x)=1\times\ln(x)+x\times\dfrac{1}{x}-1=\ln(x)$$

   Le coefficient directeur de $T_a$ est bien $\ln(a).$
3. Le repère est orthonormé. Les droites $T_a$ et $D_a$ sont donc perpendiculaires si et seulement si le produit de leurs coefficients directeurs vaut $-1$ :

   $$\begin{array}{rcl}\ln(a)\times\dfrac{1}{a}=-1&\iff&1+\dfrac{\ln(a)}{a}=0\\
   &\iff&h(a)=0\end{array}$$

   D'après la partie I, l'équation $h(a)=0$ a une unique solution dans $]0\,;\,+\infty[$ : le nombre $\alpha.$

   Il existe donc une unique valeur de $a$ pour laquelle $T_a$ et $D_a$ sont perpendiculaires : c'est $a=\alpha$, compris entre $0{,}5$ et $0{,}6$.
