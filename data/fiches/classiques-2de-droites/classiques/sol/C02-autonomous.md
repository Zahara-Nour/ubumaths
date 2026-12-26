L'idée est de déterminer l'équation réduite de la droite $(AB)$ : son ordonnée à l'origine est le produit cherché.

1. Pour ~2*3~, on joint $A(-2\,;4)$ et $B(3\,;9)$ : on lit la hauteur ~6~. Pour ~3*4~, on joint $A(-3\,;9)$ et $B(4\,;16)$ : on lit la hauteur ~12~.

   **Démonstration.** Les points sont $A(-a\,;a^2)$ et $B(b\,;b^2)$. Comme ~a~ et ~b~ sont strictement positifs, ~b+a~ n'est pas nul. La pente de $(AB)$ est :

   $$\begin{align*} \dfrac{b^2-a^2}{b-(-a)} &= \dfrac{(b-a)(b+a)}{b+a} \\ &= b-a \end{align*}$$

   L'équation est donc de la forme ~y=(b-a)x+k~. Le point $B(b\,;b^2)$ donne :

   $$\begin{align*} k &= b^2-(b-a)b \\ &= b^2-b^2+ab \\ &= ab \end{align*}$$

   L'équation de $(AB)$ est ~y=(b-a)x+ab~. L'abscisse ~0~ est entre ~-a~ et ~b~, donc c'est bien le segment qui coupe l'axe des ordonnées. **Il le coupe à la hauteur ~ab~ : la parabole multiplie toujours correctement.**

2. **Diviser.** Le quotient $35\div5$ est le nombre ~b~ tel que ~5b=35~. Le segment qui joint les points d'abscisses ~-5~ et ~b~ arrive donc à la hauteur ~35~.

   On trace la droite qui passe par le point $(-5\,;25)$ de la parabole et par le point $(0\,;35)$ de l'axe. **Elle recoupe la parabole à droite de l'axe, et l'abscisse de ce point est le quotient.**

   Vérification : la pente de cette droite est $\dfrac{35-25}{0-(-5)}=\dfrac{10}{5}=2$, et son équation est ~y=2x+35~. Pour ~x=7~, on a ~2x+35=14+35=49~, et ~7^2=49~ : le point $(7\,;49)$ est sur la droite et sur la parabole. **On trouve $35\div5=7$.**

   **Lire une racine carrée.** On cherche ~a~ positif tel que ~a*a=12~. Quand ~a=b~, la pente ~b-a~ est nulle : le segment est horizontal. On trace la droite d'équation ~y=12~. **Elle coupe la parabole aux points d'abscisses $-\sqrt{12}$ et $\sqrt{12}$.** On lit environ ~3.5~, et la calculatrice donne $\sqrt{12}\approx3.46$.

3.
   a. Un segment arrive à la hauteur ~n~ quand ~ab=n~, avec ~a>=2~ et ~b>=2~.

      - Hauteur ~12~ : les couples sont $(2\,;6)$, $(3\,;4)$, $(4\,;3)$ et $(6\,;2)$. **Quatre segments.**
      - Hauteur ~7~ : les seuls produits sont ~1*7~ et ~7*1~, qui utilisent le nombre ~1~. **Aucun segment.**
      - Hauteur ~36~ : ~a~ peut être ~2~, ~3~, ~4~, ~6~, ~9~, ~12~ ou ~18~, et chaque ~a~ donne un seul ~b~. **Sept segments.**

   b. Un entier est atteint quand il a un diviseur autre que ~1~ et lui-même. **Les entiers jamais atteints sont donc exactement les nombres premiers.**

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

      Les couples $(a\,;b)$ et $(b\,;a)$ vont par deux quand ~a~ et ~b~ sont différents. Seul un couple avec ~a=b~ reste seul, et il existe quand l'entier est un carré. **Le nombre de segments est impair seulement pour les carrés : ~4~, ~9~, ~16~, ~25~, ~36~, etc.**

4. Les points sont $(p\,;p^2)$ et $(q\,;q^2)$, et ~q-p~ n'est pas nul. La pente est :

   $$\begin{align*} \dfrac{q^2-p^2}{q-p} &= \dfrac{(q-p)(q+p)}{q-p} \\ &= p+q \end{align*}$$

   Le point $(p\,;p^2)$ donne l'ordonnée à l'origine ~p^2-(p+q)p=-pq~. **La droite coupe l'axe des ordonnées à la hauteur ~-pq~ : elle donne l'opposé du produit.** Par exemple, pour ~p=2~ et ~q=3~, la droite a pour équation ~y=5x-6~.

   Ce calcul est valable pour deux abscisses différentes quelconques : l'ordonnée à l'origine est l'opposé du produit des deux abscisses. À la question 1), les abscisses étaient ~-a~ et ~b~. L'opposé de ~(-a)*b~ est ~ab~ : **c'est la règle des signes**. Deux abscisses de signes contraires ont un produit négatif, et la droite coupe l'axe au-dessus de l'origine. Deux abscisses de même signe ont un produit positif, et la droite le coupe au-dessous.
