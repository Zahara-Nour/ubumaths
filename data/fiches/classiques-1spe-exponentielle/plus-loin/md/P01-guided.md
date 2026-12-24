La **courbe en cloche** apparaît quand on étudie des tailles, des masses ou des erreurs de mesure. On l'obtient avec la fonction $x\mapsto\mathrm{e}^{-x^2/2}$. Pour l'étudier, il faut deux outils de Terminale, expliqués ici au moment où ils servent.

**Outil 1 : dériver une exponentielle.** Soit ~u~ une fonction dérivable. Quand ~h~ est proche de ~0~, l'approximation linéaire donne $u(x+h)\approx u(x)+h\,u'(x)$. De même, $\mathrm{e}^k\approx1+k$ quand ~k~ est proche de ~0~. Avec $k=h\,u'(x)$ :

$$\begin{align*} \mathrm{e}^{u(x+h)} &\approx \mathrm{e}^{u(x)}\times\mathrm{e}^{h\,u'(x)} \\ &\approx \mathrm{e}^{u(x)}\times(1+h\,u'(x)) \\ &\approx \mathrm{e}^{u(x)}+h\times u'(x)\,\mathrm{e}^{u(x)} \end{align*}$$

Le nombre qui multiplie ~h~ est le nombre dérivé. On **admet** donc la règle : la fonction $x\mapsto\mathrm{e}^{u(x)}$ est dérivable et sa dérivée est $x\mapsto u'(x)\,\mathrm{e}^{u(x)}$.

*Exemple.* Pour $x\mapsto\mathrm{e}^{x^3}$, on pose ~u(x)=x^3~. Alors ~u'(x)=3x^2~ et la dérivée est $x\mapsto3x^2\,\mathrm{e}^{x^3}$.

1. Contrôler la règle, puis s'en servir.
   a. Appliquer la règle à $x\mapsto\mathrm{e}^{3x}$. Retrouve-t-on la dérivée de $x\mapsto\mathrm{e}^{ax}$ vue en cours ?
   b. Dériver $x\mapsto\mathrm{e}^{2x+1}$ de deux façons : avec la règle, puis en écrivant $\mathrm{e}^{2x+1}=\mathrm{e}\times\mathrm{e}^{2x}$.
   c. Dériver $x\mapsto\mathrm{e}^{x^2}$.
2. Soit ~f~ la fonction définie sur $\mathbb{R}$ par :

   $$f(x)=\mathrm{e}^{-x^2/2}=\exp\left(-\dfrac{x^2}{2}\right)$$

   a. Démontrer que ~f~ est paire. Que peut-on en déduire pour sa courbe ?
   b. Démontrer que, pour tout réel ~x~, $f'(x)=-x\,f(x)$.
   c. En déduire les variations de ~f~ et son maximum.
   d. Justifier que la courbe de ~f~ est au-dessus de l'axe des abscisses. Calculer ~f(3)~ et ~f(5)~ à la calculatrice. Que semble-t-il se passer quand ~x~ s'éloigne de ~0~ ?
3. Où la cloche change de courbure.

   **Outil 2 : la dérivée seconde.** La dérivée ~f'~ est une fonction ; si elle est dérivable, sa dérivée se note ~f''~ et s'appelle la **dérivée seconde** de ~f~. Son signe donne les variations de ~f'~, c'est-à-dire celles de la pente des tangentes. Si ~f''~ est positive, la pente augmente et la courbe se tourne vers le haut ; si ~f''~ est négative, la pente diminue et la courbe se tourne vers le bas.

   Un **point d'inflexion** est un point de la courbe où ~f''~ s'annule **en changeant de signe**. En ce point, la courbe traverse sa tangente.

   *Exemple.* Pour ~h(x)=x^3-x~, on a ~h'(x)=3x^2-1~, puis ~h''(x)=6x~. La dérivée seconde s'annule en ~0~ ; elle est négative avant, positive après. La courbe a donc un point d'inflexion : l'origine. La tangente y a pour équation ~y=-x~. Comme ~h(x)-(-x)=x^3~, la courbe est sous cette tangente avant ~0~ et au-dessus après.

   ```courbe
   x: -1.6 ; 1.6
   y: -1.5 ; 1.5
   grille: 0.5 ; 0.5
   h(x) = x^3-x   bleu   nom=C_h
   tangente: h ; 0
   taille: moyenne
   description: Courbe de h(x) = x^3 - x et sa tangente en 0, en pointillés ; la courbe est sous la tangente avant 0 et au-dessus après.
   ```

   a. En dérivant le produit $-x\times f(x)$, démontrer que $f''(x)=(x^2-1)\,f(x)$.
   b. Étudier le signe de ~f''(x)~ et en déduire les variations de ~f'~.
   c. Démontrer que la courbe de ~f~ a exactement deux points d'inflexion et donner leurs coordonnées.
   d. Démontrer que la tangente à la courbe au point d'abscisse ~1~ a pour équation $y=\mathrm{e}^{-1/2}(2-x)$. Où coupe-t-elle l'axe des abscisses ?
4. Des tailles. Dans une population (données inventées), la répartition des tailles est décrite par la fonction ~g~ : plus ~g(x)~ est grand, plus les tailles proches de ~x~ centimètres sont fréquentes.

   $$g(x)=\exp\left(-\dfrac{(x-170)^2}{98}\right)$$

   a. Démontrer que $g'(x)=-\dfrac{x-170}{49}\,g(x)$. Quelle est la taille la plus fréquente ?
   b. Démontrer que $g''(x)=\dfrac{(x-170)^2-49}{2401}\,g(x)$. En déduire les abscisses des deux points d'inflexion.
   c. Pour une telle courbe, la distance entre l'abscisse du maximum et celle d'un point d'inflexion est l'**écart type** : il mesure la dispersion des tailles. Combien vaut-il ici ?
