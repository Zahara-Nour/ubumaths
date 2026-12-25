À l'entrée d'une soirée, ~n~ invités ont déposé leur chapeau au vestiaire, avec $n\geqslant1$. En partant, chacun reprend un chapeau au hasard. Quelle est la probabilité que personne ne reparte avec le sien ?

On numérote les invités de ~1~ à ~n~, et le chapeau de l'invité ~i~ porte le numéro ~i~. Une répartition des chapeaux est donc une permutation des numéros de ~1~ à ~n~. On suppose que toutes les répartitions sont équiprobables. Un **dérangement** est une répartition où aucun invité n'a son propre chapeau. On note $D(n)$ le nombre de dérangements et $p(n)$ la probabilité que la répartition soit un dérangement.

1. Les petits cas.
   a. Combien y a-t-il de répartitions ? Exprimer $p(n)$ en fonction de $D(n)$.
   b. Donner $D(1)$ et $D(2)$. Écrire la liste des dérangements pour ~n=3~, puis donner $D(3)$.
   c. Pour ~n=4~, écrire la liste des dérangements où l'invité ~1~ prend le chapeau ~2~. En déduire $D(4)$ et $p(4)$.
2. Une relation. On suppose $n\geqslant3$. Dans un dérangement, l'invité ~n~ prend le chapeau d'un autre invité, noté ~k~.
   a. Combien y a-t-il de valeurs possibles pour ~k~ ?
   b. On fixe ~k~. Combien y a-t-il de dérangements où l'invité ~k~ prend le chapeau ~n~ ?
   c. On fixe encore ~k~. Montrer qu'il y a $D(n-1)$ dérangements où l'invité ~k~ ne prend pas le chapeau ~n~. *Indication.* Laisser de côté l'invité ~n~ et le chapeau ~k~ ; pour l'invité ~k~, le chapeau ~n~ joue alors le rôle de son propre chapeau.
   d. En déduire que $D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$. Calculer $D(5)$ et $D(6)$.
3. De proche en proche.
   a. Démontrer par récurrence que $D(n)=nD(n-1)+(-1)^n$ pour tout entier $n\geqslant2$.
   b. En déduire que $p(n)=p(n-1)+\dfrac{(-1)^n}{n!}$ pour tout entier $n\geqslant2$. Calculer $p(5)$ et $p(6)$, à ~0.0001~ près. Que remarque-t-on ?
4. La limite. Pour tout entier naturel ~n~, on pose $I(n)=\displaystyle\int_0^1 x^n\mathrm{e}^x\,\mathrm{d}x$.
   a. Calculer $I(0)$. Montrer que $I(n)=\mathrm{e}-nI(n-1)$ pour tout entier $n\geqslant1$. En déduire $I(1)$.
   b. Démontrer par récurrence que, pour tout entier $n\geqslant1$ :

      $$p(n)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n\,I(n)}{\mathrm{e}\times n!}$$

   c. Montrer que $0\leqslant I(n)\leqslant\dfrac{\mathrm{e}}{n+1}$. En déduire que la distance entre $p(n)$ et $\dfrac{1}{\mathrm{e}}$ est au plus $\dfrac{1}{(n+1)!}$, puis la limite de $p(n)$ quand ~n~ tend vers $+\infty$. La soirée réunit ~10~ invités, ou $10\,000$ : qu'est-ce que cela change ?
   d. Montrer que, pour $n\geqslant2$, $D(n)$ est l'entier le plus proche de $\dfrac{n!}{\mathrm{e}}$. En déduire $D(10)$ à la calculatrice.
5. Combien d'invités, en moyenne, reprennent leur propre chapeau ? Pour chaque invité ~i~, on note $X_i$ la variable aléatoire qui vaut ~1~ s'il a son propre chapeau et ~0~ sinon. On note ~X~ le nombre d'invités qui ont leur propre chapeau.
   a. Montrer que $P(X_i=1)=\dfrac{1}{n}$, puis calculer $E(X_i)$.
   b. Exprimer ~X~ à l'aide de $X_1$, $X_2$, …, $X_n$. En déduire $E(X)$. Que remarque-t-on ?
6. Simuler. En Python, `shuffle(liste)` mélange une liste au hasard, toutes les permutations étant équiprobables. La fonction `derangement(n)` doit renvoyer `True` si la répartition simulée est un dérangement, et `False` sinon. La fonction `frequence(n, essais)` doit renvoyer la fréquence des dérangements. Les invités sont ici numérotés de ~0~ à ~n-1~. Compléter les pointillés, puis exécuter `frequence(10, 10000)` et comparer avec la question 4).

   ```python
   from random import shuffle

   def derangement(n):
       chapeaux = list(range(n))
       shuffle(chapeaux)
       for i in range(n):
           if chapeaux[i] == ......... :
               return False
       return .........

   def frequence(n, essais):
       total = 0
       for j in range(essais):
           if derangement(n):
               total = .........
       return .........
   ```
