Le tableau donné est celui des **variations** de ~f'~ : il donne la convexité de ~f~. Le **signe** de ~f'~, qui donne les variations de ~f~, se lit aussi dans ce tableau, grâce aux zéros de ~f'~ en ~-2~ et en ~2~.

1. ~f'~ croît de ~-3.75~ à ~3~ sur $[-3\,;0]$ en passant par ~0~ en ~-2~, puis décroît de ~3~ à ~-3.75~ sur $[0\,;3]$ en passant par ~0~ en ~2~. Donc ~f'(x)<0~ sur $[-3\,;-2[$, ~f'(x)>0~ sur $]{-2}\,;2[$, ~f'(x)<0~ sur $]2\,;3]$. Je lis le signe de ~f'~, j'obtiens les variations de ~f~ :

   ```variation
   variable: x
   domain: -3, -2, 2, 3

   sign: f'(x)
     -3,-2: -
     -2: z
     -2,2: +
     2: z
     2,3: -

   variation: f(x)
     -3: f(-3), top
     -2: -3, bottom
     2: 5, top
     3: f(3), bottom
   ```

   ~f~ est décroissante sur $[-3\,;-2]$, croissante sur $[-2\,;2]$, décroissante sur $[2\,;3]$ : minimum local ~-3~ en ~-2~, maximum local ~5~ en ~2~.

2. Je lis les **variations** de ~f'~, j'obtiens la **convexité** de ~f~ : ~f'~ est croissante sur $[-3\,;0]$, donc ~f~ est **convexe sur $[-3\,;0]$** ; ~f'~ est décroissante sur $[0\,;3]$, donc ~f~ est **concave sur $[0\,;3]$**. ~f'~ admet un maximum en ~0~ : la courbe de ~f~ a un **point d'inflexion**, de coordonnées $(0\,;f(0))=(0\,;1)$.

3. Le coefficient directeur de la tangente au point d'abscisse ~0~ est ~f'(0)=3~ (valeur lue dans le tableau de ~f'~). La tangente a pour équation ~y=3x+1~.

4. On place les points $(-2\,;-3)$, $(0\,;1)$ et $(2\,;5)$, avec une tangente horizontale en $(-2\,;-3)$ et en $(2\,;5)$ (car ~f'(-2)=f'(2)=0~), et la tangente ~y=3x+1~ en $(0\,;1)$. La courbe est tournée vers le haut (convexe) jusqu'au point d'inflexion, où elle traverse sa tangente, puis tournée vers le bas (concave).

   ```courbe
   x: -3 ; 3
   y: -4 ; 6
   grille: 1 ; 1
   f(x) = -x^3/4 + 3*x + 1   bleu   nom=C_f
   points: A(-2 ; -3), I(0 ; 1), B(2 ; 5)
   tangente: f ; 0
   taille: grande
   description: Courbe de f, qui descend de (-3 ; -1,25) au minimum (-2 ; -3), monte jusqu'au maximum (2 ; 5) en passant par le point d'inflexion I(0 ; 1) où elle traverse sa tangente y = 3x + 1, puis redescend jusqu'à (3 ; 3,25).
   ```

Pour information, une fonction qui convient est ~f(x)=-x^3/4+3x+1~, avec ~f'(x)=3-(3x^2)/4~ ; alors ~f(-3)=-1.25~ et ~f(3)=3.25~.
