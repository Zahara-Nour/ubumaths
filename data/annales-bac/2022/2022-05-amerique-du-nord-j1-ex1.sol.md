1.
   1. D'après l'énoncé, $P(V)=\tfrac{2}{3}$, $P_V(R)=\tfrac{1}{50}$ et $P_{\overline{V}}(R)=\tfrac{1}{10}$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

      ```probtree
      V:2/3
        R:1/50
        \overline{R}:49/50
      \overline{V}:1/3
        R:1/10
        \overline{R}:9/10
      ```
   2. Les évènements $V$ et $\overline{V}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(R)&=&P(V\cap R)+P\left(\overline{V}\,\cap\,R\right)\\
      \;\\
      &=&\dfrac{2}{3}\times\dfrac{1}{50}+\dfrac{1}{3}\times\dfrac{1}{10}\\
      \;\\
      &=&\dfrac{2}{150}+\dfrac{5}{150}=\dfrac{7}{150}.\end{array}$$
   3. On cherche la probabilité de $V$ sachant $R$ :

      $$P_R(V)=\dfrac{P(V\cap R)}{P(R)}$$

      On a vu que $P(V\cap R)=\dfrac{2}{150}$, donc :

      $$P_R(V)=\dfrac{2}{150}\times\dfrac{150}{7}=\dfrac{2}{7}.$$
2.
   1. Chaque jour, Paul prend son vélo (succès) avec la probabilité $\dfrac{2}{3}$, ou ne le prend pas. On répète 20 fois cette épreuve de Bernoulli, et les choix des différents jours sont indépendants. $X$ compte le nombre de succès : $X$ suit donc la loi binomiale de paramètres $n=20$ et $p=\dfrac{2}{3}$.
   2. On cherche $P(X=10)$ :

      $$P(X=10)=\binom{20}{10}\left(\dfrac{2}{3}\right)^{10}\left(\dfrac{1}{3}\right)^{10}$$

      À la calculatrice, $P(X=10)\approx0{,}054$.
   3. « Au moins 10 jours » se traduit par $X\geqslant10$. L'évènement contraire est $X\leqslant9$, donc :

      $$P(X\geqslant10)=1-P(X\leqslant9)$$

      À la calculatrice, $P(X\geqslant10)\approx0{,}962$.
   4. Le nombre moyen de jours est l'espérance de $X$. Comme $X$ suit une loi binomiale :

      $$E(X)=np=20\times\dfrac{2}{3}=\dfrac{40}{3}\approx13{,}3.$$

      Sur une période de 20 jours, Paul prend donc son vélo 13 jours en moyenne.
3. L'espérance de $T$ est la somme des produits $k\times P(T=k)$ :

   $$\begin{array}{rcl}E(T)&=&10\times0{,}14+11\times0{,}13\\
   &&+\;12\times0{,}13+13\times0{,}12\\
   &&+\;14\times0{,}12+15\times0{,}11\\
   &&+\;16\times0{,}10+17\times0{,}08\\
   &&+\;18\times0{,}07\\
   &=&13{,}5.\end{array}$$

   **Interprétation :** sur un grand nombre de trajets en voiture, Paul met en moyenne 13,5 minutes, c'est-à-dire 13 minutes et 30 secondes, pour se rendre à la gare.
