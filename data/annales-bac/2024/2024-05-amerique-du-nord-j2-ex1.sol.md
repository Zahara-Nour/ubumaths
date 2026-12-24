**Partie A**

1. L'énoncé donne $p(N)=0{,}2286$, $p_N(R)=0{,}0808$ et $p_{\overline{N}}(R)=0{,}0127$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   N:0.2286
     R:0.0808
     \overline{R}:0.9192
   \overline{N}:0.7714
     R:0.0127
     \overline{R}:0.9873
   ```
2. On cherche la probabilité de $N\cap R$ :

   $$\begin{array}{rcl}p(N\cap R)&=&p(N)\times p_N(R)\\
   &=&0{,}2286\times0{,}0808\\
   &=&0{,}018\,470\,88\\
   &\approx&0{,}0185.\end{array}$$
3. Les évènements $N$ et $\overline{N}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$p(R)=p(N\cap R)+p\left(\overline{N}\,\cap\,R\right)$$

   Or $p\left(\overline{N}\,\cap\,R\right)=0{,}7714\times0{,}0127=0{,}009\,796\,78$. Donc :

   $$\begin{array}{rcl}p(R)&=&0{,}018\,470\,88+0{,}009\,796\,78\\
   &=&0{,}028\,267\,66\\
   &\approx&0{,}0283.\end{array}$$
4. On cherche la probabilité de $N$ sachant $R$. On garde les valeurs non arrondies dans le calcul :

   $$p_R(N)=\dfrac{p(N\cap R)}{p(R)}=\dfrac{0{,}018\,470\,88}{0{,}028\,267\,66}$$

   Donc $p_R(N)\approx0{,}6534$.

**Partie B**

1. On choisit 500 véhicules, chacun neuf avec la probabilité $0{,}65$ : $X$ suit la loi binomiale de paramètres $n=500$ et $p=0{,}65$.
2. À la calculatrice, $p(X=325)\approx0{,}0374$.
3. On passe par l'évènement contraire : $p(X\geqslant325)=1-p(X\leqslant324)$. À la calculatrice :

   $$p(X\geqslant325)\approx0{,}5206.$$

   **Interprétation :** la probabilité qu'au moins 325 des 500 véhicules hybrides rechargeables choisis soient neufs est d'environ $0{,}5206$, soit un peu plus d'une chance sur deux.

**Partie C**

1. La probabilité qu'un véhicule choisi soit d'occasion est $1-0{,}65=0{,}35$. Le choix est assimilé à un tirage avec remise : les $n$ choix sont indépendants. Donc :

   $$p_n=0{,}35^n.$$
2. L'évènement contraire de « au moins un véhicule est neuf » est « tous les véhicules sont d'occasion ». Donc $q_n=1-p_n=1-0{,}35^n$.

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}q_n\geqslant0{,}9999&\iff&0{,}35^n\leqslant0{,}0001\\
   &\iff&n\ln(0{,}35)\leqslant\ln(0{,}0001)\\
   &\iff&n\geqslant\dfrac{\ln(0{,}0001)}{\ln(0{,}35)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}35)$, qui est négatif.

   Or $\dfrac{\ln(0{,}0001)}{\ln(0{,}35)}\approx8{,}8$. La plus petite valeur de $n$ est donc $9$.
