1.
   1. Le stage a été suivi par $25\,\%$ des salariés, donc $P(S)=0{,}25$.
   2. L'énoncé donne $P(F)=0{,}52$ et $P_F(S)=0{,}4$. On en déduit $P\left(\overline{F}\right)=1-0{,}52=0{,}48$ et $P_F\left(\overline{S}\right)=1-0{,}4=0{,}6$.

      ```probtree
      F:0.52
        S:0.4
        \overline{S}:0.6
      \overline{F}:0.48
        S:\;
        \overline{S}:\;
      ```
   3. La probabilité cherchée est celle de $F\cap S$ :

      $$\begin{array}{rcl}P(F\cap S)&=&P(F)\times P_F(S)\\
      &=&0{,}52\times0{,}4\\
      &=&0{,}208.\end{array}$$
   4. On cherche la probabilité de $F$ sachant $S$ :

      $$P_S(F)=\dfrac{P(F\cap S)}{P(S)}=\dfrac{0{,}208}{0{,}25}=0{,}832.$$

      Si la personne interrogée a suivi le stage, la probabilité que ce soit une femme est $0{,}832$.
   5. On cherche la probabilité de $S$ sachant $\overline{F}$. Les évènements $F$ et $\overline{F}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$P(S)=P(F\cap S)+P\left(\overline{F}\,\cap\,S\right)$$

      Donc $P\left(\overline{F}\,\cap\,S\right)=0{,}25-0{,}208=0{,}042$, puis :

      $$P_{\overline{F}}(S)=\dfrac{P\left(\overline{F}\,\cap\,S\right)}{P\left(\overline{F}\right)}=\dfrac{0{,}042}{0{,}48}=0{,}0875.$$

      Parmi les hommes, $8{,}75\,\%$ ont suivi le stage. C'est moins de $10\,\%$ : l'affirmation du directeur est justifiée.
2.
   1. On répète $20$ fois, de façon indépendante car le choix est assimilé à un tirage avec remise, la même épreuve à deux issues : le salarié choisi a suivi le stage (succès, de probabilité $0{,}25$) ou non. La variable $X$ compte le nombre de succès. Elle suit donc la loi binomiale de paramètres $n=20$ et $p=0{,}25$.
   2. À la calculatrice :

      $$P(X=5)=\binom{20}{5}\times0{,}25^5\times0{,}75^{15}\approx0{,}202.$$
   3. L'appel `proba(5)` ajoute les probabilités $P(X=i)$ pour $i$ allant de $0$ à $5$. Le programme renvoie donc $P(X\leqslant5)$. À la calculatrice, $P(X\leqslant5)\approx0{,}617$.

      **Interprétation :** dans un échantillon de $20$ salariés, la probabilité qu'au plus $5$ salariés aient suivi le stage est d'environ $0{,}617$.
   4. L'évènement contraire de « au moins $6$ salariés ont suivi le stage » est « au plus $5$ salariés ont suivi le stage ». Donc :

      $$P(X\geqslant6)=1-P(X\leqslant5)\approx0{,}383.$$
3. On calcule la moyenne des deux pourcentages, pondérée par la part de chaque groupe : $25\,\%$ des salariés sont augmentés de $5\,\%$, et $75\,\%$ sont augmentés de $2\,\%$.

   $$0{,}25\times5+0{,}75\times2=1{,}25+1{,}5=2{,}75$$

   Le pourcentage moyen d'augmentation est de $2{,}75\,\%$.

   *Remarque :* c'est la moyenne des pourcentages reçus par les salariés. Le total des salaires versés augmente aussi de $2{,}75\,\%$ si le salaire moyen est le même dans les deux groupes.
