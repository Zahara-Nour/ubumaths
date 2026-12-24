**Partie A**

1. L'énoncé donne $P(A)=0{,}6$, $P_A(B)=0{,}3$ et $P_{\overline{A}}(B)=0{,}4$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.6
     B:0.3
     \overline{B}:0.7
   \overline{A}:0.4
     B:0.4
     \overline{B}:0.6
   ```
2. On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P\left(\overline{A}\cap\overline{B}\right)&=&P\left(\overline{A}\right)\times P_{\overline{A}}\left(\overline{B}\right)\\
   &=&0{,}4\times0{,}6\\
   &=&0{,}24.\end{array}$$

   **Interprétation :** la probabilité que la personne ne chute à aucune des deux séances est égale à $0{,}24$.
3. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(B)&=&P(A\cap B)+P\left(\overline{A}\cap B\right)\\
   &=&0{,}6\times0{,}3+0{,}4\times0{,}4\\
   &=&0{,}18+0{,}16\\
   &=&0{,}34.\end{array}$$
4. On cherche la probabilité de $\overline{A}$ sachant $\overline{B}$. Or $P\left(\overline{B}\right)=1-P(B)=1-0{,}34=0{,}66$, donc :

   $$P_{\overline{B}}\left(\overline{A}\right)=\dfrac{P\left(\overline{A}\cap\overline{B}\right)}{P\left(\overline{B}\right)}=\dfrac{0{,}24}{0{,}66}\approx0{,}364.$$
5.
   1. Choisir une personne est une épreuve de Bernoulli : le succès est « la personne ne chute à aucune des deux séances », de probabilité $0{,}24$.

      On répète cette épreuve 100 fois. Le choix est assimilé à un tirage avec remise, donc les épreuves sont identiques et indépendantes. La variable $X$ compte les succès : elle suit la loi binomiale de paramètres $n=100$ et $p=0{,}24$.
   2. L'évènement contraire de « au moins 20 » est « au plus 19 ». À la calculatrice :

      $$P(X\geqslant20)=1-P(X\leqslant19)\approx0{,}855.$$
   3. Pour une loi binomiale, $E(X)=np$, donc :

      $$E(X)=100\times0{,}24=24.$$

      **Interprétation :** en moyenne, sur un échantillon de 100 personnes ayant souscrit à la formule, 24 ne chutent à aucune des deux séances.

**Partie B**

1. Par linéarité de l'espérance :

   $$E(T)=E(T_1)+E(T_2)=40+60=100.$$

   **Interprétation :** une personne venue un week-end au centre attend en moyenne 100 minutes au total sur les deux jours.
2. La variance est le carré de l'écart-type : $V(T_1)=10^2=100$ et $V(T_2)=16^2=256$.

   Les variables $T_1$ et $T_2$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

   $$V(T)=V(T_1)+V(T_2)=100+256=356.$$
3. L'intervalle $]60\,;\,140[$ est centré en $100=E(T)$, et chacune de ses bornes est à la distance $40$ du centre. Donc :

   $$P(60<T<140)=P\left(\left|T-100\right|<40\right)$$

   L'inégalité de Bienaymé-Tchebychev, avec $\delta=40$, donne une majoration de la probabilité de l'évènement contraire :

   $$P\left(\left|T-100\right|\geqslant40\right)\leqslant\dfrac{V(T)}{40^2}$$

   Or $\dfrac{V(T)}{40^2}=\dfrac{356}{1\,600}=0{,}2225$. On en déduit :

   $$P(60<T<140)\geqslant1-0{,}2225=0{,}7775$$

   La probabilité que le temps total d'attente soit strictement compris entre 60 et 140 minutes est donc bien supérieure à $0{,}77$.
