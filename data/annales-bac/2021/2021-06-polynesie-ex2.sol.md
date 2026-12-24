1. L'énoncé donne $P(M)=0{,}07$, $P_M\left(\overline{T}\right)=0{,}2$ et $P_{\overline{M}}(T)=0{,}01.$ Sur chaque nœud, la somme des probabilités des branches vaut $1.$

   ```probtree
   M:0.07
     T:0.8
     \overline{T}:0.2
   \overline{M}:0.93
     T:0.01
     \overline{T}:0.99
   ```
2.
   1. On cherche la probabilité de $M\,\cap\,T$ :

      $$\begin{array}{rcl}P(M\,\cap\,T)&=&P(M)\times P_M(T)\\
      &=&0{,}07\times0{,}8\\
      &=&0{,}056.\end{array}$$
   2. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(T)&=&P(M\,\cap\,T)+P\left(\overline{M}\,\cap\,T\right)\\
      &=&0{,}056+0{,}93\times0{,}01\\
      &=&0{,}056+0{,}0093\\
      &=&0{,}0653.\end{array}$$
3. On cherche la probabilité de $M$ sachant $T$ :

   $$P_T(M)=\dfrac{P(M\,\cap\,T)}{P(T)}=\dfrac{0{,}056}{0{,}0653}\approx0{,}86.$$

   Une personne dont le test est positif est infectée avec une probabilité d'environ $0{,}86.$
4.
   1. On répète 10 fois, de façon indépendante puisque le prélèvement est assimilé à un tirage avec remise, une même épreuve à deux issues : le test de la personne est positif, avec la probabilité $0{,}0653$, ou il ne l'est pas. La variable aléatoire $X$ compte les tests positifs.

      Donc $X$ suit la loi binomiale de paramètres $n=10$ et $p=0{,}0653.$
   2. On cherche $P(X=2).$ Un test n'est pas positif avec la probabilité $1-0{,}0653=0{,}9347.$ Donc :

      $$P(X=2)=\dbinom{10}{2}\times0{,}0653^2\times0{,}9347^8$$

      À la calculatrice, $P(X=2)\approx0{,}11.$
5. On note $n$ le nombre de personnes testées. L'évènement contraire de « au moins une personne a un test positif » est « aucune personne n'a un test positif », de probabilité $0{,}9347^n.$ La probabilité étudiée est donc $1-0{,}9347^n.$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{l}1-0{,}9347^n>0{,}99\\
   \iff0{,}9347^n<0{,}01\\
   \iff n\ln(0{,}9347)<\ln(0{,}01)\\
   \iff n>\dfrac{\ln(0{,}01)}{\ln(0{,}9347)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}9347)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}9347)}\approx68{,}2.$ Il faut donc tester **au minimum 69 personnes**.
