À l'entrée d'une soirée, ~n~ invités ont déposé leur chapeau au vestiaire, avec $n\geqslant1$. En partant, chacun reprend un chapeau au hasard. Quelle est la probabilité que personne ne reparte avec le sien ?

On numérote les invités de ~1~ à ~n~, et le chapeau de l'invité ~i~ porte le numéro ~i~. Une répartition des chapeaux est donc une permutation des numéros de ~1~ à ~n~. On suppose que toutes les répartitions sont équiprobables. Un **dérangement** est une répartition où aucun invité n'a son propre chapeau. On note $D(n)$ le nombre de dérangements et $p(n)$ la probabilité que la répartition soit un dérangement.

1. Compter les dérangements.
   a. Déterminer $D(1)$, $D(2)$ et $D(3)$.
   b. Montrer que $D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$ pour tout entier $n\geqslant3$. *Indication.* L'invité ~n~ prend le chapeau d'un autre invité, noté ~k~. Distinguer deux cas, selon que l'invité ~k~ prend ou non le chapeau ~n~.
   c. Calculer $D(10)$ et $p(10)$.
2. Montrer que $D(n)=nD(n-1)+(-1)^n$ pour tout entier $n\geqslant2$. En déduire une relation entre $p(n)$ et $p(n-1)$.
3. Pour tout entier naturel ~n~, on pose $I(n)=\displaystyle\int_0^1 x^n\mathrm{e}^x\,\mathrm{d}x$.
   a. Trouver une relation entre $I(n)$ et $I(n-1)$ pour $n\geqslant1$. En déduire que, pour tout entier $n\geqslant1$ :

      $$p(n)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n\,I(n)}{\mathrm{e}\times n!}$$

   b. Déterminer la limite de $p(n)$ quand ~n~ tend vers $+\infty$, et majorer la distance entre $p(n)$ et cette limite. La soirée réunit ~10~ invités, ou $10\,000$ : qu'est-ce que cela change ?
4. Calculer le nombre moyen d'invités qui reprennent leur propre chapeau. *Indication.* Écrire ce nombre comme une somme de variables aléatoires, une par invité, qui valent ~0~ ou ~1~.
