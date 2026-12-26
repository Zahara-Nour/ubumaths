*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse d) : $-\tfrac{1}{2}\ln(3)$.**

   Comme $\ln\left(\dfrac{1}{9}\right)=-\ln(9)$, le premier et le dernier terme se compensent. Il reste :

   $$\begin{array}{rcl}a&=&\ln\left(\tfrac{\sqrt{3}}{3}\right)\\
   &=&\ln\left(\sqrt{3}\right)-\ln(3)\\
   &=&\tfrac{1}{2}\ln(3)-\ln(3)\\
   &=&-\tfrac{1}{2}\ln(3).\end{array}$$
2. **Réponse c) : une unique solution réelle.**

   L'équation n'a de sens que si $x>0$ et $x-10>0$, c'est-à-dire si $x>10$. Les nombres $3$ et $5-\sqrt{46}$, qui est négatif, ne sont donc pas solutions.

   Pour $x>10$, on utilise l'égalité $\ln a+\ln b=\ln(ab)$ :

   $$\begin{array}{rcl}(E)&\iff&\ln\left(x(x-10)\right)=\ln(21)\\
   &\iff&x^2-10x-21=0\end{array}$$

   Le discriminant de ce trinôme est $\Delta=(-10)^2-4\times1\times(-21)=184$, et $\sqrt{184}=2\sqrt{46}$. Ses racines sont $5-\sqrt{46}$ et $5+\sqrt{46}$.

   Seule la racine $5+\sqrt{46}\approx11{,}8$ est supérieure à $10$. L'équation $(E)$ admet donc une unique solution.
3. **Réponse d) : la droite est tangente à la courbe.**

   La fonction $f$ est dérivable sur $]0\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout réel $x>0$ :

   $$\begin{array}{rcl}f'(x)&=&2x(-1+\ln x)+x^2\times\tfrac{1}{x}\\
   &=&-2x+2x\ln x+x\\
   &=&x(2\ln x-1)\end{array}$$

   Comme $\ln\left(\sqrt{\mathrm{e}}\right)=\dfrac{1}{2}$, on a $f'\left(\sqrt{\mathrm{e}}\right)=0$ : la tangente au point d'abscisse $\sqrt{\mathrm{e}}$ est horizontale. De plus :

   $$f\left(\sqrt{\mathrm{e}}\right)=\mathrm{e}\left(-1+\tfrac{1}{2}\right)=-\tfrac{1}{2}\,\mathrm{e}$$

   Cette tangente a donc pour équation $y=-\tfrac{1}{2}\,\mathrm{e}$.

   Les autres réponses sont fausses : a) et c) d'après le calcul de $f'$, et b) car $f'(1)=-1$, qui est négatif.
4. **Réponse b) : $0{,}346$.**

   À chaque tirage, la probabilité d'obtenir un jeton jaune est $\dfrac{20}{50}=0{,}4$. Les tirages se font avec remise, donc ils sont identiques et indépendants. Le nombre $X$ de jetons jaunes obtenus en 5 tirages suit la loi binomiale de paramètres $n=5$ et $p=0{,}4$.

   $$P(X=2)=\binom{5}{2}\times0{,}4^2\times0{,}6^3=0{,}3456$$

   La valeur arrondie au millième est $0{,}346$.
5. **Réponse d) : $0{,}922$.**

   Avec la même variable aléatoire $X$, l'évènement contraire de « au moins un jeton jaune » est « aucun jeton jaune » :

   $$\begin{array}{rcl}P(X\geqslant1)&=&1-P(X=0)\\
   &=&1-0{,}6^5\\
   &\approx&0{,}922.\end{array}$$
6. **Réponse c) : $2$.**

   Sur un très grand nombre de répétitions, le nombre moyen de jetons jaunes est l'espérance de $X$. Pour une loi binomiale :

   $$E(X)=np=5\times0{,}4=2.$$
