Dans les trois tirages, tout dépend d'une seule grandeur : la distance du centre à la corde. Mais cette distance n'a pas la même loi d'un tirage à l'autre.

1.
   a. Le triangle est équilatéral, donc ses trois sommets partagent le tour du centre en trois angles égaux. L'angle formé par $[OB]$ et $[OC]$ mesure donc ~120~°. Soit ~H~ le milieu de $[BC]$. Le triangle ~OBC~ est isocèle en ~O~, donc $(OH)$ est perpendiculaire à $(BC)$ et partage cet angle en deux angles de ~60~°. Dans le triangle ~OHB~ rectangle en ~H~, avec ~OB=1~ :

      $$\begin{align*} OH &= \cos(60°)=\dfrac{1}{2} \\ HB &= \sin(60°)=\dfrac{\sqrt{3}}{2} \end{align*}$$

      **Le centre est à la distance $\dfrac{1}{2}$ du côté, et $BC=2HB=\sqrt{3}$.**

   b. Soit ~I~ le milieu de $[MN]$. Si ~d=0~, la corde est un diamètre et la formule donne bien ~2~. Sinon, le triangle ~OIM~ est rectangle en ~I~, avec ~OI=d~ et ~OM=1~. D'après le théorème de Pythagore, $IM^2=1-d^2$. Donc :

      $$MN=2IM=2\sqrt{1-d^2}$$

   c. La corde est longue quand $2\sqrt{1-d^2}>\sqrt{3}$. Les deux membres sont positifs, donc on peut comparer leurs carrés :

      $$\begin{align*} 4(1-d^2) &> 3 \\ 1-d^2 &> \dfrac{3}{4} \\ d^2 &< \dfrac{1}{4} \end{align*}$$

      Chaque inégalité est équivalente à la précédente. Comme $d\geqslant0$, **la corde est longue si et seulement si $d<\dfrac{1}{2}$**.

2.
   a. Le cercle a pour longueur $2\pi$. Les trois arcs sont égaux : **chacun mesure $\dfrac{2\pi}{3}$**.

      On fait partir ~N~ du point ~M~, qui est aussi le sommet ~A~, et on le fait avancer sur le cercle. La corde $[MN]$ s'allonge jusqu'au point opposé à ~M~, puis elle raccourcit. Elle a exactement la longueur du côté quand ~N~ passe en ~B~ et quand il passe en ~C~. **La corde est donc longue quand ~N~ est sur l'arc de ~B~ à ~C~ qui ne contient pas ~A~**, extrémités exclues.

      ```figure
      fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
      taille: petite
      description: Le cercle et le triangle équilatéral de sommets M, B et C. L'arc de B à C qui ne contient pas M est en orange. La corde MN, en bleu, arrive sur cet arc.
      ---
      O = point(0, 0, etiquette="gauche")
      M = point(0, 1, etiquette="haut")
      B = point(-0.866, -0.5, etiquette="bas-gauche")
      C = point(0.866, -0.5, etiquette="bas-droite")
      N = point(0.342, -0.940, etiquette="bas-droite")
      cercle(O, rayon=1, couleur="noir")
      polygone(M, B, C, couleur="gris")
      arc(O, rayon=1, debut=210, fin=330, couleur="orange", epaisseur=4)
      segment(M, N, couleur="bleu", epaisseur=2)
      ```

   b. Le point ~N~ est choisi au hasard sur le cercle, quelle que soit la position de ~M~. La probabilité cherchée est donc la longueur de cet arc divisée par celle du cercle :

      $$\dfrac{2\pi}{3}\div(2\pi)=\dfrac{1}{3}$$

      **Au premier tirage, la corde est longue avec la probabilité $\dfrac{1}{3}$.** Les extrémités de l'arc ne changent rien : tomber exactement sur ~B~ ou sur ~C~ a une probabilité nulle.

3.
   a. Le point ~I~ est choisi au hasard sur un segment de longueur ~1~, dont ~O~ est une extrémité. **~D~ suit la loi uniforme sur $[0\,;1]$**, quel que soit le rayon choisi. D'après la question 1) c), la corde est longue si ~D~ est inférieur à $\dfrac{1}{2}$ :

      $$P\left(D<\dfrac{1}{2}\right)=\dfrac{1}{2}$$

      **Au deuxième tirage, la corde est longue avec la probabilité $\dfrac{1}{2}$.** Sur la figure, le point ~I~ doit tomber sur la moitié orange du rayon.

      ```figure
      fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
      taille: petite
      description: Le cercle et un rayon OR. La première moitié du rayon, du côté de O, est en orange. Le point I est dans cette moitié et la corde bleue a pour milieu I ; la corde grise en tirets le coupe plus loin.
      ---
      O = point(0, 0, etiquette="gauche")
      R = point(1, 0, etiquette="droite")
      H = point(0.5, 0, visible=faux)
      I = point(0.25, 0, etiquette="bas-droite")
      cercle(O, rayon=1, couleur="noir")
      segment(H, R, couleur="noir")
      segment(O, H, couleur="orange", epaisseur=4)
      segment(point(0.25, 0.968, visible=faux), point(0.25, -0.968, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.8, 0.6, visible=faux), point(0.8, -0.6, visible=faux), couleur="gris", trait="tirets")
      ```

   b. Pour ~x~ dans $[0\,;1]$, l'égalité $y=\sqrt{1-x^2}$ signifie que $y\geqslant0$ et ~x^2+y^2=1~. **C'est un quart du cercle de centre ~O~ et de rayon ~1~.** L'aire sous cette courbe est celle d'un quart de disque :

      $$\int_0^1\sqrt{1-x^2}\,\mathrm{d}x=\dfrac{\pi}{4}$$

      L'intervalle $[0\,;1]$ a pour longueur ~1~, donc la valeur moyenne est égale à l'intégrale :

      $$\int_0^1 2\sqrt{1-x^2}\,\mathrm{d}x=2\times\dfrac{\pi}{4}=\dfrac{\pi}{2}\approx1.5708$$

      **La corde mesure en moyenne $\dfrac{\pi}{2}$, soit environ ~1.57~.** C'est un peu moins que le côté du triangle, car $\sqrt{3}\approx1.73$.

4.
   a. L'évènement $\{D\leqslant x\}$ signifie que ~I~ est dans le disque de centre ~O~ et de rayon ~x~. On divise l'aire de ce disque par celle du disque entier :

      $$P(D\leqslant x)=\dfrac{\pi x^2}{\pi\times1^2}=x^2$$

      Une valeur précise de ~D~ a une probabilité nulle : dans le disque, le cercle de rayon $\dfrac{1}{2}$ a une aire nulle. Donc :

      $$P\left(D<\dfrac{1}{2}\right)=\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$$

      **Au troisième tirage, la corde est longue avec la probabilité $\dfrac{1}{4}$.** Sur la figure, le point ~I~ doit tomber dans le petit disque orange.

      ```figure
      fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
      taille: petite
      description: Le cercle, le triangle équilatéral en gris et, en orange, le disque de centre O et de rayon 0.5, qui touche les côtés du triangle. Le point I est dans ce disque et la corde de milieu I est en bleu.
      ---
      O = point(0, 0, etiquette="bas")
      I = point(-0.2, 0.25, etiquette="haut")
      cercle(O, rayon=1, couleur="noir")
      cercle(O, rayon=0.5, couleur="orange", remplissage="orange", opacite_fond=0.35)
      polygone(point(0, 1, visible=faux), point(-0.866, -0.5, visible=faux), point(0.866, -0.5, visible=faux), couleur="gris")
      segment(point(-0.9396, -0.3417, visible=faux), point(0.5396, 0.8417, visible=faux), couleur="bleu", epaisseur=2)
      ```

   b. La densité est la dérivée de la fonction de répartition $x\mapsto x^2$ : **~f(x)=2x~ sur $[0\,;1]$**. Donc :

      $$E(D)=\int_0^1 x\times2x\,\mathrm{d}x$$

      Une primitive de $x\mapsto2x^2$ est $x\mapsto\dfrac{2x^3}{3}$, donc :

      $$E(D)=\left[\dfrac{2x^3}{3}\right]_0^1=\dfrac{2}{3}$$

      Au deuxième tirage, ~D~ suit la loi uniforme sur $[0\,;1]$, et sa moyenne est $\dfrac{1}{2}$. **Au troisième tirage, la corde est en moyenne plus loin du centre.** En effet, un disque a beaucoup plus de place près du bord que près du centre : un point choisi au hasard dans le disque est donc plus souvent loin du centre. Les cordes sont plus courtes.

5.
   a. **Les trois calculs sont justes.** Ce sont trois expériences différentes, et la distance ~D~ n'y suit pas la même loi. L'expression « tracer une corde au hasard » ne dit pas comment on la tire. **La question de Bertrand n'a donc pas de réponse tant que l'on n'a pas choisi le tirage** : la probabilité est $\dfrac{1}{3}$, $\dfrac{1}{2}$ ou $\dfrac{1}{4}$ selon le modèle.

   b. Dans `tirage1`, ~x~ et ~y~ sont **les coordonnées du milieu de la corde** : ce sont les moyennes des coordonnées de ~M~ et de ~N~. La fonction renvoie la distance de ce milieu à l'origine.

      Dans `tirage3`, on choisit un point au hasard dans le carré formé des points dont les deux coordonnées sont entre ~-1~ et ~1~. Ce point n'est pas toujours dans le disque. **La boucle `while` recommence jusqu'à ce qu'il y soit.** Le départ ~x=1~, ~y=1~ est en dehors du disque, donc la boucle est faite au moins une fois.

      Au deuxième tirage, la distance suit la loi uniforme sur $[0\,;1]$ : c'est ce qu'imite `random()`. On écrit, à la suite des fonctions de l'énoncé :

      ```python
      def tirage2():
          return random()

      n = 100000
      c1 = 0
      c2 = 0
      c3 = 0
      for i in range(n):
          if tirage1() < 0.5:
              c1 = c1 + 1
          if tirage2() < 0.5:
              c2 = c2 + 1
          if tirage3() < 0.5:
              c3 = c3 + 1
      print(c1 / n, c2 / n, c3 / n)
      ```

      Une exécution affiche trois nombres proches de ~0.333~, de ~0.5~ et de ~0.25~. Les résultats changent à chaque exécution mais, avec ~100000~ essais, l'écart dépasse rarement ~0.005~. **La simulation confirme les trois calculs** : trois programmes différents, trois fréquences différentes.

6.
   a. Première lecture : on divise les longueurs des intervalles.

      $$P(X\leqslant1)=\dfrac{1}{2}$$

      Seconde lecture :

      $$P(Y\leqslant1)=\dfrac{1}{4}$$

      Un côté est inférieur ou égal à ~1~ cm exactement quand l'aire est inférieure ou égale à ~1~ cm². **C'est le même évènement, et pourtant on trouve deux probabilités** : les deux lectures sont deux modèles différents.

   b. Le côté ~X~ est positif, donc $X^2\leqslant s$ équivaut à $X\leqslant\sqrt{s}$. Comme $0\leqslant s\leqslant4$, le nombre $\sqrt{s}$ est entre ~0~ et ~2~ :

      $$P(Y\leqslant s)=P(X\leqslant\sqrt{s})=\dfrac{\sqrt{s}}{2}$$

      Si ~Y~ suivait la loi uniforme sur $[0\,;4]$, on aurait $P(Y\leqslant s)=\dfrac{s}{4}$. Pour ~s=1~, la formule trouvée donne $\dfrac{1}{2}$ et non $\dfrac{1}{4}$. **L'aire ne suit donc pas une loi uniforme** : si le côté est choisi uniformément, les petites aires sont favorisées.

      **Le côté et l'aire ne peuvent pas être tous les deux « au hasard » de façon uniforme.** Comme pour la corde, il faut dire quelle grandeur est tirée, et selon quelle loi.
