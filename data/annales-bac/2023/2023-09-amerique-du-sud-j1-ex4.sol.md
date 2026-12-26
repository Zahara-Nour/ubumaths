**Partie A**

1. Pour tout réel $x$, $f(x)=2x-2x^2$. La fonction $f$ est un polynôme, donc dérivable sur $\mathbb{R}$, et :

   $$f'(x)=2-4x=2(1-2x)$$

   Si $0\leqslant x<\dfrac{1}{2}$, alors $1-2x>0$, donc $f'(x)>0$. La dérivée est strictement positive sur $\left[0\,;\,\dfrac{1}{2}\right[$ et s'annule seulement en $\dfrac{1}{2}$ : la fonction $f$ est strictement croissante sur $\left[0\,;\,\dfrac{1}{2}\right].$
2. On calcule $u_1=2\times0{,}3\times(1-0{,}3)=0{,}42.$

   On note $\mathcal{P}(n)$ la propriété : $u_n\leqslant u_{n+1}.$

   - **Initialisation.** $u_0=0{,}3$ et $u_1=0{,}42$, donc $u_0\leqslant u_1$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\leqslant u_{n+1}$. D'après l'énoncé, $u_n$ et $u_{n+1}$ appartiennent à $\left[0\,;\,\dfrac{1}{2}\right]$. La fonction $f$ est croissante sur cet intervalle, donc $f(u_n)\leqslant f(u_{n+1})$, c'est-à-dire $u_{n+1}\leqslant u_{n+2}$. Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n\leqslant u_{n+1}.$
3. D'après la question précédente, la suite $(u_n)$ est croissante. Elle est majorée par $\dfrac{1}{2}$. Or toute suite croissante et majorée converge : la suite $(u_n)$ est convergente.
4. On note $\ell$ la limite de $(u_n)$. La suite vérifie $u_{n+1}=f(u_n)$ et la fonction $f$ est continue sur $\mathbb{R}$, donc $\ell$ est une solution de l'équation $f(x)=x$. On la résout :

   $$\begin{array}{rcl}2x-2x^2=x&\iff&x-2x^2=0\\
   &\iff&x(1-2x)=0\\
   &\iff&x=0\ \text{ou}\ x=\dfrac{1}{2}\end{array}$$

   La suite $(u_n)$ est croissante, donc pour tout $n$, $u_n\geqslant u_0=0{,}3$. Par passage à la limite, $\ell\geqslant0{,}3$ : la valeur $0$ est exclue. La limite de la suite $(u_n)$ est donc $\dfrac{1}{2}.$

**Partie B**

1. *Remarque :* l'énoncé présente $b$ comme un réel strictement positif. Le cas $b=0$ étudié ici est celui d'une population sans aucun freinage.
   1. Avec $b=0$, la relation devient $P_{n+1}-P_n=P_n$, donc $P_{n+1}=2P_n$ pour tout entier naturel $n$. La suite $(P_n)$ est géométrique de raison $2.$
   2. Le premier terme est $P_0=3$, donc $P_n=3\times2^n$. Comme $2>1$, $\lim\limits_{n\to+\infty}2^n=+\infty$. Par produit par $3$, qui est positif :

      $$\lim\limits_{n\to+\infty}P_n=+\infty.$$
2.
   1. On a $v_0=0{,}1\times P_0=0{,}1\times3=0{,}3.$

      Avec $b=0{,}2$, la relation donne, pour tout entier naturel $n$ :

      $$\begin{array}{rcl}P_{n+1}&=&P_n+P_n(1-0{,}2P_n)\\
      &=&P_n(2-0{,}2P_n)\\
      &=&2P_n(1-0{,}1P_n)\end{array}$$

      On multiplie par $0{,}1$ :

      $$0{,}1P_{n+1}=2\times0{,}1P_n\times(1-0{,}1P_n)$$

      Comme $v_n=0{,}1P_n$ et $v_{n+1}=0{,}1P_{n+1}$, on obtient bien $v_{n+1}=2v_n(1-v_n).$
   2. Les suites $(v_n)$ et $(u_n)$ ont le même premier terme, $0{,}3$, et la même relation de récurrence : elles sont égales. D'après la partie A, la suite $(v_n)$ converge donc vers $\dfrac{1}{2}.$

      Or $P_n=10v_n$. On en déduit :

      $$\lim\limits_{n\to+\infty}P_n=10\times\dfrac{1}{2}=5$$

      L'effectif $P_n$ est exprimé en milliers : dans ce modèle, la population se stabilisera autour de $5\,000$ individus.
