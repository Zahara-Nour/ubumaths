1. En 2024, le club A garde 85 % de ses membres et reçoit 10 % de ceux du club B :

   $$a_1=0{,}85\times1\,700+0{,}1\times1\,300=1\,575$$

   Les autres sportifs du groupe sont au club B : $b_1=3\,000-1\,575=1\,425$.

   En 2024, le club A compte $1\,575$ membres et le club B en compte $1\,425$.
2. Aucun sportif ne quitte le groupe, qui compte toujours $3\,000$ personnes. Pour tout entier naturel $n$ :

   $$a_n+b_n=3\,000.$$
3. Soit $n$ un entier naturel. D'une année à la suivante, le club A garde 85 % de ses membres et reçoit 10 % de ceux du club B. Comme $b_n=3\,000-a_n$ :

   $$\begin{array}{rcl}a_{n+1}&=&0{,}85\,a_n+0{,}1\,b_n\\
   &=&0{,}85\,a_n+0{,}1\,(3\,000-a_n)\\
   &=&0{,}85\,a_n+300-0{,}1\,a_n\\
   &=&0{,}75\,a_n+300.\end{array}$$
4.
   1. On note $\mathcal{P}(n)$ la propriété : $1\,200\leqslant a_{n+1}\leqslant a_n\leqslant1\,700$.
      - **Initialisation.** $a_0=1\,700$ et $a_1=1\,575$. On a bien $1\,200\leqslant1\,575\leqslant1\,700\leqslant1\,700$, donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie. On multiplie chaque membre par $0{,}75$, qui est positif, puis on ajoute $300$ :

        $$\begin{array}{c}1\,200\leqslant a_{n+1}\leqslant a_n\leqslant1\,700\\
        900\leqslant0{,}75\,a_{n+1}\leqslant0{,}75\,a_n\leqslant1\,275\\
        1\,200\leqslant a_{n+2}\leqslant a_{n+1}\leqslant1\,575\end{array}$$

        Comme $1\,575\leqslant1\,700$, on obtient $1\,200\leqslant a_{n+2}\leqslant a_{n+1}\leqslant1\,700$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $1\,200\leqslant a_{n+1}\leqslant a_n\leqslant1\,700$.
   2. D'après la question précédente, la suite $(a_n)$ est décroissante et minorée par $1\,200$. Or toute suite décroissante et minorée converge : $(a_n)$ converge.
5.
   1. Soit $n$ un entier naturel :

      $$\begin{array}{rcl}v_{n+1}&=&a_{n+1}-1\,200\\
      &=&0{,}75\,a_n+300-1\,200\\
      &=&0{,}75\,a_n-900\\
      &=&0{,}75\,(a_n-1\,200)\\
      &=&0{,}75\,v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}75$. Son premier terme est $v_0=1\,700-1\,200=500$.
   2. Pour tout entier naturel $n$, $v_n=v_0\times0{,}75^n=500\times0{,}75^n$.
   3. Comme $v_n=a_n-1\,200$, on a $a_n=v_n+1\,200$. Donc, pour tout entier naturel $n$ :

      $$a_n=500\times0{,}75^n+1\,200.$$
6.
   1. Comme $-1<0{,}75<1$, on a $\lim\limits_{n\to+\infty}0{,}75^n=0$. Par produit, puis par somme :

      $$\lim\limits_{n\to+\infty}a_n=1\,200.$$
   2. Selon ce modèle, au bout d'un grand nombre d'années, le nombre de membres du club A se rapproche de $1\,200$. Celui du club B se rapproche donc de $3\,000-1\,200=1\,800$.
7.
   1. La boucle doit continuer tant que le nombre de membres du club A est supérieur ou égal à $1\,280$. À chaque tour, on calcule le terme suivant avec la relation de la question **3**.

      ```python
      def seuil():
          n = 0
          A = 1700
          while A >= 1280:
              n = n + 1
              A = 0.75*A + 300
          return n
      ```
   2. À la calculatrice, $a_6\approx1\,289$, qui est supérieur à $1\,280$, et $a_7\approx1\,267$, qui est strictement inférieur à $1\,280$. La suite $(a_n)$ est décroissante, donc $7$ est le premier rang qui convient.

      La fonction `seuil` renvoie la valeur $7$ : c'est en 2030 que le club A comptera pour la première fois moins de $1\,280$ membres.
