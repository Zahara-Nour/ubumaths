**Partie A**

1. D'après l'énoncé, $P(R)=0{,}17$ et $P_R(J)=0{,}32$. Sur chaque nœud, la somme des probabilités des branches vaut $1$, donc $P\left(\overline{R}\right)=0{,}83$ et $P_R\left(\overline{J}\right)=0{,}68$.

   ```probtree
   R:0.17
     J:0.32
     \overline{J}:0.68
   \overline{R}:0.83
     J:\;
     \overline{J}:\;
   ```

   Les données ne permettent pas encore de compléter les deux branches qui partent de $\overline{R}$.
2. On multiplie les probabilités le long du chemin qui passe par $R$ et $J$ :

   $$P(R\cap J)=P(R)\times P_R(J)=0{,}17\times0{,}32$$

   donc $P(R\cap J)=0{,}0544$, soit environ $0{,}054$.
3. On cherche $P\left(\overline{R}\,\cap\,J\right)$, et l'énoncé donne $P(J)=0{,}11$.

   Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(J)=P(R\cap J)+P\left(\overline{R}\,\cap\,J\right)$$

   Donc :

   $$P\left(\overline{R}\,\cap\,J\right)=0{,}11-0{,}0544=0{,}0556$$

   soit $0{,}056$ à $10^{-3}$ près.
4. On cherche la probabilité que la personne soit un jeune de 18 à 24 ans, sachant qu'elle n'utilise pas régulièrement les transports en commun :

   $$P_{\overline{R}}(J)=\dfrac{P\left(\overline{R}\,\cap\,J\right)}{P\left(\overline{R}\right)}=\dfrac{0{,}0556}{0{,}83}\approx0{,}067.$$

   Parmi les utilisateurs non réguliers des transports en commun, environ 6,7 % sont des jeunes de 18 à 24 ans.

**Partie B**

1. Interroger une personne est une épreuve de Bernoulli : le succès est « la personne utilise régulièrement les transports en commun », de probabilité $0{,}17$. Le recensement est assimilé à un tirage avec remise : on répète 50 fois cette épreuve, de façon identique et indépendante. La variable aléatoire $X$ compte le nombre de succès.

   Donc $X$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}17$.
2. On applique la formule de la loi binomiale :

   $$P(X=5)=\dbinom{50}{5}\times0{,}17^5\times0{,}83^{45}$$

   À la calculatrice, $P(X=5)\approx0{,}069$.

   **Interprétation :** la probabilité que, parmi les 50 personnes interrogées, exactement 5 utilisent régulièrement les transports en commun est d'environ 6,9 %.
3. « Moins de 13 personnes » se traduit par $X<13$, c'est-à-dire $X\leqslant12$, car $X$ prend des valeurs entières. À la calculatrice :

   $$P(X\leqslant12)\approx0{,}929$$

   Or $0{,}929<0{,}95$. **L'affirmation du recenseur est fausse** : il y a environ 92,9 % de chances que moins de 13 personnes interrogées utilisent régulièrement les transports en commun.
4. Le nombre moyen est l'espérance de $X$. Comme $X$ suit une loi binomiale :

   $$E(X)=n\times p=50\times0{,}17=8{,}5.$$

   En moyenne, $8{,}5$ personnes sur 50 utilisent régulièrement les transports en commun.
