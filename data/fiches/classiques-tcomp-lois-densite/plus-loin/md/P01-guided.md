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

1. **La forme de la courbe.**
   a. Montrer que ~f~ est une fonction paire. Déterminer ses limites en $-\infty$ et en $+\infty$.
   b. Montrer que, pour tout réel ~x~, $f'(x)=-xf(x)$. En déduire les variations de ~f~ et son maximum.
   c. Montrer que, pour tout réel ~x~, $f''(x)=(x^2-1)f(x)$. En déduire les points d'inflexion de la courbe, puis tracer l'allure de cette courbe.
2. **Utiliser la symétrie.** Soit ~a~ un réel strictement positif.
   a. Expliquer pourquoi $P(Z\leqslant 0)=\dfrac{1}{2}$ et pourquoi $P(Z\leqslant -a)=P(Z\geqslant a)$.
   b. En déduire que $P(-a\leqslant Z\leqslant a)=2P(Z\leqslant a)-1$.
   c. Calculer cette probabilité pour ~a=1~, ~a=1.96~, ~a=2~ et ~a=3~.
3. **Pourquoi « centrée réduite » ?** Une variable aléatoire est centrée si son espérance est ~0~, réduite si son écart type est ~1~. Soit ~a~ un réel strictement positif.
   a. À l'aide de la question 1) b), donner une primitive de la fonction $x\mapsto xf(x)$. Calculer $\displaystyle\int_{-a}^{a} x f(x)\,\mathrm{d}x$, puis $E(Z)$.
   b. Pour tout réel ~x~, on pose $g(x)=xf(x)$. Montrer que $g'(x)=f(x)-x^2f(x)$. En déduire que :

      $$\int_{-a}^{a} x^2 f(x)\,\mathrm{d}x=P(-a\leqslant Z\leqslant a)-2af(a)$$

   c. On admet que $af(a)$ tend vers ~0~ quand ~a~ tend vers $+\infty$. Calculer la variance de ~Z~ et conclure.
4. **Une analyse de sang.** On étudie un modèle fictif : dans une population imaginaire en bonne santé, le taux de sucre dans le sang à jeun, en g/L, est une variable aléatoire ~X~ qui suit la loi normale de moyenne $\mu=0.90$ et d'écart type $\sigma=0.08$. Ces nombres sont choisis pour l'exercice : ils ne servent pas à lire une vraie analyse.
   a. Montrer que $P(\mu-\sigma\leqslant X\leqslant\mu+\sigma)=P(-1\leqslant Z\leqslant 1)$. Que vaut de même $P(\mu-2\sigma\leqslant X\leqslant\mu+2\sigma)$ ? Ces résultats dépendent-ils des valeurs de $\mu$ et de $\sigma$ ?
   b. Le laboratoire appelle « intervalle de référence » l'intervalle qui va de $\mu-1.96\sigma$ à $\mu+1.96\sigma$. Calculer ses bornes, arrondies à ~0.01~. Quelle part de cette population a un résultat dans cet intervalle ? Un résultat en dehors de l'intervalle prouve-t-il que l'on est malade ?
   c. Une personne en bonne santé fait ~20~ analyses différentes. On suppose que les résultats sont indépendants et que chacun est dans son intervalle de référence avec la probabilité ~0.95~. Calculer la probabilité qu'au moins un résultat soit en dehors. Interpréter.
5. **D'où vient la cloche ?** On lance ~100~ fois une pièce équilibrée et on note ~S~ le nombre de piles.
   a. Donner la loi de ~S~, son espérance et son écart type. À la calculatrice, calculer $P(45\leqslant S\leqslant 55)$.
   b. Moivre a l'idée de remplacer ~S~ par une variable aléatoire ~X~ qui suit la loi normale de même moyenne et de même écart type : ~X=50+5Z~. Mais ~S~ ne prend que des valeurs entières, alors que ~X~ prend toutes les valeurs réelles. On remplace donc chaque entier ~k~ par l'intervalle qui va de ~k-0.5~ à ~k+0.5~. Quel intervalle remplace alors les entiers de ~45~ à ~55~ ? Calculer la probabilité que ~X~ soit dans cet intervalle, puis comparer avec la question 5) a).
   c. On admet un résultat général, le **théorème central limite** : la somme d'un grand nombre de petits effets aléatoires indépendants, dont aucun ne domine les autres, suit à peu près une loi normale. Expliquer pourquoi il s'applique à ~S~. Permet-il de dire que toute grandeur aléatoire suit une loi normale ?
