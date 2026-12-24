1.
   1. On note $\mathcal{P}(n)$ la propriété : $T_n\geqslant20$.
      - **Initialisation.** $T_0=180$ et $180\geqslant20$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $T_n\geqslant20$. On multiplie par $0{,}955$, qui est positif, puis on ajoute $0{,}9$ :

        $$0{,}955\,T_n+0{,}9\geqslant0{,}955\times20+0{,}9$$

        Le membre de gauche est $T_{n+1}$, celui de droite vaut $19{,}1+0{,}9=20$. Donc $T_{n+1}\geqslant20$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $T_n\geqslant20$.
   2. Soit $n$ un entier naturel.

      $$\begin{array}{rcl}T_{n+1}-T_n&=&0{,}955\,T_n+0{,}9-T_n\\
      &=&-0{,}045\,T_n+0{,}9\\
      &=&-0{,}045\,(T_n-20)\end{array}$$

      car $0{,}045\times20=0{,}9$.

      D'après la question précédente, $T_n-20\geqslant0$. Donc $T_{n+1}-T_n\leqslant0$ : la suite $(T_n)$ est décroissante.
   3. La suite $(T_n)$ est décroissante et minorée par $20$. Or toute suite décroissante et minorée converge : la suite $(T_n)$ est convergente.
2.
   1. Soit $n$ un entier naturel.

      $$\begin{array}{rcl}u_{n+1}&=&T_{n+1}-20\\
      &=&0{,}955\,T_n+0{,}9-20\\
      &=&0{,}955\,T_n-19{,}1\\
      &=&0{,}955\,(T_n-20)\\
      &=&0{,}955\,u_n\end{array}$$

      car $0{,}955\times20=19{,}1$.

      La suite $(u_n)$ est donc géométrique de raison $0{,}955$.
   2. Le premier terme de la suite $(u_n)$ est $u_0=T_0-20=160$. Donc, pour tout entier naturel $n$ :

      $$u_n=160\times0{,}955^n$$

      Comme $u_n=T_n-20$, on a $T_n=u_n+20$, c'est-à-dire :

      $$T_n=20+160\times0{,}955^n.$$
   3. Comme $-1<0{,}955<1$, on a $\lim\limits_{n\to+\infty}0{,}955^n=0$. Par produit, puis par somme :

      $$\lim\limits_{n\to+\infty}T_n=20.$$
   4. On isole la puissance, puis on utilise la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}T_n\leqslant120&\iff&160\times0{,}955^n\leqslant100\\
      &\iff&0{,}955^n\leqslant0{,}625\\
      &\iff&n\ln(0{,}955)\leqslant\ln(0{,}625)\end{array}$$

      On divise par $\ln(0{,}955)$, qui est négatif car $0{,}955<1$ : le sens de l'inégalité change.

      $$T_n\leqslant120\iff n\geqslant\dfrac{\ln(0{,}625)}{\ln(0{,}955)}$$

      À la calculatrice, $\dfrac{\ln(0{,}625)}{\ln(0{,}955)}\approx10{,}2$. Comme $n$ est entier, les solutions sont tous les entiers naturels $n$ supérieurs ou égaux à $11$.
3.
   1. Une fois sorti du four, le gâteau refroidit. Au bout d'un temps très long, la température en son centre se rapproche de celle de l'air ambiant, qui est de $20~\text{°C}.$ Il était donc prévisible que la suite $(T_n)$ ait pour limite $20$.
   2. La boucle calcule les termes de la suite tant que $T_n>120$. La fonction renvoie donc le plus petit entier $n$ tel que $T_n\leqslant120$. D'après la question **2.d**, la commande `temp(120)` renvoie $11$.

      *Vérification :* $T_{10}\approx121{,}0$ et $T_{11}\approx116{,}4$.

      **Interprétation :** en comptant en minutes entières, la température au centre du gâteau devient inférieure ou égale à $120~\text{°C}$ onze minutes après la sortie du four.
