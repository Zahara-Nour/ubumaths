Quand on mesure la taille de milliers d'adultes, ou quand on répète mille fois la même mesure, les résultats se répartissent souvent selon une courbe en forme de cloche. Moivre a étudié cette courbe au XVIIIᵉ siècle, puis Laplace et Gauss. On va comprendre d'où elle vient et comment on s'en sert.

**Une densité sur $\mathbb{R}$ tout entier.** Pour tout réel ~x~, on pose :

$$f(x)=\dfrac{1}{\sqrt{2\pi}}\,e^{-\frac{x^2}{2}}$$

On dit qu'une variable aléatoire ~Z~ suit la **loi normale centrée réduite** si sa densité est ~f~. Les probabilités sont des aires, comme pour les autres lois à densité :

- pour tous réels $r\leqslant s$, $P(r\leqslant Z\leqslant s)=\displaystyle\int_r^s f(x)\,\mathrm{d}x$ ;
- $P(Z\leqslant z)$ est l'aire de toute la partie située sous la courbe de ~f~, à gauche de l'abscisse ~z~.

**Ce que l'on admet.** L'aire totale sous la courbe de ~f~ est égale à ~1~. Les règles habituelles restent vraies : $P(Z=c)=0$ et $P(Z>c)=1-P(Z\leqslant c)$. Enfin, aucune primitive de ~f~ ne s'écrit avec les fonctions que l'on connaît. On utilise donc des valeurs approchées, calculées par un ordinateur :

| $z$ | $P(Z\leqslant z)$ |
| --- | --- |
| $1$ | $0.84134$ |
| $1.1$ | $0.86433$ |
| $1.96$ | $0.97500$ |
| $2$ | $0.97725$ |
| $3$ | $0.99865$ |

Les probabilités demandées seront arrondies à $10^{-4}$.

**Espérance et variance.** La densité ~f~ n'est pas nulle en dehors d'un intervalle $[-a\,;a]$. On calcule donc d'abord l'intégrale de ~-a~ à ~a~, puis on fait tendre ~a~ vers $+\infty$ :

- l'espérance $E(Z)$ est la limite de $\displaystyle\int_{-a}^{a} x f(x)\,\mathrm{d}x$ ;
- si $E(Z)=0$, la variance de ~Z~ est la limite de $\displaystyle\int_{-a}^{a} x^2 f(x)\,\mathrm{d}x$.

**Autres lois normales.** Soit $\mu$ un réel et $\sigma$ un réel strictement positif. On dit que ~X~ suit la loi normale de moyenne $\mu$ et d'écart type $\sigma$ si $X=\mu+\sigma Z$, où ~Z~ suit la loi normale centrée réduite.

1. **La courbe.** Étudier la fonction ~f~ : parité, limites, variations, convexité et points d'inflexion. Tracer l'allure de sa courbe.
2. **La loi normale centrée réduite.** Soit ~a~ un réel strictement positif.
   a. Montrer que $P(-a\leqslant Z\leqslant a)=2P(Z\leqslant a)-1$. Calculer cette probabilité pour ~a=1~, ~a=2~ et ~a=3~.
   b. Montrer que ~Z~ a pour espérance ~0~ et pour écart type ~1~. On pourra dériver la fonction $x\mapsto xf(x)$, et on admet que $af(a)$ tend vers ~0~ quand ~a~ tend vers $+\infty$.
3. **Une analyse de sang.** On étudie un modèle fictif : dans une population imaginaire en bonne santé, le taux de sucre dans le sang à jeun, en g/L, est une variable aléatoire ~X~ qui suit la loi normale de moyenne ~0.90~ et d'écart type ~0.08~. Ces nombres sont choisis pour l'exercice : ils ne servent pas à lire une vraie analyse.
   a. Déterminer l'intervalle centré en ~0.90~ qui contient les résultats de ~95~ % de cette population. Arrondir ses bornes à ~0.01~. On l'appelle « intervalle de référence ».
   b. Une personne en bonne santé fait ~20~ analyses différentes. On suppose que les résultats sont indépendants et que chacun est dans son intervalle de référence avec la probabilité ~0.95~. Calculer la probabilité qu'au moins un résultat soit en dehors. Un résultat en dehors de l'intervalle prouve-t-il que l'on est malade ?
4. **D'où vient la cloche ?** On lance ~100~ fois une pièce équilibrée et on note ~S~ le nombre de piles. Moivre a l'idée de remplacer ~S~ par une variable aléatoire ~X~ qui suit la loi normale de même moyenne et de même écart type. Comme ~S~ ne prend que des valeurs entières, il remplace chaque entier ~k~ par l'intervalle qui va de ~k-0.5~ à ~k+0.5~.
   a. Calculer $P(45\leqslant S\leqslant 55)$ à la calculatrice, puis avec l'idée de Moivre. Comparer.
   b. On admet un résultat général, le **théorème central limite** : la somme d'un grand nombre de petits effets aléatoires indépendants, dont aucun ne domine les autres, suit à peu près une loi normale. Expliquer pourquoi il s'applique à ~S~. Permet-il de dire que toute grandeur aléatoire suit une loi normale ?
