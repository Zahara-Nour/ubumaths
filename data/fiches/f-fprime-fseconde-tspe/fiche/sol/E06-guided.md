Sur la courbe de ~f'~, le **signe** (position par rapport à l'axe) donne les variations de ~f~ ; les **variations** (la courbe monte ou descend) donnent la convexité de ~f~. Une annulation de ~f'~ sans changement de signe ne donne pas d'extremum.

1. La courbe de ~f'~ est sous l'axe sur $[-2.5\,;-2[$, coupe l'axe en ~-2~, est au-dessus sur $]{-2}\,;1[$, **touche** l'axe en ~1~ sans le traverser, et reste au-dessus sur $]1\,;2.5]$. Je lis le signe de ~f'~, j'obtiens les variations de ~f~ :

   ```variation
   variable: x
   domain: -2.5, -2, 1, 2.5

   sign: f'(x)
     -2.5,-2: -
     -2: z
     -2,1: +
     1: z
     1,2.5: +

   variation: f(x)
     -2.5: f(-2.5), top
     -2: f(-2), bottom
     2.5: f(2.5), top
   ```

   ~f~ est décroissante sur $[-2.5\,;-2]$ et croissante sur $[-2\,;2.5]$.

2.
   a. ~f'(1)=0~ : le coefficient directeur de la tangente au point d'abscisse ~1~ est nul, la tangente est **horizontale**. Mais ~f'~ ne change pas de signe en ~1~ (positive avant, positive après) : ~f~ reste croissante, elle n'a **pas d'extremum** en ~1~. Piège : ~f'(1)=0~ ne suffit pas, il faut un changement de signe.
   b. ~f'(-2)=0~ et ~f'~ passe de négative à positive en ~-2~ : la tangente est horizontale et ~f~ admet un **minimum local** en ~-2~.

3. Je lis les **variations** de ~f'~, j'obtiens la **convexité** de ~f~. La courbe de ~f'~ monte sur $[-2.5\,;-1]$, descend sur $[-1\,;1]$, monte sur $[1\,;2.5]$ :
   - ~f'~ croissante sur $[-2.5\,;-1]$ : ~f~ **convexe** sur $[-2.5\,;-1]$ ;
   - ~f'~ décroissante sur $[-1\,;1]$ : ~f~ **concave** sur $[-1\,;1]$ ;
   - ~f'~ croissante sur $[1\,;2.5]$ : ~f~ **convexe** sur $[1\,;2.5]$.

   ~f'~ admet un maximum local en ~-1~ et un minimum local en ~1~ : la courbe de ~f~ a deux **points d'inflexion, d'abscisses ~-1~ et ~1~**.

4. Au point d'abscisse ~1~, la tangente est horizontale (question 2) a)) et la courbe de ~f~ passe de concave à convexe : elle **traverse** sa tangente. C'est un point d'inflexion à tangente horizontale, comme pour la fonction cube en ~0~.

Pour information : ~f'(x)=((x-1)^2(x+2))/2~ et ~f''(x)=(3(x-1)(x+1))/2~.
