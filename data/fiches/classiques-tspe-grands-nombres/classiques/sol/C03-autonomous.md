On écrit chaque total comme une somme de variables indépendantes : les espérances et les variances s'additionnent.

1. On numérote les paniers. On note $T_i$ la variable aléatoire qui vaut ~1~ si le panier numéro ~i~ tombe, et ~0~ sinon. Alors $E(T_i)=0.1$ et $V(T_i)=0.1\times0.9=0.09$. Chaque panier contient $\dfrac{12}{k}$ œufs, donc le nombre d'œufs cassés est $C_k=\dfrac{12}{k}(T_1+T_2+\ldots+T_k)$.

   Par linéarité de l'espérance, $E(C_k)=\dfrac{12}{k}\times k\times0.1=1.2$. Les paniers sont indépendants, donc on peut additionner les variances :

   $$V(C_k)=\left(\dfrac{12}{k}\right)^2\times k\times0.09=\dfrac{12.96}{k}$$

   **L'espérance est ~1.2~ quel que soit ~k~, et l'écart type est $\sqrt{\dfrac{12.96}{k}}=\dfrac{3.6}{\sqrt{k}}$.**

   Tous les œufs cassent si les ~k~ paniers tombent. Aucun œuf ne casse si aucun panier ne tombe. Les paniers sont indépendants : **la probabilité de tout casser est $0.1^k$, et celle de casser au moins un œuf est $1-0.9^k$.**

   | paniers | écart type | tout casser | au moins un |
   | --- | --- | --- | --- |
   | $1$ | $3.6$ | $0.1$ | $0.1$ |
   | $12$ | $\approx 1.04$ | $10^{-12}$ | $\approx 0.718$ |

   **Avec ~12~ paniers, tout perdre devient presque impossible, mais on casse bien plus souvent quelques œufs. En moyenne, on en casse toujours autant.** Partager ne supprime pas les petites pertes : cela écarte les grosses.

2.
   a. On note ~X~ le gain quand on met toute la somme dans un seul placement. Il vaut ~150~ ou ~-50~ avec la probabilité $\dfrac{1}{2}$ chacun :

      $$\begin{align*} E(X) &= \dfrac{150-50}{2}=50 \\ V(X) &= \dfrac{(150-50)^2+(-50-50)^2}{2} \\ &= 10\,000 \end{align*}$$

      Le gain total $G_n$ est la moyenne $\dfrac{X_1+X_2+\ldots+X_n}{n}$ d'un échantillon de taille ~n~ de la loi de ~X~. Donc $E(G_n)=50$ et, par indépendance, $V(G_n)=\dfrac{10\,000}{n}$.

      **L'espérance de $G_n$ est ~50~ € et son écart type $\dfrac{100}{\sqrt{n}}$ €.**
   b. Si $G_n\leqslant 0$, alors $|G_n-50|\geqslant 50$. On applique l'inégalité de Bienaymé-Tchebychev à $G_n$, d'espérance ~50~ et de variance $\dfrac{10\,000}{n}$, avec $\delta=50$ :

      $$\begin{align*} P(G_n\leqslant 0) &\leqslant P(|G_n-50|\geqslant 50) \\ &\leqslant \dfrac{10\,000}{n\times50^2} \\ &\leqslant \dfrac{4}{n} \end{align*}$$

      Or $\dfrac{4}{n}\leqslant 0.05$ quand $n\geqslant 80$. **Avec ~80~ placements, on est sûr que $P(G_n\leqslant 0)\leqslant 0.05$.** L'inégalité n'est pas précise : le nombre ~S~ de placements gagnants suit la loi $\mathcal{B}\left(n\,;\dfrac{1}{2}\right)$ et $G_n=\dfrac{200S}{n}-50$. Pour ~n=20~, la calculatrice donne déjà $P(G_{20}\leqslant 0)=P(S\leqslant 5)\approx 0.0207$.
   c. Si tous les placements gagnent ou perdent ensemble, on a $X_1=X_2=\ldots=X_n$, donc $G_n=X_1$. **L'écart type reste de ~100~ €, quel que soit ~n~** : partager ne sert plus à rien. C'est l'indépendance qui protège, pas le nombre de placements.

3. On note ~Y~ et ~Z~ les deux gains, d'écarts types ~3~ et ~4~. On met une part ~t~ de son argent dans le premier placement et ~1-t~ dans le second, avec $0\leqslant t\leqslant 1$. L'espérance du gain $tY+(1-t)Z$ ne dépend pas de ~t~. Les placements sont indépendants, donc sa variance ~v(t)~ vaut :

   $$\begin{align*} v(t) &= t^2\times9+(1-t)^2\times16 \\ &= 25t^2-32t+16 \end{align*}$$

   C'est un polynôme du second degré, de coefficient dominant positif. Il est minimal en $t=\dfrac{32}{50}=0.64$, qui est bien entre ~0~ et ~1~ :

   $$\begin{align*} v(0.64) &= 10.24-20.48+16 \\ &= 5.76 \end{align*}$$

   L'écart type est la racine carrée de la variance, donc il est minimal en même temps qu'elle. **Il faut mettre ~64~ % dans le placement d'écart type ~3~ et ~36~ % dans l'autre. L'écart type du gain est alors $\sqrt{5.76}=2.4$.**

   C'est moins que ~3~ : ce mélange est moins risqué que le plus sûr des deux placements, avec la même espérance.

   ```courbe
   x: 0 ; 1
   y: 0 ; 18
   grille: 0.2 ; 2
   axes: x = t ; y = variance
   v(x) = 25*x^2-32*x+16   bleu   nom=v
   taille: grande
   description: La courbe de v descend de 16, pour t égal à 0, jusqu'à un minimum de 5.76, pour t égal à 0.64, puis remonte jusqu'à 9, pour t égal à 1.
   ```
