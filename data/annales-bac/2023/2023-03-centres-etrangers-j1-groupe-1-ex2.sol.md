**Partie A**

1. À la mise en service, la trottinette est en bon état. La probabilité qu'elle le soit encore une semaine après est donc $p_1=0{,}9$.

   On représente les états aux semaines 1 et 2 :

   ```probtree
   B_1:0.9
     B_2:0.9
     \overline{B_2}:0.1
   \overline{B_1}:0.1
     B_2:0.4
     \overline{B_2}:0.6
   ```

   Les évènements $B_1$ et $\overline{B_1}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_2&=&P(B_1\cap B_2)+P\left(\overline{B_1}\,\cap\,B_2\right)\\
   &=&0{,}9\times0{,}9+0{,}1\times0{,}4\\
   &=&0{,}81+0{,}04\\
   &=&0{,}85.\end{array}$$
2. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   B_n:p_n
     B_{n+1}:0.9
     \overline{B_{n+1}}:0.1
   \overline{B_n}:1-p_n
     B_{n+1}:0.4
     \overline{B_{n+1}}:0.6
   ```
3. Soit $n$ un entier naturel. Les évènements $B_n$ et $\overline{B_n}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_{n+1}&=&p_n\times0{,}9+(1-p_n)\times0{,}4\\
   &=&0{,}9p_n+0{,}4-0{,}4p_n\\
   &=&0{,}5p_n+0{,}4.\end{array}$$
4.
   1. On note $\mathcal{P}(n)$ la propriété : $p_n\geqslant0{,}8$.
      - **Initialisation.** $p_0=1$ et $1\geqslant0{,}8$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $p_n\geqslant0{,}8$. On multiplie par $0{,}5$, qui est positif, puis on ajoute $0{,}4$ :

        $$0{,}5p_n+0{,}4\geqslant0{,}5\times0{,}8+0{,}4$$

        c'est-à-dire $p_{n+1}\geqslant0{,}8$. Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $p_n\geqslant0{,}8$ pour tout entier naturel $n$.
   2. Chaque lundi, quelle que soit l'ancienneté de la trottinette, la probabilité qu'elle soit en bon état est d'au moins $0{,}8$. L'entreprise peut par exemple annoncer : « À chaque contrôle, une trottinette a au moins $80\,\%$ de chances d'être en bon état ».
5.
   1. Soit $n$ un entier naturel. On exprime $u_{n+1}$ en fonction de $u_n$ :

      $$\begin{array}{rcl}u_{n+1}&=&p_{n+1}-0{,}8\\
      &=&0{,}5p_n+0{,}4-0{,}8\\
      &=&0{,}5p_n-0{,}4\\
      &=&0{,}5(p_n-0{,}8)\\
      &=&0{,}5u_n\end{array}$$

      Donc $(u_n)$ est une suite géométrique de raison $0{,}5$. Son premier terme est $u_0=p_0-0{,}8=0{,}2$.
   2. Pour tout entier naturel $n$, $u_n=u_0\times0{,}5^n=0{,}2\times0{,}5^n$.

      Comme $p_n=u_n+0{,}8$ :

      $$p_n=0{,}8+0{,}2\times0{,}5^n.$$
   3. Comme $-1<0{,}5<1$, on a $\lim\limits_{n\to+\infty}0{,}5^n=0$. Par produit et par somme :

      $$\lim\limits_{n\to+\infty}p_n=0{,}8.$$

**Partie B**

1. On répète $15$ fois la même épreuve à deux issues : « la trottinette est en bon état », de probabilité $0{,}8$, ou non. Le prélèvement est assimilé à un tirage avec remise et l'état d'une trottinette est indépendant de celui des autres : les épreuves sont identiques et indépendantes. $X$ compte le nombre de succès.

   Donc $X$ suit la loi binomiale de paramètres $n=15$ et $p=0{,}8$.
2. On cherche $P(X=15)$ :

   $$P(X=15)=0{,}8^{15}\approx0{,}035.$$
3. « Au moins $10$ » se traduit par $X\geqslant10$. L'évènement contraire est $X\leqslant9$. À la calculatrice, $P(X\leqslant9)\approx0{,}061$, donc :

   $$P(X\geqslant10)=1-P(X\leqslant9)\approx0{,}939.$$
4. Si on prélève un grand nombre de lots de $15$ trottinettes, il y a en moyenne $12$ trottinettes en bon état par lot.
