On considère la fonction $f$, définie sur $[0\,;\,+\infty[$ par :

$$f(x)=x\,\mathrm{e}^{-x}.$$

On note $\mathcal{C}_f$ sa courbe représentative dans un repère orthonormé du plan.

On admet que $f$ est deux fois dérivable sur $[0\,;\,+\infty[$.

On note $f'$ sa dérivée et $f''$ sa dérivée seconde.

1. En remarquant que pour tout $x$ dans $[0\,;\,+\infty[$, on a $f(x)=\dfrac{x}{\mathrm{e}^{x}}$, démontrer que la courbe $\mathcal{C}_f$ possède une asymptote en $+\infty$ dont on donnera une équation.
2. Démontrer que pour tout réel $x$ appartenant à $[0\,;\,+\infty[$ :

   $$f'(x)=(1-x)\,\mathrm{e}^{-x}.$$
3. Dresser le tableau de variations de $f$ sur $[0\,;\,+\infty[$, sur lequel on fera figurer les valeurs aux bornes ainsi que la valeur exacte de l'extremum.
4. Déterminer, sur l'intervalle $[0\,;\,+\infty[$, le nombre de solutions de l'équation

   $$f(x)=\dfrac{367}{1\,000}.$$
5. On admet que pour tout $x$ appartenant à $[0\,;\,+\infty[$ :

   $$f''(x)=\mathrm{e}^{-x}(x-2).$$

   Étudier la convexité de la fonction $f$ sur l'intervalle $[0\,;\,+\infty[$.
6. Soit $a$ un réel appartenant à $[0\,;\,+\infty[$ et $A$ le point de la courbe $\mathcal{C}_f$ d'abscisse $a$.

   On note $T_a$ la tangente à $\mathcal{C}_f$ en $A$.

   On note $H_a$ le point d'intersection de la droite $T_a$ et de l'axe des ordonnées.

   On note $g(a)$ l'ordonnée de $H_a$.

   La situation est représentée sur la figure ci-dessous.

   ```figure
   fenetre: -0.75 ; 3.4 ; -0.35 ; 2.65
   taille: grande
   axes: oui
   graduations: non
   description: La courbe de f part de l'origine, monte jusqu'à un maximum, puis redescend lentement. La tangente Ta touche la courbe au point A d'abscisse a, un peu avant le maximum, et coupe l'axe des ordonnées au point Ha. Une flèche verticale, à gauche de cet axe, va de 0 à la hauteur de Ha : elle représente g(a). Les axes ne portent pas de nombres.
   ---
   pour k de 0 a 67:
       u = 0.05 * k
       v = u + 0.05
       U = point(u, 5 * u * exp(-u), visible=faux)
       V = point(v, 5 * v * exp(-v), visible=faux)
       c = segment(U, V, couleur="rouge")
   A = point(0.77, 1.7826, etiquette="aucune")
   H = point(0, 1.3726, etiquette="aucune")
   t = segment(H, point(2.3, 2.5973, visible=faux))
   p = segment(A, point(0.77, 0, visible=faux), trait="tirets")
   q = segment(H, point(-0.2, 1.3726, visible=faux), trait="tirets")
   w = vecteur(0, 1.3726, ancre=(-0.2, 0), couleur="noir")
   pour k de 1 a 6:
       g = segment(point(0.5 * k, -0.03, visible=faux), point(0.5 * k, 0.03, visible=faux))
   pour k de 1 a 5:
       g = segment(point(-0.03, 0.5 * k, visible=faux), point(0.03, 0.5 * k, visible=faux))
   texte(0.68, 1.98, "A")
   texte(-0.17, 1.52, "Hₐ")
   texte(0.77, -0.17, "a")
   texte(-0.48, 0.68, "g(a)")
   texte(1.62, 2.42, "Tₐ")
   texte(2.4, 1.32, "𝒞", couleur="rouge")
   texte(2.51, 1.25, "f", couleur="rouge")
   ```

   1. Démontrer qu'une équation réduite de la tangente $T_a$ est :

      $$y=\left((1-a)\,\mathrm{e}^{-a}\right)x+a^2\,\mathrm{e}^{-a}.$$
   2. En déduire l'expression de $g(a)$.
   3. Démontrer que $g(a)$ est maximum lorsque $A$ est un point d'inflexion de la courbe $\mathcal{C}_f$.

      *Les traces de recherche, même incomplètes ou infructueuses, seront valorisées.*
