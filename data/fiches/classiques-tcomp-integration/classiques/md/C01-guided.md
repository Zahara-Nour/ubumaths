En 1647, le jésuite Grégoire de Saint-Vincent publie une propriété étonnante des aires sous l'hyperbole. Peu après, on comprend qu'elle cache les logarithmes.

Soit $f$ la fonction définie sur $]0\,;+\infty[$ par $f(x)=\dfrac{1}{x}$. Pour $0<a<b$, on note $A(a\,;b)$ l'aire sous la courbe de $f$ entre les abscisses $a$ et $b$. Avant la question 4, ne pas utiliser la fonction $\ln$.

1. Encadrer une aire. On coupe $[1\,;2]$ en $4$ intervalles de même largeur. Sur chacun, on construit un rectangle sous la courbe et un rectangle qui la dépasse.

   ```figure
   fenetre: -0.75 ; 11.5 ; -0.8 ; 6
   taille: grande
   description: La courbe décroissante de f entre 0.88 et 2.15. L'intervalle de 1 à 2 est coupé en quatre parties égales. Sur chacune, un rectangle bleu dépasse la courbe et un rectangle orange reste en dessous.
   ---
   pour i de 0 a 3:
     a = 1 + i/4
     b = a + 1/4
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(1/a), visible=faux), point(5*a, 5*(1/a), visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(1/b), visible=faux), point(5*a, 5*(1/b), visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   pour i de 0 a 39:
     p = 0.88 + i*1.27/40
     q = p + 1.27/40
     segment(point(5*p, 5*(1/p), visible=faux), point(5*q, 5*(1/q), visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(11.35, 0, visible=faux), couleur="gris")
   vecteur(point(0, 0, visible=faux), point(0, 5.9, visible=faux), couleur="gris")
   segment(point(0, 5, visible=faux), point(5, 5, visible=faux), couleur="gris", trait="tirets")
   texte(5, -0.45, "1")
   texte(10, -0.45, "2")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.45, "0")
   ```

   a. Calculer la somme des aires des rectangles sous la courbe, puis celle des rectangles qui la dépassent. En déduire un encadrement de $A(1\,;2)$, avec des bornes arrondies au millième.
   b. On prend maintenant $n$ intervalles de même largeur. On note $s_n$ la somme basse et $S_n$ la somme haute. Montrer que :

      $$\begin{align*} s_n &= \dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n} \\ S_n &= \dfrac{1}{n}+\dfrac{1}{n+1}+\ldots+\dfrac{1}{2n-1} \end{align*}$$

   c. Montrer que $S_n-s_n=\dfrac{1}{2n}$. Quelle valeur de $n$ suffit pour encadrer $A(1\,;2)$ avec un écart de $0.001$ ?
2. La propriété. Soit $k$ un réel strictement positif.
   a. Soit $0<p<q$. Comparer l'aire du rectangle de base $[p\,;q]$ et de hauteur $\dfrac{1}{p}$ avec l'aire du rectangle de base $[kp\,;kq]$ et de hauteur $\dfrac{1}{kp}$. Même question avec les hauteurs $\dfrac{1}{q}$ et $\dfrac{1}{kq}$.
   b. On coupe $[a\,;b]$ et $[ka\,;kb]$ en $n$ intervalles de même largeur. Pourquoi les aires $A(a\,;b)$ et $A(ka\,;kb)$ ont-elles la même somme basse et la même somme haute ?
   c. Montrer que l'écart entre ces deux sommes est $\dfrac{b-a}{n}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$. En déduire que $A(ka\,;kb)=A(a\,;b)$.
   d. Comparer $A(1\,;2)$, $A(3\,;6)$ et $A(10\,;20)$.
3. Des produits et des sommes. Pour $x\geqslant1$, on pose $L(x)=A(1\,;x)$, avec $L(1)=0$.
   a. Soit $x\geqslant1$ et $y\geqslant1$. À l'aide de la relation de Chasles et de la question 2), montrer que $L(xy)=L(x)+L(y)$.
   b. Montrer que $L(2)\geqslant\dfrac{1}{2}$, puis que $L(2^n)=n\,L(2)$ pour tout entier $n\geqslant1$.
   c. Justifier que $L(1\,024)\geqslant5$. La courbe se rapproche de l'axe des abscisses. L'aire $L(x)$ reste-t-elle pour autant inférieure à un nombre fixé ?
4. Avec les outils d'aujourd'hui.
   a. Exprimer $A(a\,;b)$ à l'aide de la fonction $\ln$. Que vaut $L(x)$ ?
   b. Retrouver en une ligne l'égalité $A(ka\,;kb)=A(a\,;b)$.
   c. Pour quelle abscisse $b>1$ a-t-on $A(1\,;b)=1$ ?
5. Partager une surface.
   a. On veut couper la surface située sous la courbe, entre les abscisses $1$ et $16$, en quatre parts de même aire, par des droites verticales. À quelles abscisses faut-il couper ?
   b. Soit $0<a<b$. Montrer que la droite verticale d'abscisse $\sqrt{ab}$ coupe en deux parts de même aire la surface située entre les abscisses $a$ et $b$. Où couper entre $1$ et $100$ ?
6. Calculer $\ln(2)$ sans calculatrice scientifique. En 1668, William Brouncker remplit la surface comprise entre les abscisses $1$ et $2$ avec des rectangles de plus en plus petits.

   ```figure
   fenetre: 3.9 ; 11 ; -0.65 ; 5.6
   taille: grande
   description: La surface sous la courbe de f entre 1 et 2, remplie en partie par quatre rectangles qui ne se chevauchent pas. Le rectangle 1 va de 1 à 2, du bas à la hauteur 1/2. Le rectangle 2 est posé dessus, à gauche. Le rectangle 3 est posé sur la moitié gauche du rectangle 2. Le rectangle 4 est posé sur le rectangle 1, à droite du rectangle 2.
   ---
   polygone(point(5, 0, visible=faux), point(10, 0, visible=faux), point(10, 2.5, visible=faux), point(5, 2.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2)
   polygone(point(5, 2.5, visible=faux), point(7.5, 2.5, visible=faux), point(7.5, 3.3333, visible=faux), point(5, 3.3333, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   polygone(point(5, 3.3333, visible=faux), point(6.25, 3.3333, visible=faux), point(6.25, 4, visible=faux), point(5, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.3)
   polygone(point(7.5, 2.5, visible=faux), point(8.75, 2.5, visible=faux), point(8.75, 2.8571, visible=faux), point(7.5, 2.8571, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.3)
   segment(point(5, 4, visible=faux), point(5, 5, visible=faux), couleur="gris")
   pour i de 0 a 39:
     p = 0.92 + i*1.23/40
     q = p + 1.23/40
     segment(point(5*p, 5*(1/p), visible=faux), point(5*q, 5*(1/q), visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(4.3, 0, visible=faux), point(10.9, 0, visible=faux), couleur="gris")
   texte(5, -0.35, "1")
   texte(6.25, -0.35, "5/4")
   texte(7.5, -0.35, "3/2")
   texte(8.75, -0.35, "7/4")
   texte(10, -0.35, "2")
   texte(4.6, 2.5, "1/2")
   texte(4.6, 3.335, "2/3")
   texte(7.5, 1.25, "1")
   texte(6.25, 2.915, "2")
   texte(5.625, 3.665, "3")
   texte(8.125, 2.68, "4")
   ```

   a. Calculer l'aire de chacun des quatre rectangles. Vérifier que ces aires sont $\dfrac{1}{1\times2}$, $\dfrac{1}{3\times4}$, $\dfrac{1}{5\times6}$ et $\dfrac{1}{7\times8}$, et que leur somme est égale à $s_4$. Le rectangle 3 est compris entre les hauteurs $\dfrac{2}{3}$ et $\dfrac{4}{5}$ ; le rectangle 4, entre $\dfrac{1}{2}$ et $\dfrac{4}{7}$.
   b. On continue à remplir les trous de la même façon. On admet que, pour tout entier $n\geqslant1$ :

      $$\dfrac{1}{1\times2}+\dfrac{1}{3\times4}+\ldots+\dfrac{1}{(2n-1)\times2n}=s_n$$

      À l'aide de la question 1), montrer que $0\leqslant\ln(2)-s_n\leqslant\dfrac{1}{2n}$. En déduire la limite de $s_n$.
   c. Compléter la fonction suivante, qui renvoie cette somme de $n$ fractions. L'exécuter pour $n=1\,000$. Que peut-on dire de l'erreur commise sur $\ln(2)$ ?

      ```python
      def brouncker(n):
          s = 0
          for i in range(1, n + 1):
              s = s + .........
          return s
      ```
