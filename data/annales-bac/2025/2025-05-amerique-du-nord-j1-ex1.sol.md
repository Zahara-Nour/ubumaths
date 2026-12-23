**Partie A**

1. Le reste des connexions passe par le serveur C : $P(C)=1-0{,}25-0{,}15=0{,}6$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.25
     S:0.9
     \overline{S}:0.1
   B:0.15
     S:0.8
     \overline{S}:0.2
   C:0.6
     S:0.85
     \overline{S}:0.15
   ```
2. On cherche la probabilité de $B\cap S$ :

   $$P(B\cap S)=P(B)\times P_B(S)=0{,}15\times0{,}8=0{,}12.$$
3. De même :

   $$P\left(C\cap\overline{S}\right)=P(C)\times P_C\left(\overline{S}\right)=0{,}6\times0{,}15=0{,}09.$$

   **Interprétation :** 9 % des connexions passent par le serveur C et sont instables.
4. Les évènements $A$, $B$ et $C$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(S)&=&P(A\cap S)+P(B\cap S)+P(C\cap S)\\
   &=&0{,}25\times0{,}9+0{,}12+0{,}6\times0{,}85\\
   &=&0{,}225+0{,}12+0{,}51\\
   &=&0{,}855.\end{array}$$
5. On cherche la probabilité de $B$ sachant $S$ :

   $$P_S(B)=\dfrac{P(B\cap S)}{P(S)}=\dfrac{0{,}12}{0{,}855}\approx0{,}140.$$

**Partie B**

1.
   1. L'échantillon compte 50 connexions, chacune instable avec la probabilité $0{,}145$ : $X$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}145$.
   2. « Au plus huit » se traduit par $X\leqslant8$. À la calculatrice, $P(X\leqslant8)\approx0{,}704$.
2.
   1. L'évènement contraire de « au moins une connexion est instable » est « aucune connexion n'est instable », c'est-à-dire $X_n=0$. Chaque connexion est stable avec la probabilité $1-0{,}145=0{,}855$, donc :

      $$p_n=1-P(X_n=0)=1-0{,}855^n.$$
   2. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}p_n\geqslant0{,}99&\iff&0{,}855^n\leqslant0{,}01\\
      &\iff&n\ln(0{,}855)\leqslant\ln(0{,}01)\\
      &\iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}855)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}855)$, qui est négatif.

      Or $\dfrac{\ln(0{,}01)}{\ln(0{,}855)}\approx29{,}4$. La plus petite valeur de $n$ est donc $30$.
3.
   1. $X_n$ suit une loi binomiale, donc $E(X_n)=0{,}145\,n$. Par linéarité de l'espérance :

      $$E(F_n)=\dfrac{1}{n}E(X_n)=\dfrac{0{,}145\,n}{n}=0{,}145.$$
   2. On applique l'inégalité de Bienaymé-Tchebychev à $F_n$, avec $\delta=0{,}1$ :

      $$P\left(\left|F_n-E(F_n)\right|\geqslant\delta\right)\leqslant\dfrac{V(F_n)}{\delta^2}$$

      Ici $\dfrac{V(F_n)}{\delta^2}=\dfrac{0{,}123\,975}{n\times0{,}1^2}=\dfrac{12{,}3975}{n}$, et $12{,}3975\leqslant12{,}5$. Donc :

      $$P\left(\left|F_n-0{,}145\right|\geqslant0{,}1\right)\leqslant\dfrac{12{,}5}{n}.$$
   3. Pour $n=1000$, l'inégalité précédente donne :

      $$P\left(\left|F_{1000}-0{,}145\right|\geqslant0{,}1\right)\leqslant\dfrac{12{,}5}{1000}=0{,}0125.$$

      Si les serveurs fonctionnent normalement, la fréquence des connexions instables s'écarte donc de $0{,}145$ d'au moins $0{,}1$ avec une probabilité d'au plus 1,25 %.

      Or l'écart observé est $0{,}3-0{,}145=0{,}155$, plus grand que $0{,}1$. Un tel écart est très peu probable en fonctionnement normal : **le responsable a raison de soupçonner un dysfonctionnement**, même si ce n'est pas une certitude.
