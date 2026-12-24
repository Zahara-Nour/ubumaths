**Partie A**

1. D'après l'énoncé, $P(C)=0{,}6$ et $P_C(F)=0{,}18$. On complète avec $P\left(\overline{C}\right)=1-0{,}6=0{,}4$ et $P_C\left(\overline{F}\right)=1-0{,}18=0{,}82$.

   ```probtree
   C:0.6
     F:0.18
     \overline{F}:0.82
   \overline{C}:0.4
     F:\;
     \overline{F}:\;
   ```
2. On cherche la probabilité de $C\,\cap\,F$ :

   $$\begin{array}{rcl}P(C\cap F)&=&P(C)\times P_C(F)\\
   &=&0{,}6\times0{,}18\\
   &=&0{,}108.\end{array}$$
3. On sait que $P(F)=0{,}12$. Les évènements $C$ et $\overline{C}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(F)=P(C\cap F)+P\left(\overline{C}\,\cap\,F\right)$$

   Donc :

   $$P\left(\overline{C}\,\cap\,F\right)=0{,}12-0{,}108=0{,}012.$$
4. On compare $P_C(F)$ et $P_{\overline{C}}(F)$. On connaît $P_C(F)=0{,}18$, et :

   $$P_{\overline{C}}(F)=\dfrac{P\left(\overline{C}\,\cap\,F\right)}{P\left(\overline{C}\right)}=\dfrac{0{,}012}{0{,}4}=0{,}03$$

   Or $6\times0{,}03=0{,}18$, donc $P_C(F)=6\times P_{\overline{C}}(F)$. **L'affirmation de l'ingénieur est exacte.**

**Partie B**

1. L'échantillon compte 20 forages, chacun fructueux avec la probabilité $0{,}12$ : $X$ suit la loi binomiale de paramètres $n=20$ et $p=0{,}12$.
2. $10\,\%$ de 20 forages représentent 2 forages. On cherche donc $P(X\geqslant2)$. L'évènement contraire de $X\geqslant2$ est $X\leqslant1$ :

   $$P(X\geqslant2)=1-P(X\leqslant1)$$

   À la calculatrice, $P(X\geqslant2)\approx0{,}711.$
3. On note $X_n$ le nombre de forages fructueux dans l'échantillon de $n$ forages. Comme à la question 1, $X_n$ suit la loi binomiale de paramètres $n$ et $0{,}12$.

   L'évènement contraire de « au moins un forage est fructueux » est $X_n=0$. Chaque forage est non fructueux avec la probabilité $1-0{,}12=0{,}88$, donc :

   $$P(X_n\geqslant1)=1-P(X_n=0)=1-0{,}88^n$$

   On cherche donc $n$ tel que $1-0{,}88^n\geqslant0{,}999,$ c'est-à-dire $0{,}88^n\leqslant0{,}001$. On utilise la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}88^n\leqslant0{,}001&\iff&n\ln(0{,}88)\leqslant\ln(0{,}001)\\
   &\iff&n\geqslant\dfrac{\ln(0{,}001)}{\ln(0{,}88)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}88)$, qui est négatif.

   Or $\dfrac{\ln(0{,}001)}{\ln(0{,}88)}\approx54{,}04$. La valeur minimale de $n$ est donc $55$.

**Partie C**

1. Les variables aléatoires $C_1$ et $C_2$ sont indépendantes, donc leurs variances s'ajoutent. Chacune a pour variance $\sigma^2=5\,000$ :

   $$\begin{array}{rcl}V(C)&=&V(C_1)+V(C_2)\\
   &=&5\,000+5\,000\\
   &=&10\,000\end{array}$$

   L'écart-type de $C$ est donc $\sqrt{V(C)}=\sqrt{10\,000}=100$.
2. Par linéarité de l'espérance, $E(C)=E(C_1)+E(C_2)=2\,000$.

   On applique l'inégalité de Bienaymé-Tchebychev à $C$, avec $\delta=200$ :

   $$P\left(|C-2\,000|\geqslant200\right)\leqslant\dfrac{V(C)}{200^2}$$

   Or $\dfrac{V(C)}{200^2}=\dfrac{10\,000}{40\,000}=0{,}25$. En passant à l'évènement contraire :

   $$P\left(|C-2\,000|<200\right)\geqslant1-0{,}25=0{,}75$$

   Dire que $|C-2\,000|<200$, c'est dire que $1\,800<C<2\,200$. La probabilité que la somme des coûts soit comprise entre $1\,800$ et $2\,200$ euros est donc supérieure ou égale à $0{,}75$. Elle le reste si l'on accepte aussi les valeurs $1\,800$ et $2\,200$, car on ne fait qu'agrandir l'évènement.
