Soit $g$ la fonction définie sur l'intervalle $]0\,;\,+\infty[$ par

$$g(x)=1+x^2\left(1-2\ln(x)\right).$$

La fonction $g$ est dérivable sur l'intervalle $]0\,;\,+\infty[$ et on note $g'$ sa fonction dérivée.

On appelle $\mathcal{C}$ la courbe représentative de la fonction $g$ dans un repère orthonormé du plan.

**Partie A**

1. Justifier que $g(\mathrm{e})$ est strictement négatif.
2. Justifier que $\lim\limits_{x\to+\infty}g(x)=-\infty$.
3.
   1. Montrer que, pour tout $x$ appartenant à l'intervalle $]0\,;\,+\infty[$, $g'(x)=-4x\ln(x)$.
   2. Étudier le sens de variation de la fonction $g$ sur l'intervalle $]0\,;\,+\infty[$.
   3. Montrer que l'équation $g(x)=0$ admet une unique solution, notée $\alpha$, sur l'intervalle $[1\,;\,+\infty[$.
   4. Donner un encadrement de $\alpha$ d'amplitude $10^{-2}$.
4. Déduire de ce qui précède le signe de la fonction $g$ sur l'intervalle $[1\,;\,+\infty[$.

**Partie B**

1. On admet que, pour tout $x$ appartenant à l'intervalle $[1\,;\,\alpha]$, $g''(x)=-4\left(\ln(x)+1\right)$.

   Justifier que la fonction $g$ est concave sur l'intervalle $[1\,;\,\alpha]$.
2. Sur la figure ci-dessous, $A$ et $B$ sont les points de la courbe $\mathcal{C}$ d'abscisses respectives $1$ et $\alpha$.

   ```figure
   fenetre: -0.35 ; 2.6 ; -0.35 ; 2.95
   taille: moyenne
   axes: oui
   graduations: non
   description: La courbe C sur l'intervalle [1 ; α]. Elle part du point A(1 ; 2), descend de plus en plus vite et arrive au point B, sur l'axe des abscisses, à l'abscisse α un peu inférieure à 2. Une droite verticale en tirets passe par A.
   ---
   q1 = segment(point(2, 0, visible=faux), point(2, 2.95, visible=faux), couleur="gris", epaisseur=1)
   q2 = segment(point(0, 1, visible=faux), point(2.6, 1, visible=faux), couleur="gris", epaisseur=1)
   q3 = segment(point(0, 2, visible=faux), point(2.6, 2, visible=faux), couleur="gris", epaisseur=1)
   d = segment(point(1, 0, visible=faux), point(1, 2.95, visible=faux), couleur="noir", trait="tirets")
   pour k de 0 a 24:
       a = 1 + 0.0358 * k
       b = a + 0.0358
       U = point(a, 1 + a * a * (1 - 2 * ln(a)), visible=faux)
       V = point(b, 1 + b * b * (1 - 2 * ln(b)), visible=faux)
       c = segment(U, V, couleur="rouge")
   A = point(1, 2, etiquette="haut-gauche", couleur="noir", forme="croix")
   B = point(1.895, 0, etiquette="haut-droite", couleur="noir", forme="croix")
   texte(1, -0.18, "1")
   texte(1.895, -0.18, "α")
   texte(-0.15, 1, "1")
   texte(-0.15, 2, "2")
   texte(1.75, 1.45, "𝒞", couleur="rouge")
   ```
   1. Déterminer l'équation réduite de la droite $(AB)$.
   2. En déduire que pour tout réel $x$ appartenant à l'intervalle $[1\,;\,\alpha]$, $g(x)\geqslant\dfrac{-2}{\alpha-1}x+\dfrac{2\alpha}{\alpha-1}$.
