1. D'après le sondage, $P(J)=\dfrac{60}{100}=\dfrac{3}{5}$ et $P_J(S)=\dfrac{8}{9}$. On place ces probabilités sur un arbre pondéré.

   ```probtree
   J:3/5
     S:8/9
     \overline{S}:1/9
   \overline{J}:2/5
     S:...
     \overline{S}:...
   ```

   On cherche la probabilité de $J\cap S$ :

   $$P(J\cap S)=P(J)\times P_J(S)=\dfrac{3}{5}\times\dfrac{8}{9}$$

   En simplifiant par $3$, on obtient $P(J\cap S)=\dfrac{8}{15}$.
2.
   1. On cherche $P\left(\overline{J}\,\cap\,S\right)$. L'énoncé donne $P(S)=\dfrac{2}{3}$. Les évènements $J$ et $\overline{J}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$P(S)=P(J\cap S)+P\left(\overline{J}\,\cap\,S\right)$$

      Donc :

      $$P\left(\overline{J}\,\cap\,S\right)=\dfrac{2}{3}-\dfrac{8}{15}=\dfrac{2}{15}.$$
   2. On a $P\left(\overline{J}\right)=1-\dfrac{3}{5}=\dfrac{2}{5}$. Par définition d'une probabilité conditionnelle :

      $$P_{\overline{J}}(S)=\dfrac{P\left(\overline{J}\,\cap\,S\right)}{P\left(\overline{J}\right)}=\dfrac{2}{15}\times\dfrac{5}{2}$$

      En simplifiant, on obtient $P_{\overline{J}}(S)=\dfrac{1}{3}$.
3.
   1. Le choix est assimilé à un tirage avec remise : on répète 30 fois, de façon indépendante, la même épreuve de Bernoulli. Le succès est « la personne déclare pratiquer une activité sportive régulière », de probabilité $\dfrac{2}{3}$.

      La variable aléatoire $X$ compte les succès : elle suit la loi binomiale de paramètres $n=30$ et $p=\dfrac{2}{3}$.
   2. On cherche $P(X=16)$ :

      $$P(X=16)=\dbinom{30}{16}\left(\dfrac{2}{3}\right)^{16}\left(\dfrac{1}{3}\right)^{14}$$

      À la calculatrice, $P(X=16)\approx0{,}046$.
   3. Offrir une place à $X$ personnes coûte $380X$ euros. Le budget est insuffisant lorsque $380X>10\,000$, c'est-à-dire :

      $$X>\dfrac{10\,000}{380}$$

      Or $\dfrac{10\,000}{380}\approx26{,}3$ et $X$ prend des valeurs entières. Le budget est donc insuffisant lorsque $X\geqslant27$. On passe à l'évènement contraire :

      $$P(X\geqslant27)=1-P(X\leqslant26)$$

      À la calculatrice, $P(X\geqslant27)\approx0{,}003$.

      La probabilité que le budget soit insuffisant est d'environ $0{,}003$.
