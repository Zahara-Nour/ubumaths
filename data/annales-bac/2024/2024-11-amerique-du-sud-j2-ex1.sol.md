**Partie 1**

1. Une personne de rhésus positif est de groupe A+, O+, B+ ou AB+. Ces quatre évènements sont deux à deux incompatibles, donc on additionne leurs probabilités :

   $$\begin{array}{rcl}P(\mathrm{Rh}{+})&=&0{,}382+0{,}365+0{,}077+0{,}025\\
   &=&0{,}849.\end{array}$$
2. L'évènement $A\cap \mathrm{Rh}{+}$ est « la personne est de groupe A et de rhésus + », c'est-à-dire $A{+}.$ Sa probabilité est $0{,}382$, donc :

   $$P_{\mathrm{Rh}{+}}(A)=\dfrac{P(A\cap \mathrm{Rh}{+})}{P(\mathrm{Rh}{+})}=\dfrac{0{,}382}{0{,}849}\approx0{,}4499$$

   On obtient bien $P_{\mathrm{Rh}{+}}(A)=0{,}450$ à $0{,}001$ près.
3. On cherche la probabilité que le rhésus soit négatif sachant que la personne est de groupe AB.

   Les évènements $AB{+}$ et $AB{-}$ sont incompatibles, donc $P(AB)=0{,}025+0{,}004=0{,}029.$ On en déduit :

   $$P_{AB}(\mathrm{Rh}{-})=\dfrac{P(AB{-})}{P(AB)}=\dfrac{0{,}004}{0{,}029}\approx0{,}138$$

   La probabilité que son rhésus soit négatif est environ $0{,}138.$

**Partie 2**

1.
   1. Pour chaque personne choisie, il y a deux issues : elle est donneur universel, avec la probabilité $0{,}065$, ou elle ne l'est pas. La population française est très grande, donc on peut assimiler le choix des 50 personnes à un tirage avec remise : les 50 choix sont identiques et indépendants.

      La variable $X$ compte le nombre de succès, donc $X$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}065.$ Alors :

      $$P(X=8)=\dbinom{50}{8}\times0{,}065^8\times0{,}935^{42}$$

      À la calculatrice, $P(X=8)\approx0{,}010.$
   2. Dans la boucle, `i` prend les valeurs entières de $0$ à $8.$ La fonction additionne donc les probabilités $P(X=0)$, $P(X=1)$, …, $P(X=8)$ : elle renvoie $P(X\leqslant8).$

      À la calculatrice, $P(X\leqslant8)\approx0{,}995.$

      **Interprétation :** parmi 50 personnes choisies au hasard dans la population française, la probabilité qu'il y ait au plus 8 donneurs universels est environ $0{,}995.$
2. On choisit $n$ personnes au hasard, dans les mêmes conditions. Le nombre $X_n$ de donneurs universels suit la loi binomiale de paramètres $n$ et $0{,}065.$

   L'évènement contraire de « au moins une personne est donneur universel » est « aucune personne n'est donneur universel », c'est-à-dire $X_n=0.$ Donc :

   $$P(X_n\geqslant1)=1-P(X_n=0)=1-0{,}935^n$$

   L'inéquation $1-0{,}935^n>0{,}999$ équivaut à $0{,}935^n<0{,}001.$ On utilise la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}935^n<0{,}001&\iff&n\ln(0{,}935)<\ln(0{,}001)\\
   &\iff&n>\dfrac{\ln(0{,}001)}{\ln(0{,}935)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}935)$, qui est négatif.

   Or $\dfrac{\ln(0{,}001)}{\ln(0{,}935)}\approx102{,}8.$ Il faut donc choisir au minimum **103 personnes**.
