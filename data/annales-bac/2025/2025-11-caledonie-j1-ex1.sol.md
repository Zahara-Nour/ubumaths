1. Le sac contient 1 boule A sur 4, donc $P(A)=\dfrac{1}{4}=0{,}25$ et $P\left(\overline{A}\right)=0{,}75$.

   Dans l'urne A, 3 billets sur 5 sont des billets de 50 euros : $P_A(C)=\dfrac{3}{5}=0{,}6$. Dans l'urne B, c'est 1 billet sur 4 : $P_{\overline{A}}(C)=\dfrac{1}{4}=0{,}25$.

   Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.25
     C:0.6
     \overline{C}:0.4
   \overline{A}:0.75
     C:0.25
     \overline{C}:0.75
   ```
2. On cherche la probabilité de $A\cap C$ :

   $$P(A\cap C)=P(A)\times P_A(C)=0{,}25\times0{,}6=0{,}15.$$
3. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(C)&=&P(A\cap C)+P\left(\overline{A}\,\cap\,C\right)\\
   &=&0{,}15+0{,}75\times0{,}25\\
   &=&0{,}15+0{,}1875\\
   &=&0{,}3375.\end{array}$$
4. L'évènement $\overline{C}$ est « le joueur obtient un billet de 10 euros ». L'évènement $\overline{A}$ est « le joueur obtient une boule avec la lettre B ». On cherche donc la probabilité de $\overline{A}$ sachant $\overline{C}$.

   D'une part, $P\left(\overline{C}\right)=1-0{,}3375=0{,}6625$. D'autre part :

   $$P\left(\overline{A}\,\cap\,\overline{C}\right)=0{,}75\times0{,}75=0{,}5625$$

   Donc :

   $$P_{\overline{C}}\left(\overline{A}\right)=\dfrac{0{,}5625}{0{,}6625}\approx0{,}849$$

   Cette probabilité est supérieure à $0{,}8$ : **l'affirmation est vraie.**
5. La variable aléatoire $X_1$ prend deux valeurs, $50$ et $10$. Sa loi est :

   | $k$ | $10$ | $50$ |
   | --- | --- | --- |
   | $P(X_1=k)$ | $0{,}6625$ | $0{,}3375$ |

   **Espérance :**

   $$\begin{array}{rcl}E(X_1)&=&10\times0{,}6625+50\times0{,}3375\\
   &=&6{,}625+16{,}875\\
   &=&23{,}5.\end{array}$$

   **Variance :** on utilise la formule $V(X_1)=E\left(X_1^2\right)-E(X_1)^2$. D'abord :

   $$\begin{array}{rcl}E\left(X_1^2\right)&=&10^2\times0{,}6625+50^2\times0{,}3375\\
   &=&66{,}25+843{,}75\\
   &=&910\end{array}$$

   Donc :

   $$V(X_1)=910-23{,}5^2=910-552{,}25=357{,}75.$$
6.
   1. La boule et le billet ont été remis : la deuxième partie se joue dans les mêmes conditions que la première. $X_2$ suit donc la même loi que $X_1$, et $E(X_2)=23{,}5$. Par linéarité de l'espérance :

      $$\begin{array}{rcl}E(Y)&=&E(X_1)+E(X_2)\\
      &=&23{,}5+23{,}5\\
      &=&47.\end{array}$$
   2. Comme la boule et le billet ont été remis, le résultat de la première partie n'a pas d'influence sur la deuxième : les variables aléatoires $X_1$ et $X_2$ sont indépendantes. Or la variance d'une somme de variables aléatoires indépendantes est la somme de leurs variances, donc $V(Y)=V(X_1)+V(X_2)$.
7. Les variables aléatoires $X_1$, $X_2$, …, $X_{100}$ suivent toutes la même loi et sont indépendantes.

   Par linéarité de l'espérance :

   $$E(Z)=100\times23{,}5=2\,350$$

   Par indépendance, les variances s'ajoutent :

   $$V(Z)=100\times357{,}75=35\,775$$

   Le centre de l'intervalle $]1\,950\,;\,2\,750[$ est $2\,350$, c'est-à-dire $E(Z)$. Ses bornes sont à la distance $400$ de ce centre. Dire que $Z$ appartient à cet intervalle, c'est donc dire que $\left|Z-2\,350\right|<400$.

   On applique l'inégalité de Bienaymé-Tchebychev à $Z$, avec $\delta=400$ :

   $$P\left(\left|Z-2\,350\right|\geqslant400\right)\leqslant\dfrac{35\,775}{400^2}$$

   Or $\dfrac{35\,775}{400^2}\approx0{,}224$, donc cette probabilité est inférieure à $0{,}25$. En passant à l'évènement contraire :

   $$P\left(\left|Z-2\,350\right|<400\right)\geqslant1-0{,}25=0{,}75$$

   La probabilité que $Z$ appartienne à l'intervalle $]1\,950\,;\,2\,750[$ est bien supérieure ou égale à $0{,}75$.
