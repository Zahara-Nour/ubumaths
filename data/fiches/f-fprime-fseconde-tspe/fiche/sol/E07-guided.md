La courbe donnée est celle de ~f''~ : on y lit le **signe** de ~f''~, qui donne les variations de ~f'~ et la convexité de ~f~. Elle ne dit rien du signe de ~f'~, donc rien des variations de ~f~.

1. La courbe de ~f''~ coupe l'axe des abscisses en ~-1~ et en ~2~ ; elle est au-dessus de l'axe sur $[-3\,;-1]$ et sur $[2\,;4]$, en dessous sur $[-1\,;2]$. Je lis le signe de ~f''~, j'obtiens la convexité de ~f~ : ~f~ est **convexe sur $[-3\,;-1]$ et sur $[2\,;4]$**, **concave sur $[-1\,;2]$**.

2. ~f''~ s'annule en changeant de signe en ~-1~ et en ~2~ : la courbe de ~f~ a deux **points d'inflexion, d'abscisses ~-1~ et ~2~**.

3. Le signe de ~f''~ donne les variations de ~f'~ :

   ```variation
   variable: x
   domain: -3, -1, 2, 4

   sign: f''(x)
     -3,-1: +
     -1: z
     -1,2: -
     2: z
     2,4: +

   variation: f'(x)
     -3: f'(-3), bottom
     -1: f'(-1), top
     2: f'(2), bottom
     4: f'(4), top
   ```

   ~f'~ est croissante sur $[-3\,;-1]$, décroissante sur $[-1\,;2]$, croissante sur $[2\,;4]$. Elle admet un **maximum local en ~-1~** et un **minimum local en ~2~**.

4.
   a. **Non.** Les variations de ~f~ se lisent sur le **signe** de ~f'~. La courbe de ~f''~ donne les variations de ~f'~, pas son signe : on ne sait pas si ~f'~ est au-dessus ou en dessous de l'axe. Piège : on ne saute pas deux étages.
   b. On dérive deux fois :

      $$\begin{align*} g'(x) &= \frac{x^3}{3}-\frac{x^2}{2}-2x \\ g''(x) &= x^2-x-2=(x+1)(x-2) \end{align*}$$

      ~h(x)=g(x)+20x~, donc ~h'(x)=g'(x)+20~ et ~h''(x)=g''(x)~ : un terme affine disparaît en dérivant deux fois. Les deux fonctions ont **la même dérivée seconde**, celle de la courbe.

      Pourtant ~g'(1)=1/3-1/2-2=-13/6<0~ : ~g~ est décroissante au voisinage de ~1~ ; et ~h'(1)=-13/6+20=107/6>0~ : ~h~ est croissante au voisinage de ~1~. Deux fonctions qui ont la même courbe de ~f''~ peuvent avoir des variations différentes : la courbe de ~f''~ seule ne donne pas les variations de ~f~.
