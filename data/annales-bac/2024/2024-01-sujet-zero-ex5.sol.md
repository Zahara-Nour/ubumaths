*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : deux solutions.**

   Sur le cercle trigonométrique, $\sin(x)$ est l'ordonnée du point associé à $x$. La droite d'équation $y=0{,}1$ coupe le cercle en deux points, car $-1<0{,}1<1$. Aucun de ces points n'est sur l'axe des abscisses. Quand $x$ parcourt $[0\,;\,2\pi]$, le point fait un tour complet et passe une fois par chacun d'eux. L'équation a donc deux solutions.
2. **Réponse b) : $f$ est concave.**

   On dérive deux fois. Pour tout $x$ de $[0\,;\,\pi]$ :

   $$\begin{array}{rcl}f'(x)&=&1+\cos(x)\\
   f''(x)&=&-\sin(x)\end{array}$$

   Sur $[0\,;\,\pi]$, $\sin(x)\geqslant0$, donc $f''(x)\leqslant0$ : la fonction $f$ est concave sur cet intervalle.

   La dérivée seconde s'annule en $0$ et en $\pi$, mais elle ne change pas de signe sur cet intervalle : il n'y a pas de point d'inflexion.
3. **Réponse d).**

   On ne tient pas compte de l'ordre et une boule n'est pas remise dans l'urne : un tirage est une combinaison de $3$ éléments parmi $50$. Le nombre de tirages est :

   $$\dbinom{50}{3}=\dfrac{50\times49\times48}{1\times2\times3}$$

   *Autrement dit :* il y a $50\times49\times48$ listes ordonnées, et chaque tirage correspond à $1\times2\times3=6$ d'entre elles. On trouve $19\,600$ tirages.
4. **Réponse b) : $2^{10}$.**

   Une liste ordonnée des dix résultats est un $10$-uplet d'éléments de l'ensemble {pile, face}, qui a deux éléments. Il y a donc $2^{10}$ listes possibles, soit $1\,024$.
5. **Réponse d).**

   On note $X$ le nombre de « pile » obtenus. Les $n$ lancers sont identiques et indépendants, et la probabilité d'obtenir « pile » est $\dfrac{1}{2}$ à chaque lancer. Donc $X$ suit la loi binomiale de paramètres $n$ et $\dfrac{1}{2}$.

   Pour tout entier $k$ compris entre $0$ et $n$ :

   $$P(X=k)=\dbinom{n}{k}\left(\dfrac{1}{2}\right)^k\left(\dfrac{1}{2}\right)^{n-k}=\dbinom{n}{k}\left(\dfrac{1}{2}\right)^n$$

   « Au plus deux fois » se traduit par $X\leqslant2$. On additionne les probabilités pour $k=0$, $k=1$ et $k=2$, avec :

   $$\dbinom{n}{0}=1,\quad\dbinom{n}{1}=n,\quad\dbinom{n}{2}=\dfrac{n(n-1)}{2}$$

   On met $\left(\dfrac{1}{2}\right)^n$ en facteur :

   $$P(X\leqslant2)=\left(1+n+\dfrac{n(n-1)}{2}\right)\times\left(\dfrac{1}{2}\right)^n.$$
