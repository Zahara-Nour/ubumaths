**Partie A**

1.
   1. L'énoncé donne $P(R)=0{,}6$ et $P_R(F)=0{,}47$. Sur chaque nœud, la somme des probabilités des branches vaut $1$, donc $P\left(\overline{R}\right)=0{,}4$ et $P_R\left(\overline{F}\right)=0{,}53$.

      ```probtree
      R:0.6
        F:0.47
        \overline{F}:0.53
      \overline{R}:0.4
        F:\;
        \overline{F}:\;
      ```
   2. On cherche la probabilité de $R\cap F$ :

      $$\begin{array}{rcl}P(R\cap F)&=&P(R)\times P_R(F)\\
      &=&0{,}6\times0{,}47\\
      &=&0{,}282.\end{array}$$
   3. Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$P(F)=P(R\cap F)+P\left(\overline{R}\,\cap F\right)$$

      Or $P(F)=0{,}38$, donc $P\left(\overline{R}\,\cap F\right)=0{,}38-0{,}282=0{,}098$. On en déduit :

      $$P_{\overline{R}}(F)=\dfrac{P\left(\overline{R}\,\cap F\right)}{P\left(\overline{R}\right)}=\dfrac{0{,}098}{0{,}4}=0{,}245.$$
   4. On cherche la probabilité de $R$ sachant $F$ :

      $$P_F(R)=\dfrac{P(R\cap F)}{P(F)}=\dfrac{0{,}282}{0{,}38}\approx0{,}742$$

      Parmi les clients qui ont acheté la carte de fidélité, environ $74{,}2\,\%$ sont des clients réguliers. C'est moins de $80\,\%$ : **l'affirmation du directeur est inexacte**.
2.
   1. On répète 20 fois, de manière indépendante, la même épreuve à deux issues : le client a acheté la carte de fidélité, avec la probabilité $0{,}38$, ou non. La variable $X$ compte le nombre de clients qui ont acheté la carte. Elle suit donc la loi binomiale de paramètres $n=20$ et $p=0{,}38$.
   2. « Au moins 5 clients » se traduit par $X\geqslant5$. L'évènement contraire est $X\leqslant4$. À la calculatrice :

      $$P(X\geqslant5)=1-P(X\leqslant4)\approx0{,}927.$$

**Partie B**

1. $X_2$ suit la loi binomiale de paramètres $1\,000$ et $0{,}47$, donc :

   $$E(X_2)=1\,000\times0{,}47=470.$$

   **Interprétation :** sur un grand nombre d'échantillons de $1\,000$ clients réguliers, il y a en moyenne 470 clients par échantillon qui ont acheté la carte de fidélité.
2. $Y$ est le total des montants offerts aux $1\,000$ clients. En le divisant par $1\,000$, on obtient $Z$, qui modélise **le montant moyen, en euros, offert par client de l'échantillon**.

   **Espérance.** Par linéarité de l'espérance, $E(Y_2)=50\,E(X_2)=50\times470=23\,500$. Toujours par linéarité :

   $$\begin{array}{rcl}E(Y)&=&E(Y_1)+E(Y_2)\\
   &=&30\,000+23\,500\\
   &=&53\,500\end{array}$$

   Donc $E(Z)=\dfrac{E(Y)}{1\,000}=\dfrac{53\,500}{1\,000}=53{,}5$.

   **Variance.** La variance d'une loi binomiale est $np(1-p)$, donc :

   $$V(X_2)=1\,000\times0{,}47\times0{,}53=249{,}1$$

   Pour tout réel $a$, $V(aX)=a^2\,V(X)$. Donc $V(Y_2)=50^2\times249{,}1=622\,750$.

   Les variables $Y_1$ et $Y_2$ sont indépendantes, donc leurs variances s'ajoutent :

   $$\begin{array}{rcl}V(Y)&=&V(Y_1)+V(Y_2)\\
   &=&100\,000+622\,750\\
   &=&722\,750\end{array}$$

   Donc $V(Z)=\dfrac{V(Y)}{1\,000^2}=\dfrac{722\,750}{1\,000\,000}=0{,}722\,75$.
3. On remarque que $51{,}7=53{,}5-1{,}8$ et que $55{,}3=53{,}5+1{,}8$. L'évènement $51{,}7<Z<55{,}3$ équivaut à $\left|Z-53{,}5\right|<1{,}8$. Son évènement contraire est $\left|Z-53{,}5\right|\geqslant1{,}8.$

   On applique l'inégalité de Bienaymé-Tchebychev à $Z$, avec $\delta=1{,}8$ :

   $$P\left(\left|Z-53{,}5\right|\geqslant1{,}8\right)\leqslant\dfrac{0{,}722\,75}{1{,}8^2}$$

   Or $\dfrac{0{,}722\,75}{1{,}8^2}\approx0{,}223$, donc cette probabilité est inférieure à $0{,}224$. On passe à l'évènement contraire :

   $$P(51{,}7<Z<55{,}3)\geqslant1-0{,}224$$

   Comme $1-0{,}224=0{,}776$, la probabilité que $Z$ soit strictement compris entre $51{,}7$ euros et $55{,}3$ euros est bien supérieure à $0{,}75$.
