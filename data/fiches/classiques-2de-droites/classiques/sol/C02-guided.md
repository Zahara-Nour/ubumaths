L'idée est de déterminer l'équation réduite de la droite $(AB)$ : son ordonnée à l'origine est le produit cherché.

1.
   a. On a $A(-2\,;4)$ et $B(3\,;9)$. **On lit que le segment coupe l'axe des ordonnées à la hauteur ~6~.**
   b. La pente est $\dfrac{9-4}{3-(-2)}=\dfrac{5}{5}=1$. L'équation est donc de la forme ~y=x+k~. Le point $B(3\,;9)$ donne ~k=9-3=6~. **L'équation de $(AB)$ est ~y=x+6~, et son ordonnée à l'origine est bien ~6=2*3~.**
   c. On a $A(-3\,;9)$ et $B(4\,;16)$. On lit la hauteur ~12~. La pente est $\dfrac{16-9}{4-(-3)}=\dfrac{7}{7}=1$. Le point $B$ donne l'ordonnée à l'origine ~16-4=12~. **L'équation est ~y=x+12~, et ~12=3*4~.**

2.
   a. Comme ~a~ et ~b~ sont strictement positifs, ~b+a~ n'est pas nul. On utilise ~b^2-a^2=(b-a)(b+a)~ :

      $$\begin{align*} \dfrac{b^2-a^2}{b-(-a)} &= \dfrac{(b-a)(b+a)}{b+a} \\ &= b-a \end{align*}$$

      **La pente de $(AB)$ est ~b-a~.**

   b. L'équation est de la forme ~y=(b-a)x+k~. Le point $B(b\,;b^2)$ donne :

      $$\begin{align*} k &= b^2-(b-a)b \\ &= b^2-b^2+ab \\ &= ab \end{align*}$$

      L'équation de $(AB)$ est ~y=(b-a)x+ab~. L'abscisse ~0~ est entre ~-a~ et ~b~, donc c'est bien le segment qui coupe l'axe. **Il le coupe à la hauteur ~ab~ : la parabole multiplie.**

3.
   a. **Les trois segments sont parallèles.** La pente ~b-a~ ne dépend que de l'écart entre les deux nombres. Ici, cet écart vaut toujours ~1~ : ~2-1=1~, ~3-2=1~ et ~4-3=1~. Les trois droites ont la même pente ~1~.
   b. Le segment est horizontal quand sa pente est nulle, c'est-à-dire quand ~a=b~. **Ce sont les carrés** : par exemple, le segment qui donne ~5*5=25~ est horizontal.
   c. On cherche ~a~ positif tel que ~a*a=12~. On trace la droite horizontale d'équation ~y=12~. **Elle coupe la parabole aux points d'abscisses $-\sqrt{12}$ et $\sqrt{12}$.** On lit environ ~3.5~, et la calculatrice donne $\sqrt{12}\approx3.46$.

4.
   a. La droite passe par $(-5\,;25)$ et $(0\,;35)$. Sa pente est $\dfrac{35-25}{0-(-5)}=\dfrac{10}{5}=2$, et son ordonnée à l'origine est ~35~. **Son équation est ~y=2x+35~.**
   b. Le point de la parabole d'abscisse ~7~ est $(7\,;49)$. Pour ~x=7~, on a ~2x+35=14+35=49~. **Ce point est sur la droite.**

      D'après la question 2), cette droite coupe l'axe à la hauteur ~5*7~. Donc ~5*7=35~, et $35\div5=7$.

      **Pour diviser ~35~ par ~5~**, on trace la droite qui passe par le point de la parabole d'abscisse ~-5~ et par le point $(0\,;35)$. Elle recoupe la parabole à droite de l'axe. **L'abscisse de ce point est le quotient.**

5.
   a. On cherche les produits ~ab=12~ avec ~a>=2~ et ~b>=2~. **Quatre couples conviennent : $(2\,;6)$, $(3\,;4)$, $(4\,;3)$ et $(6\,;2)$.** Pour ~7~, les seuls produits sont ~1*7~ et ~7*1~, qui utilisent le nombre ~1~. **Aucun segment n'arrive à la hauteur ~7~.**
   b. Un entier ~n~ est atteint quand il s'écrit ~n=ab~ avec ~a>=2~ et ~b>=2~, c'est-à-dire quand il a un diviseur autre que ~1~ et lui-même. **Les entiers jamais atteints sont donc exactement les nombres premiers.**

      ```courbe
      x: -5 ; 5
      y: 0 ; 17
      grille: 1 ; 1
      f(x) = x^2 sur [-4 ; 4]   bleu
      g(x) = 0*x+4 sur [-2 ; 2]   orange
      h(x) = 1*x+6 sur [-2 ; 3]   gris
      k(x) = 2*x+8 sur [-2 ; 4]   gris
      l(x) = -1*x+6 sur [-3 ; 2]   gris
      m(x) = 0*x+9 sur [-3 ; 3]   orange
      p(x) = 1*x+12 sur [-3 ; 4]   gris
      r(x) = -2*x+8 sur [-4 ; 2]   gris
      s(x) = -1*x+12 sur [-4 ; 3]   gris
      v(x) = 0*x+16 sur [-4 ; 4]   orange
      points: P(0 ; 2), P(0 ; 3), P(0 ; 5), P(0 ; 7), P(0 ; 11), P(0 ; 13)
      taille: grande
      description: La parabole et les neuf segments obtenus pour a et b entre 2 et 4. Ils coupent l'axe des ordonnées aux hauteurs 4, 6, 8, 9, 12 et 16. Les points P, aux hauteurs 2, 3, 5, 7, 11 et 13, ne sont sur aucun segment.
      ```

      Ici, ~a~ et ~b~ vont de ~2~ à ~4~. Les points $P$ marquent les nombres premiers. Les hauteurs ~10~, ~14~ et ~15~ ne sont pas premières : elles seront atteintes avec des nombres plus grands, comme ~2*5~, ~2*7~ et ~3*5~.

   c. Les valeurs possibles de ~a~ sont les diviseurs de ~36~, sauf ~1~ et ~36~ : ~2~, ~3~, ~4~, ~6~, ~9~, ~12~ et ~18~. À chacune correspond un seul ~b~. **Sept segments arrivent à la hauteur ~36~.**

      Les couples $(a\,;b)$ et $(b\,;a)$ vont par deux quand ~a~ et ~b~ sont différents. Seul un couple avec ~a=b~ reste seul, et il existe quand l'entier est un carré. **Le nombre de segments est impair seulement pour les carrés : ~4~, ~9~, ~16~, ~25~, ~36~, etc.** Le segment seul est horizontal.

6.
   a. Les points sont $(2\,;4)$ et $(3\,;9)$. La pente est $\dfrac{9-4}{3-2}=5$. Le point $(2\,;4)$ donne l'ordonnée à l'origine ~4-5*2=-6~. **L'équation est ~y=5x-6~ : l'ordonnée à l'origine est ~-6~, l'opposé de ~2*3~.**
   b. Les points sont $(p\,;p^2)$ et $(q\,;q^2)$, et ~q-p~ n'est pas nul. La pente est :

      $$\begin{align*} \dfrac{q^2-p^2}{q-p} &= \dfrac{(q-p)(q+p)}{q-p} \\ &= p+q \end{align*}$$

      Le point $(p\,;p^2)$ donne l'ordonnée à l'origine ~p^2-(p+q)p=-pq~. **La droite coupe l'axe à la hauteur ~-pq~ : elle donne l'opposé du produit.**

      Ce calcul est valable pour deux abscisses différentes quelconques : l'ordonnée à l'origine est l'opposé du produit des deux abscisses. Aux questions 1) à 5), les abscisses étaient ~-a~ et ~b~. L'opposé de ~(-a)*b~ est ~ab~ : **c'est la règle des signes**. Deux abscisses de signes contraires ont un produit négatif, et la droite coupe l'axe au-dessus de l'origine. Deux abscisses de même signe ont un produit positif, et la droite le coupe au-dessous.
