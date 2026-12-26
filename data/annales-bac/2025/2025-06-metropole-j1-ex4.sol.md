**Partie A**

1. L'année 2025 correspond à $n=1$ :

   $$u_1=-0{,}02\times1^2+1{,}3\times1=1{,}28.$$

   D'après ce modèle, la posidonie devrait recouvrir 1,28 ha au premier juillet 2025.
2.
   1. On remarque que $u_{n+1}=h(u_n)$ pour tout entier naturel $n$. On note $\mathcal{P}(n)$ la propriété : $1\leqslant u_n\leqslant u_{n+1}\leqslant20$.
      - **Initialisation.** $u_0=1$ et $u_1=1{,}28$, donc $1\leqslant u_0\leqslant u_1\leqslant20$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\leqslant u_n\leqslant u_{n+1}\leqslant20$. La fonction $h$ est croissante sur $[0\,;\,20]$, donc :

        $$h(1)\leqslant h(u_n)\leqslant h(u_{n+1})\leqslant h(20)$$

        Or $h(1)=1{,}28$ et $h(20)=-0{,}02\times400+26=18$. Donc :

        $$1\leqslant1{,}28\leqslant u_{n+1}\leqslant u_{n+2}\leqslant18\leqslant20$$

        $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n$, $1\leqslant u_n\leqslant u_{n+1}\leqslant20$.
   2. D'après la question précédente, $u_n\leqslant u_{n+1}$ pour tout $n$ : la suite $(u_n)$ est croissante. De plus, $u_n\leqslant20$ pour tout $n$ : elle est majorée par $20$. Une suite croissante et majorée converge, donc $(u_n)$ converge.
   3. La fonction $h$ est continue sur $[0\,;\,20]$, la suite vérifie $u_{n+1}=h(u_n)$ et elle converge vers $L$. Comme $1\leqslant u_n\leqslant20$ pour tout $n$, on a aussi $1\leqslant L\leqslant20$. La limite vérifie donc $h(L)=L$ :

      $$\begin{array}{rcl}h(L)=L&\iff&-0{,}02L^2+1{,}3L=L\\
      &\iff&-0{,}02L^2+0{,}3L=0\\
      &\iff&L(0{,}3-0{,}02L)=0\end{array}$$

      Un produit est nul si et seulement si l'un de ses facteurs est nul : $L=0$ ou $L=\dfrac{0{,}3}{0{,}02}=15$.

      Comme $L\geqslant1$, la valeur $0$ est exclue. Donc $L=15$.
3.
   1. La suite $(u_n)$ converge vers $15$. L'intervalle ouvert $]14\,;\,16[$ contient $15$, donc il contient tous les termes de la suite à partir d'un certain rang. À partir de ce rang, $u_n>14$ : la surface dépassera bien 14 hectares.
   2. On calcule les termes tant que la surface ne dépasse pas 14 hectares, c'est-à-dire tant que $u\leqslant14$.

      ```python
      def seuil():
          n = 0
          u = 1
          while u <= 14:
              n = n + 1
              u = -0.02*u**2 + 1.3*u
          return n
      ```

      *Remarque :* à la calculatrice, $u_{17}\approx13{,}79$ et $u_{18}\approx14{,}12$. L'appel `seuil()` renvoie donc `18`.

**Partie B**

1. La fonction $f$ est dérivable et ne s'annule pas sur $[0\,;\,+\infty[$, donc $g=\dfrac{1}{f}$ est dérivable sur cet intervalle. Pour tout $t\geqslant0$ :

   $$g'(t)=-\dfrac{f'(t)}{f(t)^2}$$

   Or $f$ est solution de $(E_1)$, donc $f'(t)=0{,}02f(t)(15-f(t))$. On remplace, puis on simplifie par $f(t)$ :

   $$g'(t)=-\dfrac{0{,}02(15-f(t))}{f(t)}$$

   On sépare la fraction en deux :

   $$g'(t)=-\dfrac{0{,}3}{f(t)}+0{,}02=-0{,}3g(t)+0{,}02$$

   Donc $g$ est solution de $(E_2)$.
2. L'équation $(E_2)$ est de la forme $y'=ay+b$, avec $a=-0{,}3$ et $b=0{,}02$.

   On cherche une solution constante : $0=-0{,}3y+0{,}02$ donne $y=\dfrac{0{,}02}{0{,}3}=\dfrac{1}{15}$.

   Les solutions de $y'=-0{,}3y$ sont les fonctions $t\mapsto C\,\mathrm{e}^{-0{,}3t}$. Les solutions de $(E_2)$ sont donc les fonctions :

   $$t\mapsto C\,\mathrm{e}^{-0{,}3t}+\dfrac{1}{15},\quad\text{où }C\in\mathbb{R}.$$
3. La fonction $g$ est une solution de $(E_2)$ : il existe un réel $C$ tel que $g(t)=C\,\mathrm{e}^{-0{,}3t}+\dfrac{1}{15}$ pour tout $t\geqslant0$.

   Or $g(0)=\dfrac{1}{f(0)}=1$, donc $C+\dfrac{1}{15}=1$ et $C=\dfrac{14}{15}$. Ainsi :

   $$g(t)=\dfrac{14}{15}\,\mathrm{e}^{-0{,}3t}+\dfrac{1}{15}=\dfrac{14\,\mathrm{e}^{-0{,}3t}+1}{15}$$

   Comme $f(t)=\dfrac{1}{g(t)}$, on obtient pour tout $t\geqslant0$ :

   $$f(t)=\dfrac{15}{14\,\mathrm{e}^{-0{,}3t}+1}.$$
4. Comme $\lim\limits_{t\to+\infty}(-0{,}3t)=-\infty$ et $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$, on a par composition $\lim\limits_{t\to+\infty}\mathrm{e}^{-0{,}3t}=0$. Le dénominateur tend donc vers $1$, et par quotient :

   $$\lim\limits_{t\to+\infty}f(t)=15.$$
5. Soit $t\geqslant0$. Le dénominateur $14\,\mathrm{e}^{-0{,}3t}+1$ est strictement positif, donc on peut multiplier par ce nombre sans changer le sens de l'inégalité :

   $$\begin{array}{rcl}f(t)>14&\iff&15>14\left(14\,\mathrm{e}^{-0{,}3t}+1\right)\\
   &\iff&1>196\,\mathrm{e}^{-0{,}3t}\\
   &\iff&\mathrm{e}^{-0{,}3t}<\dfrac{1}{196}\end{array}$$

   La fonction $\ln$ est strictement croissante et $\ln\left(\dfrac{1}{196}\right)=-\ln(196)$, donc :

   $$\begin{array}{rcl}f(t)>14&\iff&-0{,}3t<-\ln(196)\\
   &\iff&t>\dfrac{\ln(196)}{0{,}3}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $-0{,}3$, qui est négatif.

   L'ensemble des solutions est l'intervalle $\left]\dfrac{\ln(196)}{0{,}3}\,;\,+\infty\right[$, avec $\dfrac{\ln(196)}{0{,}3}\approx17{,}6$.

   **Interprétation :** d'après ce modèle, la posidonie recouvrira plus de 14 hectares à partir d'environ 17,6 années après le premier juillet 2024, c'est-à-dire à partir du début de l'année 2042.
