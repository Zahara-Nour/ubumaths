**Partie A**

Soit $p$ la fonction définie sur l'intervalle $[-3\,;\,4]$ par :

$$p(x)=x^3-3x^2+5x+1.$$

1. Déterminer les variations de la fonction $p$ sur l'intervalle $[-3\,;\,4]$.
2. Justifier que l'équation $p(x)=0$ admet sur l'intervalle $[-3\,;\,4]$ une unique solution qui sera notée $\alpha$.
3. Déterminer une valeur approchée du réel $\alpha$ au dixième près.
4. Donner le tableau de signe de la fonction $p$ sur l'intervalle $[-3\,;\,4]$.

**Partie B**

Soit $f$ la fonction définie sur l'intervalle $[-3\,;\,4]$ par :

$$f(x)=\dfrac{\mathrm{e}^{x}}{1+x^2}.$$

On note $\mathcal{C}_f$ sa courbe représentative dans un repère orthogonal.

1.
   1. Déterminer la dérivée de la fonction $f$ sur l'intervalle $[-3\,;\,4]$.
   2. Justifier que la courbe $\mathcal{C}_f$ admet une tangente horizontale au point d'abscisse $1$.
2. Les concepteurs d'un toboggan utilisent la courbe $\mathcal{C}_f$ comme profil d'un toboggan. Ils estiment que le toboggan assure de bonnes sensations si le profil possède au moins deux points d'inflexion.

   *Représentation de la courbe* $\mathcal{C}_f$

   ```figure
   fenetre: -4.2 ; 4.2 ; -0.9 ; 4.2
   taille: grande
   axes: oui
   grille: 1 ; 1
   graduations: oui
   description: Courbe de la fonction f sur l'intervalle [−3 ; 4], dans un quadrillage. Elle part tout près de l'axe des abscisses, monte de plus en plus vite jusque vers l'axe des ordonnées, qu'elle coupe en 1, s'aplatit autour de l'abscisse 1, puis remonte de plus en plus vite jusqu'à environ 3,2 pour x = 4.
   ---
   pour k de 0 a 69:
       a = -3 + 0.1 * k
       b = a + 0.1
       U = point(a , exp(a) / (1 + a * a) , visible=faux)
       V = point(b , exp(b) / (1 + b * b) , visible=faux)
       c = segment(U, V, couleur="rouge")
   texte(2.75, 1.45, "𝒞", couleur="rouge")
   texte(3.03, 1.33, "f", couleur="rouge")
   ```

   *Vue de profil du toboggan*

   ```figure
   fenetre: -3.8 ; 4.3 ; -0.3 ; 4.2
   taille: grande
   description: Vue de profil du toboggan. Le profil avant suit la courbe de f ; la région située dessous, jusqu'au sol, est colorée. Le même profil est redessiné en arrière, décalé vers le haut et la gauche, et relié au premier par un trait à chaque bout.
   ---
   p = polygone(point(-3.00, 0.000, visible=faux), point(-3.00, 0.005, visible=faux), point(-2.80, 0.007, visible=faux), point(-2.60, 0.010, visible=faux), point(-2.40, 0.013, visible=faux), point(-2.20, 0.019, visible=faux), point(-2.00, 0.027, visible=faux), point(-1.80, 0.039, visible=faux), point(-1.60, 0.057, visible=faux), point(-1.40, 0.083, visible=faux), point(-1.20, 0.123, visible=faux), point(-1.00, 0.184, visible=faux), point(-0.80, 0.274, visible=faux), point(-0.60, 0.404, visible=faux), point(-0.40, 0.578, visible=faux), point(-0.20, 0.787, visible=faux), point(0.00, 1.000, visible=faux), point(0.20, 1.174, visible=faux), point(0.40, 1.286, visible=faux), point(0.60, 1.340, visible=faux), point(0.80, 1.357, visible=faux), point(1.00, 1.359, visible=faux), point(1.20, 1.361, visible=faux), point(1.40, 1.370, visible=faux), point(1.60, 1.391, visible=faux), point(1.80, 1.427, visible=faux), point(2.00, 1.478, visible=faux), point(2.20, 1.545, visible=faux), point(2.40, 1.631, visible=faux), point(2.60, 1.735, visible=faux), point(2.80, 1.860, visible=faux), point(3.00, 2.009, visible=faux), point(3.20, 2.183, visible=faux), point(3.40, 2.386, visible=faux), point(3.60, 2.622, visible=faux), point(3.80, 2.895, visible=faux), point(4.00, 3.212, visible=faux), point(4.00, 0.000, visible=faux), couleur="rouge", remplissage="orange", opacite_fond=0.3, epaisseur=1)
   pour k de 0 a 69:
       a = -3 + 0.1 * k
       b = a + 0.1
       U = point(a + -0.5, exp(a) / (1 + a * a) + 0.65, visible=faux)
       V = point(b + -0.5, exp(b) / (1 + b * b) + 0.65, visible=faux)
       c = segment(U, V, couleur="rouge")
   d1 = segment(point(-3, 0.005, visible=faux), point(-3.5, 0.655, visible=faux), couleur="rouge")
   d2 = segment(point(4, 3.212, visible=faux), point(3.5, 3.862, visible=faux), couleur="rouge")
   ```

   1. D'après le graphique ci-dessus, le toboggan semble-t-il assurer de bonnes sensations ? Argumenter.
   2. On admet que la fonction $f''$, dérivée seconde de la fonction $f$, a pour expression pour tout réel $x$ de l'intervalle $[-3\,;\,4]$ :

      $$f''(x)=\dfrac{p(x)\,(x-1)\,\mathrm{e}^{x}}{\left(1+x^2\right)^3}$$

      où $p$ est la fonction définie dans la **partie A**.

      En utilisant l'expression précédente de $f''$, répondre à la question : « le toboggan assure-t-il de bonnes sensations ? ». Justifier.
