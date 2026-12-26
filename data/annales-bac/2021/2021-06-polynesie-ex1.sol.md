1. On applique la relation de récurrence :

   $$\begin{array}{rcl}u_1&=&0{,}95\times10\,000+200=9\,700\\
   u_2&=&0{,}95\times9\,700+200=9\,415.\end{array}$$
2.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n>4\,000.$
      - **Initialisation.** $u_0=10\,000$ et $10\,000>4\,000$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n>4\,000.$ On multiplie par $0{,}95$, qui est positif, puis on ajoute $200$ :

        $$\begin{array}{rcl}0{,}95u_n&>&3\,800\\
        0{,}95u_n+200&>&4\,000\end{array}$$

        Donc $u_{n+1}>4\,000$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $u_n>4\,000.$
   2. La suite $(u_n)$ est décroissante, et elle est minorée par $4\,000$ d'après la question précédente. Or toute suite décroissante et minorée converge. Donc la suite $(u_n)$ converge.
3.
   1. $v_0=u_0-4\,000=10\,000-4\,000=6\,000.$
   2. Pour tout entier naturel $n$ :

      $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-4\,000\\
      &=&0{,}95u_n+200-4\,000\\
      &=&0{,}95u_n-3\,800\\
      &=&0{,}95(u_n-4\,000)\\
      &=&0{,}95v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}95.$
   3. La suite $(v_n)$ est géométrique de raison $0{,}95$ et de premier terme $v_0=6\,000.$ Donc, pour tout entier naturel $n$, $v_n=6\,000\times0{,}95^n.$

      Or $u_n=v_n+4\,000$, donc :

      $$u_n=4\,000+6\,000\times0{,}95^n.$$
   4. Comme $-1<0{,}95<1$, on a $\lim\limits_{n\to+\infty}0{,}95^n=0.$ Par produit puis par somme :

      $$\lim\limits_{n\to+\infty}u_n=4\,000.$$
4. **On modélise la situation par la suite $(u_n)$.** Baisser de $5\,\%$, c'est multiplier par $0{,}95.$ On ajoute ensuite $200$ individus à la fin de l'année. Si $u_n$ est le nombre d'individus à la fin de l'année $2020+n$, alors $u_0=10\,000$ et $u_{n+1}=0{,}95u_n+200$ : c'est bien la suite étudiée.

   **L'espèce ne s'éteint pas.** D'après la question 2, $u_n>4\,000$ pour tout entier naturel $n$ : à la fin de chaque année, il reste plus de $4\,000$ individus.

   **Plus de la moitié de la population disparaît.** La moitié de la population de départ est $5\,000.$ Or la suite $(u_n)$ est décroissante et sa limite est $4\,000$, qui est plus petit que $5\,000.$ À partir d'un certain rang, on a donc $u_n<5\,000.$

   À la calculatrice, $u_{34}\approx5\,049$ et $u_{35}\approx4\,997$ : selon ce modèle, l'année 2055 est la première qui se termine avec moins de la moitié de l'effectif de départ.

   **L'affirmation de la responsable est donc exacte**, d'après ce modèle.
