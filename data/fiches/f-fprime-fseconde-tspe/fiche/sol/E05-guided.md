La courbe donnée est celle de ~f'~ : on y lit le **signe** de ~f'~ (position par rapport à l'axe), qui donne les variations de ~f~, et les **variations** de ~f'~ (la courbe monte ou descend), qui donnent la convexité de ~f~.

1. La courbe de ~f'~ coupe l'axe des abscisses en ~-1~ et en ~3~ ; elle est au-dessus de l'axe sur $[-2\,;-1]$ et sur $[3\,;4]$, en dessous sur $[-1\,;3]$. Je lis le signe de ~f'~, j'obtiens les variations de ~f~ :

   ```variation
   variable: x
   domain: -2, -1, 3, 4

   sign: f'(x)
     -2,-1: +
     -1: z
     -1,3: -
     3: z
     3,4: +

   variation: f(x)
     -2: f(-2), bottom
     -1: f(-1), top
     3: f(3), bottom
     4: f(4), top
   ```

   ~f~ est croissante sur $[-2\,;-1]$, décroissante sur $[-1\,;3]$, croissante sur $[3\,;4]$.

2. ~f'~ s'annule en changeant de signe en ~-1~ (de positive à négative) : ~f~ admet un **maximum local en ~-1~**. ~f'~ s'annule en changeant de signe en ~3~ (de négative à positive) : ~f~ admet un **minimum local en ~3~**.

3. Je lis maintenant les **variations** de ~f'~ : la courbe de ~f'~ descend sur $[-2\,;1]$ et monte sur $[1\,;4]$ (son point le plus bas est $(1\,;-4)$). Donc ~f'~ est décroissante sur $[-2\,;1]$ et croissante sur $[1\,;4]$.

   Les variations de ~f'~ donnent la **convexité** de ~f~ : ~f~ est **concave sur $[-2\,;1]$** et **convexe sur $[1\,;4]$**. ~f'~ admet un minimum en ~1~ : la courbe de ~f~ a un **point d'inflexion d'abscisse ~1~**.

4. ~f''~ est la dérivée de ~f'~ : son signe se lit sur les variations de ~f'~. ~f''(x)<=0~ sur $[-2\,;1]$, ~f''(1)=0~, ~f''(x)>=0~ sur $[1\,;4]$.

   ```variation
   variable: x
   domain: -2, 1, 4

   sign: f''(x)
     -2,1: -
     1: z
     1,4: +
   ```

5. Le coefficient directeur de la tangente au point d'abscisse ~0~ est le nombre dérivé ~f'(0)~ : c'est une **valeur** de ~f'~, qui se lit sur sa courbe, qui passe par $(0\,;-3)$. Il vaut ~f'(0)=-3~.

6. L'élève lit la courbe de ~f'~ comme si c'était celle de ~f~. Que la courbe descende sur $[-2\,;1]$ dit que ~f'~ est décroissante, donc que ~f~ est **concave** sur $[-2\,;1]$. Les variations de ~f~ se lisent sur le **signe** de ~f'~ : sur $[-2\,;-1]$, ~f'~ est positive, donc ~f~ est **croissante** sur $[-2\,;-1]$ ; elle ne décroît que sur $[-1\,;3]$.

Pour information : ~f'(x)=x^2-2x-3=(x+1)(x-3)~ et ~f''(x)=2x-2~.
