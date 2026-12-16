On lit les variations de ~f~ sur ~C_f~ ; le signe de ~f'~ s'en déduit ; c'est ce signe que doit avoir la courbe de ~f'~.

1. Sur ~C_f~ : ~f~ est croissante sur $[-4\,;-2]$, décroissante sur $[-2\,;2]$, croissante sur $[2\,;4]$ (maximum local ~4~ en ~-2~, minimum local ~-4~ en ~2~).

   Les variations de ~f~ donnent le **signe** de ~f'~ : ~f'(x)>=0~ sur $[-4\,;-2]$ et sur $[2\,;4]$, ~f'(x)<=0~ sur $[-2\,;2]$, avec ~f'(-2)=f'(2)=0~.

   ```variation
   variable: x
   domain: -4, -2, 2, 4

   sign: f'(x)
     -4,-2: +
     -2: z
     -2,2: -
     2: z
     2,4: +

   variation: f(x)
     -4: -4, bottom
     -2: 4, top
     2: -4, bottom
     4: 4, top
   ```

2. La courbe de ~f'~ doit être au-dessus de l'axe sur $[-4\,;-2]$ et $[2\,;4]$, en dessous sur $[-2\,;2]$, et couper l'axe en ~-2~ et en ~2~.
   - **B** : elle a le signe contraire (au-dessus de l'axe sur $[-2\,;2]$, alors que ~f~ y décroît). Éliminée.
   - **C** : elle ne s'annule qu'en ~0~, pas en ~-2~ ni en ~2~ ; elle est négative sur $[-4\,;0]$, alors que ~f~ croît sur $[-4\,;-2]$. Éliminée.
   - **D** : elle a la bonne forme, mais ne s'annule qu'en ~0~ et reste positive : ~f~ serait croissante partout. Éliminée.
   - **A** a le bon signe et s'annule en ~-2~ et en ~2~ : **A est la courbe de ~f'~.**

3. ~f''~ est la dérivée de ~f'~ : elle s'annule là où la courbe A a une tangente horizontale, en ~0~. C'est la courbe **C** : négative sur $[-4\,;0]$ (là où A descend), positive sur $[0\,;4]$ (là où A monte).

   Vérification : je lis le **signe** de ~f''~, j'obtiens la **convexité** de ~f~. ~f''<=0~ sur $[-4\,;0]$ : ~f~ est concave sur $[-4\,;0]$ ; ~f''>=0~ sur $[0\,;4]$ : ~f~ est convexe sur $[0\,;4]$. C'est bien ce qu'on voit sur ~C_f~ : la courbe est tournée vers le bas sur $[-4\,;0]$, vers le haut sur $[0\,;4]$, et elle traverse sa tangente au point d'inflexion $O(0\,;0)$.

Pour information : ~f(x)=x^3/4-3x~, ~f'(x)=(3x^2)/4-3~ (courbe A), ~f''(x)=(3x)/2~ (courbe C).
