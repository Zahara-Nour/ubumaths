Comment calculer $\pi$ avec seulement des additions, des multiplications et des racines carrées ? On calcule l'aire d'un quart de disque, avec des rectangles, puis avec mieux que des rectangles.

Soit $f$ la fonction définie sur $[0\,;1]$ par $f(x)=\sqrt{1-x^2}$. On admet que $f$ est continue. Le repère est orthonormé, d'origine $O$.

1. Des rectangles. On coupe $[0\,;1]$ en $n$ intervalles de même largeur. On note $s_n$ l'aire totale des rectangles sous la courbe et $S_n$ celle des rectangles qui la dépassent. La figure montre le cas $n=5$.

   ```figure
   fenetre: -0.7 ; 5.8 ; -0.65 ; 5.8
   taille: moyenne
   description: Un quart de cercle de centre O, du point de coordonnées 0 et 1 au point de coordonnées 1 et 0. L'intervalle de 0 à 1 est coupé en cinq parties égales. Sur chacune, un rectangle bleu dépasse la courbe et un rectangle orange reste en dessous. Le dernier rectangle orange est de hauteur nulle.
   ---
   pour i de 0 a 4:
     a = i/5
     b = a + 1/5
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(sqrt(1 - a^2)), visible=faux), point(5*a, 5*(sqrt(1 - a^2)), visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
   pour i de 0 a 3:
     a = i/5
     b = a + 1/5
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(sqrt(1 - b^2)), visible=faux), point(5*a, 5*(sqrt(1 - b^2)), visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   arc(point(0, 0, visible=faux), rayon=5, debut=0, fin=90, couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(5.7, 0, visible=faux), couleur="gris")
   vecteur(point(0, 0, visible=faux), point(0, 5.7, visible=faux), couleur="gris")
   texte(5, -0.35, "1")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.35, "O")
   ```

   a. Montrer que $\displaystyle\int_0^1 f(x)\,\mathrm{d}x=\dfrac{\pi}{4}$. Sans calculer de dérivée, justifier que $f$ est décroissante.
   b. Montrer que $4s_n\leqslant\pi\leqslant4S_n$, puis exprimer en fonction de $n$ l'écart entre ces deux bornes. Quelle valeur de $n$ faut-il pour un écart de $10^{-6}$ ?
   c. Écrire en Python une fonction qui renvoie ces deux bornes. L'exécuter pour $n=10$, $n=100$ et $n=1\,000$.
2. Des trapèzes. Sur chaque intervalle, on remplace l'arc par sa corde, c'est-à-dire le segment qui joint ses deux extrémités. On note $T_n$ l'aire totale obtenue. Exprimer $T_n$ en fonction de $s_n$ et $S_n$. Le nombre $4T_n$ est-il plus petit ou plus grand que $\pi$ ? Le calculer pour $n=1\,000$. Près de quel bord les cordes s'éloignent-elles le plus de l'arc ?
3. L'idée de Newton : éviter ce bord. On note $J=\displaystyle\int_0^{\frac{1}{2}} f(x)\,\mathrm{d}x$. Le point $H$ a pour coordonnées $\left(\dfrac{1}{2}\,;0\right)$ et le point $P$ est le point de l'arc d'abscisse $\dfrac{1}{2}$.

   ```figure
   fenetre: -0.7 ; 5.8 ; -0.65 ; 5.8
   taille: moyenne
   description: Un quart de cercle de centre O. Le point H est sur l'axe des abscisses, d'abscisse 1/2. Le point P est sur l'arc, juste au-dessus de H. Le triangle OHP est bleu. Le secteur de disque compris entre l'axe des ordonnées et le segment OP est orange.
   ---
   C = point(0, 0, visible=faux)
   H = point(2.5, 0, visible=faux)
   P = point(2.5, 4.3301, visible=faux)
   B = point(0, 5, visible=faux)
   c = arc(C, rayon=5, debut=0, fin=90, couleur="noir", epaisseur=2)
   zone(C, P, c, B, remplissage="orange", opacite_fond=0.4)
   polygone(C, H, P, couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   vecteur(C, point(5.7, 0, visible=faux), couleur="gris")
   vecteur(C, point(0, 5.7, visible=faux), couleur="gris")
   texte(2.5, -0.35, "H")
   texte(2.75, 4.65, "P")
   texte(5, -0.35, "1")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.35, "O")
   ```

   Montrer que $\pi=12J-\dfrac{3\sqrt{3}}{2}$. Si l'on encadre $J$ avec $n$ rectangles sur $\left[0\,;\dfrac{1}{2}\right]$, quel est l'écart entre les deux bornes obtenues pour $\pi$ ? Que gagne-t-on par rapport à la question 1) ?
4. Des cordes et des tangentes. On coupe $\left[0\,;\dfrac{1}{2}\right]$ en $n$ intervalles de même largeur. Avec les cordes, on obtient des trapèzes, d'aire totale $U_n$. Avec les tangentes, on procède ainsi : sur chaque intervalle, on remplace l'arc par la tangente à la courbe au point dont l'abscisse $m$ est le milieu de l'intervalle. On note $M_n$ l'aire totale sous ces tangentes. On admet que l'arc est au-dessous de ses tangentes.
   a. Montrer que, sur un intervalle de milieu $m$, l'aire sous la tangente est $\dfrac{1}{2n}\times f(m)$. En déduire un encadrement de $\pi$ à l'aide de $U_n$ et de $M_n$.
   b. Programmer cet encadrement et l'exécuter pour $n=100$. Quelle est la valeur de $\pi$ arrondie à $10^{-4}$ ? Combien de rectangles faudrait-il à la question 1) pour obtenir le même écart ?
