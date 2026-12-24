**Partie 1**

1. D'après l'énoncé, $P(A)=0{,}8$, $P_A(B)=0{,}6$ et $P_{\overline{A}}(B)=0{,}1$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.8
     B:0.6
     \overline{B}:0.4
   \overline{A}:0.2
     B:0.1
     \overline{B}:0.9
   ```
2. On cherche la probabilité de $A\cap B$ :

   $$P(A\cap B)=P(A)\times P_A(B)=0{,}8\times0{,}6=0{,}48.$$
3. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(B)&=&P(A\cap B)+P\left(\overline{A}\,\cap\,B\right)\\
   &=&0{,}48+0{,}2\times0{,}1\\
   &=&0{,}5.\end{array}$$
4. La variable $X_1$ prend la valeur $1$ si $A$ est réalisé, et $0$ sinon. Elle suit la loi de Bernoulli de paramètre $P(A)=0{,}8$, donc $E(X_1)=0{,}8$.

   De même, $X_2$ suit la loi de Bernoulli de paramètre $P(B)=0{,}5$, donc $E(X_2)=0{,}5$.

   Par linéarité de l'espérance :

   $$E(X)=E(X_1)+E(X_2)=0{,}8+0{,}5=1{,}3.$$

   **Interprétation :** sur un grand nombre de candidats, la note moyenne au premier exercice est proche de $1{,}3$ sur $2$.
5.
   1. La note est $0$ lorsque les deux réponses sont fausses :

      $$P(X=0)=P\left(\overline{A}\,\cap\,\overline{B}\right)=0{,}2\times0{,}9=0{,}18$$

      La note est $2$ lorsque les deux réponses sont correctes :

      $$P(X=2)=P(A\cap B)=0{,}48$$

      La variable $X$ ne prend que trois valeurs, $0$, $1$ et $2$. Donc :

      $$P(X=1)=1-0{,}18-0{,}48=0{,}34.$$
   2. On calcule d'abord l'espérance de $X^2$ :

      $$\begin{array}{rcl}E(X^2)&=&0^2\times0{,}18+1^2\times0{,}34\\
      &&+\ 2^2\times0{,}48\\
      &=&0{,}34+1{,}92\\
      &=&2{,}26\end{array}$$

      Avec la formule $V(X)=E(X^2)-E(X)^2$, on obtient :

      $$V(X)=2{,}26-1{,}3^2=2{,}26-1{,}69=0{,}57.$$
   3. La variance d'une loi de Bernoulli de paramètre $p$ est $p(1-p)$. Donc $V(X_1)=0{,}8\times0{,}2=0{,}16$ et $V(X_2)=0{,}5\times0{,}5=0{,}25$. La somme vaut :

      $$V(X_1)+V(X_2)=0{,}16+0{,}25=0{,}41$$

      Or $V(X)=0{,}57$ : l'égalité est fausse.

      **Ce n'est pas surprenant :** l'égalité est assurée lorsque les variables sont indépendantes. Ici, $P_A(B)=0{,}6$ et $P(B)=0{,}5$. La réussite à Q2 dépend de la réussite à Q1 : $X_1$ et $X_2$ ne sont pas indépendantes.

**Partie 2**

1. On répète $8$ fois la même épreuve de Bernoulli : répondre à une question, avec pour succès « la réponse est correcte », de probabilité $\dfrac{3}{4}$. Ces épreuves sont indépendantes. La variable $Y$ compte les succès, donc $Y$ suit la loi binomiale de paramètres $n=8$ et $p=\dfrac{3}{4}$.
2. L'évènement $Y=8$ correspond à huit succès :

   $$P(Y=8)=\left(\dfrac{3}{4}\right)^8=\dfrac{6\,561}{65\,536}.$$
3. Pour une loi binomiale, l'espérance est $np$ :

   $$E(Y)=8\times\dfrac{3}{4}=6$$

   et la variance est $np(1-p)$ :

   $$V(Y)=8\times\dfrac{3}{4}\times\dfrac{1}{4}=1{,}5.$$

**Partie 3**

1. Par linéarité de l'espérance :

   $$E(Z)=E(X)+E(Y)=1{,}3+6=7{,}3$$

   Les variables $X$ et $Y$ sont indépendantes, donc leurs variances s'ajoutent :

   $$V(Z)=V(X)+V(Y)=0{,}57+1{,}5=2{,}07.$$
2.
   1. La variable $M_n$ est la moyenne d'un échantillon de taille $n$ de la variable $Z$. Elle a donc la même espérance que $Z$ :

      $$E(M_n)=E(Z)=7{,}3.$$
   2. Les variables $Z_1,\ Z_2,\ \cdots,\ Z_n$ sont indépendantes et de même loi que $Z$, donc :

      $$V(M_n)=\dfrac{V(Z)}{n}=\dfrac{2{,}07}{n}$$

      L'écart type est la racine carrée de la variance. Comme les nombres comparés sont positifs :

      $$\begin{array}{rcl}\sqrt{V(M_n)}\leqslant0{,}5&\iff&V(M_n)\leqslant0{,}25\\
      &\iff&2{,}07\leqslant0{,}25\,n\\
      &\iff&n\geqslant8{,}28\end{array}$$

      L'écart type de $M_n$ est inférieur ou égal à $0{,}5$ pour tous les entiers $n\geqslant9$.
   3. Soit $n\geqslant9$. L'intervalle $[6{,}3\,;\,8{,}3]$ est centré en $7{,}3$, l'espérance de $M_n$. On applique l'inégalité de Bienaymé-Tchebychev à $M_n$, avec $\delta=1$ :

      $$P\left(\left|M_n-7{,}3\right|\geqslant1\right)\leqslant\dfrac{V(M_n)}{1^2}$$

      D'après la question précédente, $V(M_n)\leqslant0{,}25$. Donc :

      $$P\left(\left|M_n-7{,}3\right|\geqslant1\right)\leqslant0{,}25$$

      En passant à l'évènement contraire :

      $$P\left(\left|M_n-7{,}3\right|<1\right)\geqslant0{,}75$$

      Or, si $\left|M_n-7{,}3\right|<1$, alors $6{,}3<M_n<8{,}3$, et en particulier $6{,}3\leqslant M_n\leqslant8{,}3$. Donc :

      $$P\left(6{,}3\leqslant M_n\leqslant8{,}3\right)\geqslant0{,}75.$$
