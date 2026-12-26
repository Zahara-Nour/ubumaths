1. L'énoncé donne $P(I)=0{,}6$, $P(M)=0{,}3$, $P(G)=0{,}1$, ainsi que $P_I(S)=0{,}75$, $P_M(S)=0{,}9$ et $P_G(S)=0{,}8$. À partir de chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   I:0.6
     S:0.75
     \overline{S}:0.25
   M:0.3
     S:0.9
     \overline{S}:0.1
   G:0.1
     S:0.8
     \overline{S}:0.2
   ```
2. On cherche la probabilité de $I\cap S$ :

   $$P(I\cap S)=P(I)\times P_I(S)=0{,}6\times0{,}75=0{,}45.$$

   La probabilité que le client ait acheté sur internet et soit satisfait est $0{,}45$.
3. Les évènements $I$, $M$ et $G$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(S)&=&P(I\cap S)+P(M\cap S)+P(G\cap S)\\
   &=&0{,}45+0{,}3\times0{,}9+0{,}1\times0{,}8\\
   &=&0{,}45+0{,}27+0{,}08\\
   &=&0{,}8.\end{array}$$
4. On cherche la probabilité de $I$ sachant $S$ :

   $$P_S(I)=\dfrac{P(I\cap S)}{P(S)}=\dfrac{0{,}45}{0{,}8}=0{,}5625$$

   La probabilité cherchée est environ $0{,}563$.
5.
   1. Interroger un client est une épreuve de Bernoulli : le succès « le client est satisfait » a la probabilité $P(S)=0{,}8$. Le choix des 30 clients est assimilé à un tirage avec remise : on répète 30 fois cette épreuve, de façon identique et indépendante. La variable aléatoire $X$ compte les succès.

      Donc $X$ suit la loi binomiale de paramètres $n=30$ et $p=0{,}8$.
   2. « Au moins 25 clients sont satisfaits » se traduit par $X\geqslant25$, évènement contraire de $X\leqslant24$ :

      $$P(X\geqslant25)=1-P(X\leqslant24)$$

      À la calculatrice, on obtient $P(X\geqslant25)\approx0{,}428$.
6. On note $n$ la taille de l'échantillon. Le nombre de clients satisfaits suit alors la loi binomiale de paramètres $n$ et $0{,}8$.

   L'évènement contraire de « au moins un client n'est pas satisfait » est « les $n$ clients sont satisfaits », de probabilité $0{,}8^n$. On cherche donc le plus petit entier $n$ tel que $1-0{,}8^n>0{,}99$. La fonction $\ln$ est strictement croissante sur $]0\,;\,+\infty[$ :

   $$\begin{array}{rcl}1-0{,}8^n>0{,}99&\iff&0{,}8^n<0{,}01\\
   &\iff&n\ln(0{,}8)<\ln(0{,}01)\\
   &\iff&n>\dfrac{\ln(0{,}01)}{\ln(0{,}8)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}8)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}8)}\approx20{,}6$. Il faut donc contacter au moins **21 clients**.
7.
   1. Par linéarité de l'espérance :

      $$E(T)=E(T_1)+E(T_2)=4+3=7.$$

      Les variables aléatoires $T_1$ et $T_2$ sont indépendantes, donc leurs variances s'additionnent :

      $$V(T)=V(T_1)+V(T_2)=2+1=3.$$
   2. On cherche à minorer $P(5\leqslant T\leqslant9)$.

      La variable $T$ ne prend que des valeurs entières. L'évènement $5\leqslant T\leqslant9$ est donc le même que $4<T<10$, c'est-à-dire $|T-7|<3$. Son évènement contraire est $|T-7|\geqslant3$.

      On applique l'inégalité de Bienaymé-Tchebychev à $T$, avec $E(T)=7$, $V(T)=3$ et $\delta=3$ :

      $$P(|T-7|\geqslant3)\leqslant\dfrac{V(T)}{3^2}=\dfrac{3}{9}=\dfrac{1}{3}$$

      Donc :

      $$P(5\leqslant T\leqslant9)=1-P(|T-7|\geqslant3)\geqslant\dfrac{2}{3}$$

      La probabilité que le client reçoive son téléviseur entre 5 et 9 jours après sa commande est bien supérieure ou égale à $\dfrac{2}{3}$.
