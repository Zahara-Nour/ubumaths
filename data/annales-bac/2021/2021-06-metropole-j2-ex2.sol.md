1.
   1. L'énoncé donne $P(M)=0{,}4$, $P_M(T)=0{,}9$ et $P_{\overline{M}}\left(\overline{T}\right)=0{,}85$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

      ```probtree
      M:0.4
        T:0.9
        \overline{T}:0.1
      \overline{M}:0.6
        T:0.15
        \overline{T}:0.85
      ```
   2. On cherche la probabilité de $M\cap T$ :

      $$\begin{array}{rcl}P(M\cap T)&=&P(M)\times P_M(T)\\
      &=&0{,}4\times0{,}9\\
      &=&0{,}36.\end{array}$$
   3. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(T)&=&P(M\cap T)+P\left(\overline{M}\,\cap\,T\right)\\
      &=&0{,}36+0{,}6\times0{,}15\\
      &=&0{,}36+0{,}09\\
      &=&0{,}45.\end{array}$$
   4. On cherche la probabilité de $M$ sachant $T$ :

      $$P_T(M)=\dfrac{P(M\cap T)}{P(T)}=\dfrac{0{,}36}{0{,}45}=0{,}8.$$
2.
   1. On répète $20$ fois la même épreuve : choisir un chat et regarder si son test est positif. Le choix est assimilé à un tirage avec remise, donc ces épreuves sont identiques et indépendantes. Chacune a deux issues, et la probabilité du succès « le test est positif » est $0{,}45$.

      La variable aléatoire $X$ compte les succès : elle suit la loi binomiale de paramètres $n=20$ et $p=0{,}45$.
   2. On cherche $P(X=5)$ :

      $$P(X=5)=\dbinom{20}{5}\times0{,}45^5\times0{,}55^{15}$$

      À la calculatrice, $P(X=5)\approx0{,}036$.
   3. « Au plus $8$ » se traduit par $X\leqslant8$. À la calculatrice, $P(X\leqslant8)\approx0{,}414$.
   4. Comme $X$ suit une loi binomiale :

      $$E(X)=n\times p=20\times0{,}45=9.$$

      **Interprétation :** sur un grand nombre d'échantillons de $20$ chats, il y a en moyenne $9$ chats au test positif par échantillon.
3.
   1. Le nombre de chats au test positif dans l'échantillon suit la loi binomiale de paramètres $n$ et $0{,}45$. L'évènement contraire de « au moins un chat a un test positif » est « les $n$ chats ont un test négatif ».

      Chaque test est négatif avec la probabilité $1-0{,}45=0{,}55$, et les choix sont indépendants. La probabilité de cet évènement contraire est donc $0{,}55^n$. On obtient :

      $$p_n=1-0{,}55^n.$$
   2. À chaque passage dans la boucle, `n` augmente de $1$ et `P` prend la valeur de $p_n$. La boucle s'arrête dès que $p_n\geqslant0{,}99$.

      Le programme renvoie donc la plus petite taille $n$ de l'échantillon pour laquelle la probabilité d'avoir au moins un chat au test positif est supérieure ou égale à $0{,}99$.
   3. On résout l'inéquation $p_n\geqslant0{,}99$, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}p_n\geqslant0{,}99&\iff&0{,}55^n\leqslant0{,}01\\
      &\iff&n\ln(0{,}55)\leqslant\ln(0{,}01)\\
      &\iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}55)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}55)$, qui est négatif.

      Or $\dfrac{\ln(0{,}01)}{\ln(0{,}55)}\approx7{,}7$ : le programme renvoie $8$.

      *Vérification :* $p_7\approx0{,}985$ est plus petit que $0{,}99$, et $p_8\approx0{,}992$ est plus grand.
