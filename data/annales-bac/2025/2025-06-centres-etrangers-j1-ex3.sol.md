**Partie A**

1. Quand $x$ tend vers $-1$ par valeurs supérieures, $x+1$ tend vers $0$ par valeurs positives. Or $\lim\limits_{X\to0^+}\ln X=-\infty$, donc par composition :

   $$\lim\limits_{x\to-1^+}4\ln(x+1)=-\infty$$

   D'autre part, $\dfrac{x^2}{25}$ tend vers $\dfrac{1}{25}$. Par somme :

   $$\lim\limits_{x\to-1^+}f(x)=-\infty.$$
2. La dérivée de $x\mapsto\ln(x+1)$ est $x\mapsto\dfrac{1}{x+1}$. Pour tout $x>-1$ :

   $$f'(x)=\dfrac{4}{x+1}-\dfrac{2x}{25}$$

   On réduit au même dénominateur :

   $$f'(x)=\dfrac{4\times25-2x(x+1)}{25(x+1)}$$

   Donc :

   $$f'(x)=\dfrac{100-2x-2x^2}{25(x+1)}.$$
3. Pour $x>-1$, on a $25(x+1)>0$. Donc $f'(x)$ a le signe du trinôme $-2x^2-2x+100$.

   Son discriminant est $\Delta=(-2)^2-4\times(-2)\times100=804$. Comme $\sqrt{804}=2\sqrt{201}$, ses racines sont :

   $$x_1=\dfrac{-1-\sqrt{201}}{2}\quad\text{et}\quad x_2=\dfrac{-1+\sqrt{201}}{2}$$

   À la calculatrice, $x_1\approx-7{,}59$ et $x_2\approx6{,}59$. Seule $x_2$ appartient à $]-1\,;\,+\infty[$.

   Le coefficient de $x^2$ est négatif : le trinôme est positif entre ses racines, négatif à l'extérieur.

   ```variation
   variable: x
   domain: ]-1, x_2, +inf

   sign: f'(x)
     -1: ||
     -1,x_2: +
     x_2: z
     x_2,+inf: -

   variation: f(x)
     -1: ||, right, -inf, bottom
     x_2: f(x_2), top
     +inf: \,, bottom
   ```

   La fonction $f$ est strictement croissante sur $]-1\,;\,x_2]$ et strictement décroissante sur $[x_2\,;\,+\infty[$. La limite en $+\infty$ n'est pas demandée.

   Or $x_2>6{,}5$, donc l'intervalle $[2\,;\,6{,}5]$ est inclus dans $]-1\,;\,x_2]$ : $f$ est strictement croissante sur $[2\,;\,6{,}5]$.
4. On étudie l'équation sur chacun des deux intervalles du tableau.
   - **Sur $[2\,;\,m]$.** La fonction $h$ est croissante, donc $h(x)\geqslant h(2)$. Or $h(2)=4\ln3-\dfrac{4}{25}-2\approx2{,}23$. Donc $h(x)>0$ : l'équation $h(x)=0$ n'a pas de solution sur cet intervalle.
   - **Sur $[m\,;\,6{,}5]$.** La fonction $h$ est dérivable, donc continue, et strictement décroissante. De plus, $h(m)\approx2{,}265$ est positif et $h(6{,}5)\approx-0{,}13$ est négatif. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $h(x)=0$ a une unique solution sur cet intervalle.

   Donc l'équation $h(x)=0$ admet une unique solution $\alpha$ sur $[2\,;\,6{,}5]$.
5.
   1. Avec $n=2$, le pas est $p=0{,}01$. Le script part de $x=6$ et avance de $0{,}01$ tant que $h(x)>0$. À la calculatrice :
      - $h(6{,}36)\approx0{,}006$, qui est positif : la boucle continue ;
      - $h(6{,}37)\approx-0{,}003$, qui est négatif : la boucle s'arrête.

      La commande `bornes(2)` renvoie donc, en arrondissant au centième, les valeurs $6{,}36$ et $6{,}37$.
   2. La fonction $h$ change de signe entre ces deux valeurs. Elles encadrent donc la solution $\alpha$ de l'équation $h(x)=0$, avec une amplitude de $0{,}01$ :

      $$6{,}36<\alpha<6{,}37.$$

**Partie B**

1. On note $\mathcal{P}(n)$ la propriété : $2\leqslant u_n\leqslant u_{n+1}\leqslant6{,}5$.
   - **Initialisation.** $u_0=2$ et $u_1=f(2)=4\ln3-\dfrac{4}{25}\approx4{,}23$. On a bien $2\leqslant u_0\leqslant u_1\leqslant6{,}5$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie :

     $$2\leqslant u_n\leqslant u_{n+1}\leqslant6{,}5$$

     La fonction $f$ est croissante sur $[2\,;\,6{,}5]$ d'après la partie A. Elle conserve donc l'ordre :

     $$f(2)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(6{,}5)$$

     Or $f(2)\approx4{,}23$ et $f(6{,}5)\approx6{,}37$, donc $f(2)\geqslant2$ et $f(6{,}5)\leqslant6{,}5$. Comme $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$ :

     $$2\leqslant u_{n+1}\leqslant u_{n+2}\leqslant6{,}5$$

     $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $2\leqslant u_n\leqslant u_{n+1}\leqslant6{,}5$.
2. D'après la question précédente, la suite $(u_n)$ est croissante, car $u_n\leqslant u_{n+1}$, et majorée par $6{,}5$. D'après le théorème de convergence des suites monotones, elle converge vers une limite $\ell$.
3. Pour tout $n$, $2\leqslant u_n\leqslant6{,}5$, donc par passage à la limite $2\leqslant\ell\leqslant6{,}5$.

   La fonction $f$ est dérivable, donc continue, sur $[2\,;\,6{,}5]$. Comme $u_{n+1}=f(u_n)$ et que $(u_n)$ converge vers $\ell$, la limite vérifie $\ell=f(\ell)$. On en déduit :

   $$h(\ell)=f(\ell)-\ell=0$$

   Or $\alpha$ est l'unique solution de l'équation $h(x)=0$ sur $[2\,;\,6{,}5]$. Donc $\ell=\alpha$.
