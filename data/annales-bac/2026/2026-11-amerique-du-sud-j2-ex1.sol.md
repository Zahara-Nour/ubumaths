**Partie A**

1. Il y a $10$ possibilités pour la première boule. Le tirage est sans remise : il reste $9$ possibilités pour la deuxième. D'après le principe multiplicatif, il y a $10\times9=90$ tirages possibles.

   Deux tirages différents donnent deux nombres différents, car le tirage donne les deux chiffres dans l'ordre. On peut donc former $90$ nombres différents.

   *Remarque :* le premier chiffre peut être $0$. Par exemple, la boule $0$ puis la boule $7$ donnent $07$.
2.
   1. Les chiffres inférieurs ou égaux à $5$ sont $0$, $1$, $2$, $3$, $4$ et $5$ : il y en a $6$. On a donc $6$ possibilités pour la première boule, puis $5$ pour la deuxième. Il y a $6\times5=30$ nombres gagnants.
   2. Les boules sont indiscernables au toucher : les $90$ tirages sont équiprobables. Donc :

      $$P(S)=\dfrac{30}{90}=\dfrac{1}{3}.$$
3. On compte d'abord les nombres qui n'ont aucun chiffre supérieur ou égal à $8$. Leurs deux chiffres sont choisis entre $0$ et $7$, soit $8$ possibilités pour le premier et $7$ pour le deuxième : il y en a $8\times7=56$.

   Les autres nombres ont au moins un chiffre supérieur ou égal à $8$. Il y en a $90-56=34$.

**Partie B**

1. $X$ compte le nombre de succès (gagner la partie) en $5$ parties, et chaque partie est gagnée avec la probabilité $\dfrac{1}{3}$. Les paramètres sont donc $n=5$ et $p=\dfrac{1}{3}$.
2. On cherche $P(X=2)$ :

   $$P(X=2)=\dbinom{5}{2}\times\left(\dfrac{1}{3}\right)^2\times\left(\dfrac{2}{3}\right)^3$$

   Comme le coefficient binomial « 2 parmi 5 » vaut $10$ :

   $$P(X=2)=10\times\dfrac{1}{9}\times\dfrac{8}{27}=\dfrac{80}{243}\approx0{,}329.$$
3. $X$ suit une loi binomiale, donc :

   $$E(X)=np=5\times\dfrac{1}{3}=\dfrac{5}{3}\approx1{,}67.$$

   **Interprétation :** si le joueur répète un grand nombre de fois une série de $5$ parties, il gagne en moyenne environ $1{,}67$ partie par série.
4.
   1. L'évènement contraire de « gagner au moins une partie » est « ne gagner aucune partie », c'est-à-dire $Y=0$. Le joueur perd une partie avec la probabilité $1-\dfrac{1}{3}=\dfrac{2}{3}$.

      Les $n$ parties sont indépendantes, car on remet les boules dans le sac. Donc $P(Y=0)=\left(\dfrac{2}{3}\right)^n$, et :

      $$P(Y\geqslant1)=1-P(Y=0)=1-\left(\dfrac{2}{3}\right)^n.$$
   2. On cherche le plus petit entier $n$ tel que $P(Y\geqslant1)\geqslant0{,}99$, c'est-à-dire tel que :

      $$\left(\dfrac{2}{3}\right)^n\leqslant0{,}01$$

      La fonction $\ln$ est strictement croissante, donc cette inéquation équivaut à :

      $$n\ln\left(\dfrac{2}{3}\right)\leqslant\ln(0{,}01)$$

      On divise par $\ln\left(\dfrac{2}{3}\right)$, qui est négatif, donc le sens change :

      $$n\geqslant\dfrac{\ln(0{,}01)}{\ln\left(\tfrac{2}{3}\right)}$$

      Ce quotient vaut environ $11{,}4$. Le joueur doit donc jouer au minimum $12$ parties.

**Partie C**

1. On applique l'inégalité de Bienaymé-Tchebychev à $Z$, avec $\delta=40$ :

   $$P\left(\left|Z-E(Z)\right|\geqslant40\right)\leqslant\dfrac{V(Z)}{40^2}$$

   Or $\dfrac{V(Z)}{40^2}=\dfrac{815}{1\,600}\approx0{,}5094$, et ce nombre est inférieur à $0{,}51$. Donc :

   $$P\left(\left|Z-49{,}5\right|\geqslant40\right)\leqslant0{,}51.$$
2. L'évènement contraire de $\left|Z-49{,}5\right|\geqslant40$ est $\left|Z-49{,}5\right|<40$. Il signifie que :

   $$49{,}5-40<Z<49{,}5+40$$

   c'est-à-dire $9{,}5<Z<89{,}5$. Comme $Z$ est un nombre entier, cela équivaut à $10\leqslant Z\leqslant89$. Donc :

   $$\begin{array}{rcl}P(10\leqslant Z\leqslant89)&=&1-P\left(\left|Z-49{,}5\right|\geqslant40\right)\\
   &\geqslant&1-0{,}51\\
   &=&0{,}49\end{array}$$

   Le nombre obtenu a donc au moins $49\,\%$ de chances d'être compris entre $10$ et $89$.
