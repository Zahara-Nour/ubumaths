**Partie A**

1. Avec $u_0=2$ :

   $$u_1=\ln\left(3\times2^2+1\right)=\ln(13)\approx2{,}565.$$
2. Les points montent quand $n$ augmente : la suite $(u_n)$ semble croissante.

   Ils se stabilisent à une hauteur un peu inférieure à $4$ : la suite $(u_n)$ semble converger vers un nombre proche de $3{,}8$.
3. On note $\mathcal{P}(n)$ la propriété : $2\leqslant u_n\leqslant u_{n+1}\leqslant4$.
   - **Initialisation.** $u_0=2$ et $u_1=\ln(13)\approx2{,}565.$ On a bien $2\leqslant u_0\leqslant u_1\leqslant4$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $2\leqslant u_n\leqslant u_{n+1}\leqslant4$. La fonction $f$ est croissante sur $[0\,;\,+\infty[$, donc :

     $$f(2)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(4)$$

     Or $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$. De plus, $f(2)=\ln(13)\approx2{,}565$ et $f(4)=\ln(49)\approx3{,}892$. Donc :

     $$2\leqslant f(2)\leqslant u_{n+1}\leqslant u_{n+2}\leqslant f(4)\leqslant4$$

     La propriété $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $2\leqslant u_n\leqslant u_{n+1}\leqslant4$.
4. D'après la question 3, pour tout entier naturel $n$, $u_n\leqslant u_{n+1}$ et $u_n\leqslant4$. La suite $(u_n)$ est croissante et majorée par $4$ : elle est convergente.

**Partie B**

1. La fonction $x\mapsto\ln\left(3x^2+1\right)$ est de la forme $\ln(u)$, avec $u(x)=3x^2+1>0$ et $u'(x)=6x$. Sa dérivée est $\dfrac{u'}{u}$. Donc, pour tout réel $x\geqslant0$ :

   $$g'(x)=\dfrac{6x}{3x^2+1}-1=\dfrac{6x-\left(3x^2+1\right)}{3x^2+1}$$

   c'est-à-dire :

   $$g'(x)=\dfrac{-3x^2+6x-1}{3x^2+1}.$$
2. Le dénominateur $3x^2+1$ est strictement positif, donc $g'(x)$ a le signe de $-3x^2+6x-1$. On écrit :

   $$-3x^2+6x-1=-3x(x-2)-1$$

   Si $x\in[2\,;\,4]$, alors $x>0$ et $x-2\geqslant0$, donc $-3x(x-2)\leqslant0$. On en déduit que $-3x^2+6x-1\leqslant-1$.

   Ainsi, $g'(x)<0$ pour tout $x\in[2\,;\,4]$ : la fonction $g$ est strictement décroissante sur $[2\,;\,4]$.
3. La fonction $g$ est dérivable sur $[2\,;\,4]$, donc continue sur cet intervalle. Elle y est strictement décroissante. De plus :

   $$\begin{array}{rcl}g(2)&=&\ln(13)-2\approx0{,}565\\
   g(4)&=&\ln(49)-4\approx-0{,}108\end{array}$$

   Le nombre $0$ est compris entre $g(4)$ et $g(2).$ D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ sur $[2\,;\,4]$.

   À la calculatrice, $g(3{,}78)\approx0{,}001$ et $g(3{,}79)\approx-0{,}004$, donc $3{,}78<\alpha<3{,}79$. Une valeur approchée de $\alpha$ à $10^{-2}$ près est $3{,}78.$
4. Pour tout entier naturel $n$, $u_{n+1}=f(u_n)$. La suite $(u_n)$ converge vers $\ell$, et $2\leqslant u_n\leqslant4$ donne, par passage à la limite, $2\leqslant\ell\leqslant4$.

   La fonction $f$ est continue sur $[0\,;\,+\infty[$, donc en $\ell$. La suite $(f(u_n))$ converge donc vers $f(\ell)$. Or $f(u_n)=u_{n+1}$, et la suite $(u_{n+1})$ converge vers $\ell$. Par unicité de la limite :

   $$f(\ell)=\ell$$

   Cela s'écrit $\ln\left(3\ell^2+1\right)-\ell=0$, c'est-à-dire $g(\ell)=0$.

   Le nombre $\ell$ est donc une solution de l'équation $g(x)=0$ sur $[2\,;\,4]$. Or $\alpha$ est la seule solution sur cet intervalle. Donc $\ell=\alpha$, et $\ell\approx3{,}78$.
