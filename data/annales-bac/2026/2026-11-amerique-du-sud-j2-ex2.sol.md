**Partie A**

1.
   1. $v_0=\mathrm{e}^{u_0}=\mathrm{e}^0=1$.
   2. Soit $n$ un entier naturel. On utilise la relation $\mathrm{e}^{\ln(x)}=x$, vraie pour tout $x>0$ :

      $$\begin{array}{rcl}v_{n+1}&=&\mathrm{e}^{u_{n+1}}\\
      &=&\mathrm{e}^{\ln\left(3+\mathrm{e}^{u_n}\right)}\\
      &=&3+\mathrm{e}^{u_n}\\
      &=&v_n+3\end{array}$$

      La suite $(v_n)$ est donc arithmétique de raison $3$.
   3. Le premier terme est $v_0=1$ et la raison est $3$. Pour tout entier naturel $n$ :

      $$v_n=v_0+3n=1+3n.$$
2.
   1. Pour tout entier naturel $n$, $v_n=\mathrm{e}^{u_n}$, donc $u_n=\ln(v_n)$. D'après la question 1, $u_n=\ln(1+3n)$.
   2. On a $\lim\limits_{n\to+\infty}(1+3n)=+\infty$ et $\lim\limits_{x\to+\infty}\ln(x)=+\infty$. Par composition :

      $$\lim\limits_{n\to+\infty}u_n=+\infty.$$

**Partie B**

1. Avec $u_0=0$ :

   $$u_1=\ln\left(3+\mathrm{e}^0\right)-1=\ln(4)-1.$$

   On en déduit $\mathrm{e}^{u_1}=\mathrm{e}^{\ln(4)-1}=\dfrac{\mathrm{e}^{\ln(4)}}{\mathrm{e}}=\dfrac{4}{\mathrm{e}}$.

   Donc :

   $$u_2=\ln\left(3+\mathrm{e}^{u_1}\right)-1=\ln\left(3+\dfrac{4}{\mathrm{e}}\right)-1.$$
2. On note $\mathcal{P}(n)$ la propriété : $0\leqslant u_n\leqslant u_{n+1}\leqslant1$.
   - **Initialisation.** $u_0=0$ et $u_1=\ln(4)-1\approx0{,}39$. On a bien $0\leqslant u_0\leqslant u_1\leqslant1$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0\leqslant u_n\leqslant u_{n+1}\leqslant1$. La fonction $f$ est croissante sur $[0\,;\,1]$, donc :

     $$f(0)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(1)$$

     Or $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$. De plus $f(0)=\ln(4)-1\approx0{,}39$ est positif, et $f(1)=\ln(3+\mathrm{e})-1\approx0{,}74$ est inférieur à $1.$ On obtient :

     $$0\leqslant u_{n+1}\leqslant u_{n+2}\leqslant1$$

     $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $0\leqslant u_n\leqslant u_{n+1}\leqslant1$.
3. D'après la question 2, pour tout entier naturel $n$, $u_n\leqslant u_{n+1}$ et $u_n\leqslant1$. La suite $(u_n)$ est croissante et majorée par $1$ : elle est donc convergente.
4. L'égalité $f(\ell)=\ell$ s'écrit $\ln\left(3+\mathrm{e}^{\ell}\right)=\ell+1$. On passe à l'exponentielle :

   $$3+\mathrm{e}^{\ell}=\mathrm{e}^{\ell+1}$$

   Or $\mathrm{e}^{\ell+1}=\mathrm{e}\times\mathrm{e}^{\ell}$, donc $\mathrm{e}\times\mathrm{e}^{\ell}-\mathrm{e}^{\ell}=3$. On factorise :

   $$(\mathrm{e}-1)\,\mathrm{e}^{\ell}=3$$

   Comme $\mathrm{e}-1>0$, on peut diviser : $\mathrm{e}^{\ell}=\dfrac{3}{\mathrm{e}-1}$. Ce nombre est strictement positif, donc :

   $$\ell=\ln\left(\dfrac{3}{\mathrm{e}-1}\right).$$
5. Il faut choisir la **proposition 3** :

   `while U < L - d :`

   *Explication (non demandée) :* la fonction doit s'arrêter au premier indice $n$ tel que $u_n\geqslant\ell-d$. La boucle continue donc tant que la condition contraire est vraie, c'est-à-dire tant que $u_n<\ell-d$.
