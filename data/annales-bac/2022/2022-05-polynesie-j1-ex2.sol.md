1. D'après l'énoncé, $P(M)=0{,}07$, $P_M\left(\overline{T}\right)=0{,}2$ et $P_{\overline{M}}(T)=0{,}01$. Sur chaque nœud, la somme des probabilités des branches est égale à 1 :

   ```probtree
   M:0.07
     T:0.8
     \overline{T}:0.2
   \overline{M}:0.93
     T:0.01
     \overline{T}:0.99
   ```

   On en déduit :

   $$\begin{array}{rcl}P(M\cap T)&=&P(M)\times P_M(T)\\
   &=&0{,}07\times0{,}8\\
   &=&0{,}056.\end{array}$$
2. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(M\cap T)+P\left(\overline{M}\,\cap\,T\right)\\
   &=&0{,}056+0{,}93\times0{,}01\\
   &=&0{,}056+0{,}0093\\
   &=&0{,}0653.\end{array}$$
3. Lors d'un dépistage, on connaît le résultat du test, mais on ne sait pas si la personne est malade : c'est ce que l'on cherche à savoir. Il est donc plus pertinent de connaître $P_T(M)$, la probabilité que la personne soit malade sachant que son test est positif.
4. On cherche la probabilité de $M$ sachant $T$ :

   $$P_T(M)=\dfrac{P(M\cap T)}{P(T)}=\dfrac{0{,}056}{0{,}0653}\approx0{,}86.$$
5.
   1. On répète 10 fois, de façon identique et indépendante, l'épreuve de Bernoulli qui consiste à tester une personne. Le succès est « le test est positif », de probabilité $0{,}0653$. La variable aléatoire $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=10$ et $p=0{,}0653$.
   2. On calcule $P(X=2)$ :

      $$P(X=2)=\dbinom{10}{2}\times0{,}0653^2\times0{,}9347^8$$

      À la calculatrice, $P(X=2)\approx0{,}11$.
6. On note $n$ le nombre de personnes testées. Le nombre de tests positifs suit alors la loi binomiale de paramètres $n$ et $0{,}0653$. L'évènement contraire de « au moins un test est positif » est « aucun test n'est positif », de probabilité $(1-0{,}0653)^n=0{,}9347^n$.

   On cherche donc le plus petit entier $n$ tel que $1-0{,}9347^n>0{,}99$. On utilise la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{l}1-0{,}9347^n>0{,}99\\
   \iff0{,}9347^n<0{,}01\\
   \iff n\ln(0{,}9347)<\ln(0{,}01)\\
   \iff n>\dfrac{\ln(0{,}01)}{\ln(0{,}9347)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}9347)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}9347)}\approx68{,}2$. Il faut donc tester au minimum **69 personnes**.
