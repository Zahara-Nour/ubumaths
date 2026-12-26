On étudie d'abord la courbe, puis on se sert de sa symétrie : toutes les probabilités se lisent alors dans le petit tableau de valeurs.

1.
   a. Pour tout réel ~x~, $(-x)^2=x^2$, donc ~f(-x)=f(x)~ : **~f~ est paire**. Sa courbe est symétrique par rapport à l'axe des ordonnées.

      Quand ~x~ tend vers $-\infty$ ou vers $+\infty$, $-\dfrac{x^2}{2}$ tend vers $-\infty$, donc l'exponentielle tend vers ~0~. **Les deux limites de ~f~ sont égales à ~0~.**

   b. On pose $u(x)=-\dfrac{x^2}{2}$, donc $u'(x)=-x$. La dérivée de $e^u$ est $u'e^u$, donc :

      $$f'(x)=\dfrac{1}{\sqrt{2\pi}}\times(-x)\,e^{-\frac{x^2}{2}}=-xf(x)$$

      Une exponentielle est strictement positive, donc ~f(x)>0~ : $f'(x)$ est du signe de ~-x~. **~f~ est croissante sur $]-\infty\,;0]$ et décroissante sur $[0\,;+\infty[$.** Son maximum est atteint en ~0~ :

      $$f(0)=\dfrac{1}{\sqrt{2\pi}}\approx0.3989$$

   c. On dérive le produit $-x\times f(x)$ :

      $$\begin{align*} f''(x) &= -f(x)-xf'(x) \\ &= -f(x)+x^2f(x) \\ &= (x^2-1)f(x) \end{align*}$$

      Comme ~f(x)>0~, $f''(x)$ est du signe de ~x^2-1~ : négatif entre ~-1~ et ~1~, positif en dehors. Il change de signe en ~-1~ et en ~1~. **La courbe a deux points d'inflexion, d'abscisses ~-1~ et ~1~**, d'ordonnée $f(1)\approx0.2420$. Elle est concave entre les deux, convexe à l'extérieur.

      ```courbe
      x: -4 ; 4
      y: 0 ; 0.5
      grille: 1 ; 0.1
      f(x) = e^(-x^2/2)/sqrt(2*\pi)   bleu   nom=f
      points: I(-1 ; 0.242), J(1 ; 0.242)
      taille: moyenne
      description: La courbe de f, en forme de cloche, symétrique par rapport à l'axe des ordonnées. Son sommet est à la hauteur 0.4 environ. Les points d'inflexion I et J ont pour abscisses -1 et 1.
      ```

2.
   a. La courbe est symétrique par rapport à l'axe des ordonnées. L'aire à gauche de ~0~ est donc égale à l'aire à droite de ~0~. Leur somme est l'aire totale, égale à ~1~ : **chacune vaut $\dfrac{1}{2}$**.

      La même symétrie échange la partie à gauche de ~-a~ et la partie à droite de ~a~. Leurs aires sont égales : **$P(Z\leqslant -a)=P(Z\geqslant a)$**.

   b. D'après la question 2) a), et comme $P(Z=a)=0$ :

      $$P(Z\leqslant -a)=P(Z\geqslant a)=1-P(Z\leqslant a)$$

      Pour obtenir l'aire entre ~-a~ et ~a~, on enlève à l'aire à gauche de ~a~ celle qui est à gauche de ~-a~ :

      $$\begin{align*} P(-a\leqslant Z\leqslant a) &= P(Z\leqslant a)-P(Z\leqslant -a) \\ &= P(Z\leqslant a)-1+P(Z\leqslant a) \\ &= 2P(Z\leqslant a)-1 \end{align*}$$

   c. On utilise le tableau de l'énoncé :

      $$\begin{align*} P(-1\leqslant Z\leqslant 1) &\approx 2\times0.84134-1 \\ &\approx 0.6827 \\ P(-1.96\leqslant Z\leqslant 1.96) &\approx 2\times0.97500-1 \\ &\approx 0.9500 \\ P(-2\leqslant Z\leqslant 2) &\approx 2\times0.97725-1 \\ &\approx 0.9545 \\ P(-3\leqslant Z\leqslant 3) &\approx 2\times0.99865-1 \\ &\approx 0.9973 \end{align*}$$

3.
   a. D'après la question 1) b), la dérivée de ~-f~ est la fonction $x\mapsto xf(x)$ : **~-f~ en est une primitive**. Donc, comme ~f~ est paire :

      $$\int_{-a}^{a} x f(x)\,\mathrm{d}x=-f(a)+f(-a)=0$$

      Cette intégrale est nulle pour tout ~a>0~, donc sa limite aussi : **$E(Z)=0$**.

   b. On dérive le produit $x\times f(x)$, avec $f'(x)=-xf(x)$ :

      $$g'(x)=f(x)+xf'(x)=f(x)-x^2f(x)$$

      Donc $x^2f(x)=f(x)-g'(x)$. On intègre de ~-a~ à ~a~. L'intégrale de ~f~ est $P(-a\leqslant Z\leqslant a)$. Celle de $g'$ est $g(a)-g(-a)$ :

      $$g(a)-g(-a)=af(a)+af(-a)=2af(a)$$

      On obtient **l'égalité demandée**.

   c. Quand ~a~ tend vers $+\infty$, $P(-a\leqslant Z\leqslant a)$ tend vers l'aire totale, égale à ~1~, et $2af(a)$ tend vers ~0~. La variance de ~Z~ est donc ~1~, et son écart type est $\sqrt{1}=1$. **~Z~ a pour espérance ~0~ et pour écart type ~1~ : elle est bien centrée et réduite.**

4.
   a. On a $X=\mu+\sigma Z$. On enlève $\mu$ à chaque membre, puis on divise par $\sigma$, qui est strictement positif :

      $$\begin{align*} \mu-\sigma\leqslant\mu+\sigma Z &\leqslant\mu+\sigma \\ -\sigma\leqslant\sigma Z &\leqslant\sigma \\ -1\leqslant Z &\leqslant 1 \end{align*}$$

      C'est le même évènement, donc **les deux probabilités sont égales**, à environ ~0.6827~. De même :

      $$\begin{align*} P(\mu-2\sigma\leqslant X\leqslant\mu+2\sigma) &= P(-2\leqslant Z\leqslant 2) \\ &\approx 0.9545 \end{align*}$$

      **Ces résultats ne dépendent ni de $\mu$ ni de $\sigma$.** Pour toute loi normale, environ ~68~ % des valeurs sont à moins d'un écart type de la moyenne, et environ ~95~ % à moins de deux écarts types.

   b. On calcule les deux bornes :

      $$\begin{align*} 0.90-1.96\times0.08 &= 0.7432 \\ 0.90+1.96\times0.08 &= 1.0568 \end{align*}$$

      **L'intervalle de référence va d'environ ~0.74~ g/L à environ ~1.06~ g/L.** Le résultat est dans l'intervalle quand $-1.96\leqslant Z\leqslant1.96$, donc avec une probabilité d'environ ~0.95~ : il contient les résultats d'**environ ~95~ % de cette population**.

      **Non, un résultat en dehors ne prouve pas que l'on est malade.** Toute la population du modèle est en bonne santé, et pourtant environ ~5~ % des personnes sont en dehors. L'intervalle dit ce qui est habituel.

   c. Les résultats sont indépendants. La probabilité que les ~20~ résultats soient tous dans leur intervalle est $0.95^{20}$. On passe à l'évènement contraire :

      $$1-0.95^{20}\approx0.6415$$

      **Une personne en bonne santé a environ ~64~ % de chances d'avoir au moins un résultat en dehors.** Plus on fait d'analyses, plus il est banal que l'une d'elles sorte de son intervalle par le seul hasard.

5.
   a. On répète ~100~ fois la même épreuve, de façon indépendante, avec la probabilité $\dfrac{1}{2}$ d'obtenir pile. **~S~ suit la loi binomiale de paramètres ~100~ et $\dfrac{1}{2}$.** Donc :

      $$\begin{align*} E(S) &= 100\times\dfrac{1}{2}=50 \\ \sigma(S) &= \sqrt{100\times\dfrac{1}{2}\times\dfrac{1}{2}}=5 \end{align*}$$

      La calculatrice donne **$P(45\leqslant S\leqslant 55)\approx0.7287$**. C'est $P(S\leqslant 55)-P(S\leqslant 44)$.

   b. L'entier ~45~ devient l'intervalle de ~44.5~ à ~45.5~, l'entier ~46~ celui de ~45.5~ à ~46.5~, et ainsi de suite jusqu'à ~55~. Mis bout à bout, **ces intervalles forment $[44.5\,;55.5]$**. Avec ~X=50+5Z~ :

      $$\begin{align*} 44.5\leqslant 50+5Z &\leqslant 55.5 \\ -5.5\leqslant 5Z &\leqslant 5.5 \\ -1.1\leqslant Z &\leqslant 1.1 \end{align*}$$

      D'après la question 2) b) :

      $$\begin{align*} P(-1.1\leqslant Z\leqslant 1.1) &\approx 2\times0.86433-1 \\ &\approx 0.7287 \end{align*}$$

      **Les deux résultats sont égaux à $10^{-4}$ près** : la loi normale remplace très bien cette loi binomiale.

   c. On note ~1~ quand un lancer donne pile et ~0~ quand il donne face. Alors ~S~ est la somme de ~100~ nombres aléatoires indépendants, et chacun compte peu dans le total : **le théorème s'applique à ~S~**.

      **Non, beaucoup de grandeurs aléatoires ne suivent pas une loi normale.** Le théorème parle seulement d'une somme de nombreux petits effets indépendants. Par exemple, le résultat d'un seul dé équilibré suit une loi uniforme sur six valeurs. Et une durée qui suit une loi exponentielle a une densité toujours décroissante, sans symétrie : ce n'est pas une cloche.
