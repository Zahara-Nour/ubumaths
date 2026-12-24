**Partie A**

1. Les autres abonnés ont choisi « Classique » : $P(C)=1-0{,}25-0{,}15=0{,}6$. Les abonnés « Étudiant » ont activé l'option à $45\,\%$, les abonnés « Classique » à $30\,\%$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   E:0.25
     H:0.45
     \overline{H}:0.55
   C:0.6
     H:0.3
     \overline{H}:0.7
   F:0.15
     H:\;
     \overline{H}:\;
   ```
2. On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P(E\,\cap\,H)&=&P(E)\times P_E(H)\\
   &=&0{,}25\times0{,}45\\
   &=&0{,}1125.\end{array}$$
3. Les évènements $E$, $C$ et $F$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(H)=P(E\,\cap\,H)+P(C\,\cap\,H)+P(F\,\cap\,H)$$

   On sait que $P(E\,\cap\,H)=0{,}1125$. De même, $P(C\,\cap\,H)=0{,}6\times0{,}3=0{,}18$. Enfin, l'énoncé donne directement $P(F\,\cap\,H)=0{,}12$. Donc :

   $$P(H)=0{,}1125+0{,}18+0{,}12=0{,}4125.$$
4. On cherche la probabilité de $E$ sachant $H$ :

   $$P_H(E)=\dfrac{P(E\,\cap\,H)}{P(H)}=\dfrac{0{,}1125}{0{,}4125}\approx0{,}273.$$

**Partie B**

1. On répète 8 fois, de façon indépendante, la même épreuve, dont le succès « l'abonné a activé l'option » a pour probabilité $0{,}4125$. La variable aléatoire $X$ suit donc la loi binomiale de paramètres $n=8$ et $p=0{,}4125$.
2. On cherche $P(X=0)$. Chaque abonné n'a pas activé l'option avec la probabilité $1-0{,}4125=0{,}5875$, donc :

   $$P(X=0)=0{,}5875^8\approx0{,}014.$$
3.
   1. L'évènement contraire de « au moins un abonné a activé l'option » est « aucun des $n$ abonnés n'a activé l'option ». Les choix sont indépendants, donc cet évènement contraire a pour probabilité $0{,}5875^n$. Ainsi :

      $$q_n=1-0{,}5875^n.$$
   2. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{l}q_n\geqslant0{,}999\\
      \iff0{,}5875^n\leqslant0{,}001\\
      \iff n\ln(0{,}5875)\leqslant\ln(0{,}001)\\
      \iff n\geqslant\dfrac{\ln(0{,}001)}{\ln(0{,}5875)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}5875)$, qui est négatif.

      Or $\dfrac{\ln(0{,}001)}{\ln(0{,}5875)}\approx12{,}99$. La plus petite valeur de $n$ est donc $13$.

**Partie C**

1. Sans l'option, un abonné paie 5, 10 ou 16 euros. Avec l'option, il paie 2 euros de plus : 7, 12 ou 18 euros. Les six valeurs possibles de $Y$ sont donc 5, 7, 10, 12, 16 et 18.
2. Chaque valeur correspond à un type d'abonnement, avec ou sans l'option.

   **Avec l'option.** Les probabilités ont été calculées dans la partie A : $P(Y=7)=P(E\,\cap\,H)=0{,}1125$, puis $P(Y=12)=P(C\,\cap\,H)=0{,}18$ et $P(Y=18)=P(F\,\cap\,H)=0{,}12$.

   **Sans l'option.** On cherche les probabilités de $E\,\cap\;\overline{H}$, de $C\,\cap\;\overline{H}$ et de $F\,\cap\;\overline{H}$. Pour la dernière, on retire $P(F\,\cap\,H)$ de $P(F)$ :

   $$\begin{array}{rcl}P(Y=5)&=&0{,}25\times0{,}55=0{,}1375\\
   P(Y=10)&=&0{,}6\times0{,}7=0{,}42\\
   P(Y=16)&=&0{,}15-0{,}12=0{,}03\end{array}$$

   La loi de $Y$ est donc :

   | $y_i$ | $P(Y=y_i)$ |
   | :---: | :---: |
   | $5$ | $0{,}1375$ |
   | $7$ | $0{,}1125$ |
   | $10$ | $0{,}42$ |
   | $12$ | $0{,}18$ |
   | $16$ | $0{,}03$ |
   | $18$ | $0{,}12$ |

   *Vérification :* la somme des six probabilités vaut bien $1$.
3. On multiplie chaque valeur par sa probabilité, puis on ajoute :

   $$\begin{array}{rcl}E(Y)&=&5\times0{,}1375+7\times0{,}1125\\
   &&+\,10\times0{,}42+12\times0{,}18\\
   &&+\,16\times0{,}03+18\times0{,}12\\
   &=&10{,}475.\end{array}$$

   **Interprétation :** sur un grand nombre d'abonnés, le montant payé chaque mois est en moyenne d'environ 10,48 euros par abonné.
4. À la calculatrice, $V(Y)\approx13{,}70$.
5.
   1. La variance est le carré de l'écart-type : $V(Z)=2^2=4$.
   2. L'intervalle $]6\,;\,12[$ est centré en $9$, qui est l'espérance de $Z$. Dire que $6<Z<12$ revient donc à dire que $|Z-9|<3$. L'évènement contraire est $|Z-9|\geqslant3$.

      On applique l'inégalité de Bienaymé-Tchebychev à $Z$, avec $\delta=3$ :

      $$P\left(|Z-9|\geqslant3\right)\leqslant\dfrac{V(Z)}{3^2}=\dfrac{4}{9}$$

      On passe à l'évènement contraire :

      $$P(6<Z<12)\geqslant1-\dfrac{4}{9}=\dfrac{5}{9}$$

      Or $\dfrac{5}{9}\approx0{,}56$, plus grand que $0{,}5$ : **l'affirmation du responsable est justifiée**.
