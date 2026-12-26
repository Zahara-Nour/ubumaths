**Partie A - Premier modèle**

1. Chaque année est une épreuve de Bernoulli : le succès est « El Niño est dominant », de probabilité $0{,}4$. On répète cette épreuve 10 fois, de façon indépendante. La variable $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=10$ et $p=0{,}4$.
2.
   1. On cherche $P(X=2)$ :

      $$P(X=2)=\dbinom{10}{2}\times0{,}4^2\times0{,}6^8$$

      À la calculatrice, $P(X=2)\approx0{,}121$.
   2. À la calculatrice, $P(X\leqslant2)\approx0{,}167$.

      La probabilité que, sur une période de 10 ans, El Niño soit dominant au plus 2 années est d'environ $0{,}167$.
3. Comme $X$ suit une loi binomiale :

   $$E(X)=n\times p=10\times0{,}4=4$$

   Si on observe un grand nombre de périodes de 10 ans, El Niño est dominant en moyenne 4 années par période.

**Partie B - Second modèle**

1. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   E_n:p_n
     E_{n+1}:0.5
     \overline{E_{n+1}}:0.5
   \overline{E_n}:1-p_n
     E_{n+1}:0.3
     \overline{E_{n+1}}:0.7
   ```
2. En 2023, El Niño n'était pas dominant. D'après l'énoncé, la probabilité qu'il soit dominant l'année suivante, en 2024, est alors $0{,}3$. Donc $p_1=0{,}3$.
3. Soit $n$ un entier naturel. Les évènements $E_n$ et $\overline{E_n}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_{n+1}&=&P(E_n\cap E_{n+1})+P\left(\overline{E_n}\,\cap\,E_{n+1}\right)\\
   &=&p_n\times0{,}5+(1-p_n)\times0{,}3\\
   &=&0{,}5p_n+0{,}3-0{,}3p_n\\
   &=&0{,}2p_n+0{,}3.\end{array}$$
4.
   1. On calcule les premiers termes : $p_1=0{,}3$, $p_2=0{,}36$, $p_3=0{,}372$ et $p_4=0{,}3744$.

      On conjecture que la suite $(p_n)$ est croissante et qu'elle converge vers $0{,}375.$
   2. On note $\mathcal{P}(n)$ la propriété : $p_n\leqslant\dfrac{3}{8}$.
      - **Initialisation.** $p_0=0$ et $0\leqslant\dfrac{3}{8}$, donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $p_n\leqslant\dfrac{3}{8}$. On multiplie par $0{,}2$, qui est positif, puis on ajoute $0{,}3$ :

        $$0{,}2p_n+0{,}3\leqslant0{,}2\times\dfrac{3}{8}+0{,}3$$

        Or $0{,}2\times\dfrac{3}{8}+0{,}3=0{,}075+0{,}3=0{,}375=\dfrac{3}{8}$. Donc $p_{n+1}\leqslant\dfrac{3}{8}$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $p_n\leqslant\dfrac{3}{8}$.
   3. Soit $n$ un entier naturel :

      $$p_{n+1}-p_n=0{,}2p_n+0{,}3-p_n=0{,}3-0{,}8p_n$$

      Comme $p_n\leqslant0{,}375$, on a $0{,}8p_n\leqslant0{,}8\times0{,}375$, c'est-à-dire $0{,}8p_n\leqslant0{,}3$. La différence $p_{n+1}-p_n$ est donc positive : la suite $(p_n)$ est croissante.
   4. La suite $(p_n)$ est croissante et majorée par $\dfrac{3}{8}$. Toute suite croissante et majorée converge : $(p_n)$ converge.
5.
   1. Soit $n$ un entier naturel :

      $$\begin{array}{rcl}u_{n+1}&=&p_{n+1}-0{,}375\\
      &=&0{,}2p_n+0{,}3-0{,}375\\
      &=&0{,}2p_n-0{,}075\\
      &=&0{,}2(p_n-0{,}375)\\
      &=&0{,}2u_n\end{array}$$

      La suite $(u_n)$ est donc géométrique de raison $0{,}2$. Son premier terme est $u_0=p_0-\dfrac{3}{8}=-\dfrac{3}{8}$.
   2. La suite $(u_n)$ est géométrique, donc $u_n=u_0\times0{,}2^n=-\dfrac{3}{8}\times0{,}2^n$ pour tout entier naturel $n$. Or $p_n=u_n+\dfrac{3}{8}$, donc :

      $$p_n=\dfrac{3}{8}-\dfrac{3}{8}\times0{,}2^n=\dfrac{3}{8}\left(1-0{,}2^n\right).$$
   3. Comme $-1<0{,}2<1$, $\lim\limits_{n\to+\infty}0{,}2^n=0$. Donc :

      $$\lim\limits_{n\to+\infty}p_n=\dfrac{3}{8}.$$
   4. Après un grand nombre d'années, la probabilité qu'El Niño soit dominant une année donnée est proche de $\dfrac{3}{8}$, c'est-à-dire de $37{,}5\,\%$.
