Comment calculer $\pi$ avec seulement des additions, des multiplications et des racines carrées ? On calcule l'aire d'un quart de disque, avec des rectangles, puis avec mieux que des rectangles.

Soit $f$ la fonction définie sur $[0\,;1]$ par $f(x)=\sqrt{1-x^2}$. On note $I=\displaystyle\int_0^1 f(x)\,\mathrm{d}x$. On admet que $f$ est continue. Le repère est orthonormé, d'origine $O$.

1. Le quart de disque.
   a. Un point de coordonnées $(x\,;y)$, avec $x\geqslant0$ et $y\geqslant0$, est sur le cercle de centre $O$ et de rayon $1$. Montrer que $y=f(x)$. En déduire que $I=\dfrac{\pi}{4}$.
   b. Sans calculer de dérivée, justifier que $f$ est décroissante sur $[0\,;1]$.
2. Cinq rectangles. On coupe $[0\,;1]$ en $5$ intervalles de même largeur. On note $s_5$ l'aire totale des rectangles sous la courbe et $S_5$ celle des rectangles qui la dépassent.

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

   a. Exprimer $s_5$ et $S_5$ à l'aide de valeurs de $f$.
   b. En déduire que $2.63<\pi<3.44$.
3. Davantage de rectangles. On coupe maintenant $[0\,;1]$ en $n$ intervalles de même largeur. On note $s_n$ et $S_n$ les deux sommes.
   a. Montrer que $S_n-s_n=\dfrac{1}{n}$. En déduire l'écart entre les deux bornes de l'encadrement $4s_n\leqslant\pi\leqslant4S_n$.
   b. Quelle valeur de $n$ faut-il pour que cet écart soit $0.01$ ? Et pour $10^{-6}$ ?
   c. Compléter la fonction `bornes(n)`, qui renvoie $4s_n$ et $4S_n$. L'exécuter pour $n=10$, $n=100$ et $n=1\,000$.

      ```python
      from math import sqrt

      def f(x):
          return sqrt(1 - x**2)

      def bornes(n):
          bas = 0
          haut = 0
          for i in range(n):
              haut = haut + f(i / n) / n
              bas = bas + .........
          return 4 * bas, 4 * haut
      ```
4. Des trapèzes. Sur chaque intervalle, on remplace l'arc par sa corde, c'est-à-dire le segment qui joint ses deux extrémités. On obtient $n$ trapèzes (le dernier est un triangle), d'aire totale $T_n$.
   a. Montrer que l'aire de chaque trapèze est la moyenne des aires des deux rectangles. En déduire que $T_n=\dfrac{s_n+S_n}{2}$.
   b. Pourquoi a-t-on $4T_n\leqslant\pi$ ? Calculer $4T_n$ pour $n=10$, $n=100$ et $n=1\,000$, à l'aide de la question 3). Comparer avec les rectangles.
   c. Sur la figure de la question 2), dans lequel des cinq intervalles la corde s'éloigne-t-elle le plus de l'arc ?
5. L'idée de Newton : éviter le bord droit. On note $J=\displaystyle\int_0^{\frac{1}{2}} f(x)\,\mathrm{d}x$. Le point $H$ a pour coordonnées $\left(\dfrac{1}{2}\,;0\right)$ et le point $P$ est le point de l'arc d'abscisse $\dfrac{1}{2}$.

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

   a. Calculer l'aire du triangle $OHP$. Calculer l'angle $\widehat{HOP}$, puis l'angle du secteur de disque colorié en orange.
   b. En déduire que $J=\dfrac{\pi}{12}+\dfrac{\sqrt{3}}{8}$, puis que $\pi=12J-\dfrac{3\sqrt{3}}{2}$.
   c. On encadre $J$ avec $n$ rectangles sur $\left[0\,;\dfrac{1}{2}\right]$. Montrer que l'encadrement de $\pi$ obtenu a pour écart $\dfrac{6-3\sqrt{3}}{n}$. Comparer avec la question 3).
6. Des cordes et des tangentes. On coupe $\left[0\,;\dfrac{1}{2}\right]$ en $n$ intervalles de même largeur. Avec les cordes, on obtient des trapèzes, d'aire totale $U_n$. Avec les tangentes, on procède ainsi : sur chaque intervalle, on remplace l'arc par la tangente à la courbe au point dont l'abscisse $m$ est le milieu de l'intervalle. On note $M_n$ l'aire totale sous ces tangentes. On admet que l'arc est au-dessous de ses tangentes.
   a. Montrer que, sur un intervalle de milieu $m$, l'aire sous la tangente est $\dfrac{1}{2n}\times f(m)$.
   b. Justifier que $12\,U_n-\dfrac{3\sqrt{3}}{2}\leqslant\pi\leqslant12M_n-\dfrac{3\sqrt{3}}{2}$.
   c. Compléter la fonction `newton(n)`, qui renvoie ces deux bornes. L'exécuter pour $n=100$. Quelle est la valeur de $\pi$ arrondie à $10^{-4}$ ? Combien de rectangles faudrait-il à la question 3) pour obtenir le même écart ?

      ```python
      def newton(n):
          d = 1 / (2 * n)
          U = 0
          M = 0
          for i in range(n):
              a = i * d
              b = a + d
              m = (a + b) / 2
              U = U + .........
              M = M + .........
          c = 3 * sqrt(3) / 2
          return 12 * U - c, 12 * M - c
      ```
