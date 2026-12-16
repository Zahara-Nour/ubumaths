Le tableau de signes de ~f''~ donne les variations de ~f'~, donc la convexité de ~f~ ; le tableau de variations de ~f~ donne le signe de ~f'~. À eux deux, ils disent comment la courbe monte ou descend.

1. Je lis le **signe** de ~f''~, j'obtiens les **variations** de ~f'~ : ~f''>=0~ sur $[0\,;2]$, donc ~f'~ est **croissante** sur $[0\,;2]$ ; ~f''<=0~ sur $[2\,;6]$, donc ~f'~ est **décroissante** sur $[2\,;6]$.

2. ~f''~ s'annule en changeant de signe en ~2~ : la courbe de ~f~ a un **point d'inflexion**, de coordonnées $(2\,;f(2))=(2\,;2)$. Elle passe de convexe (sur $[0\,;2]$) à concave (sur $[2\,;6]$).

3.
   a. Sur $[0\,;2]$, ~f'~ est positive (~f~ croît) et croissante (~f~ convexe) : la pente augmente, la courbe monte **de plus en plus vite**.
   b. Sur $[2\,;4]$, ~f'~ est positive (~f~ croît) mais décroissante (~f~ concave) : la pente diminue jusqu'à ~0~ en ~4~, la courbe monte **de moins en moins vite**, jusqu'à une tangente horizontale au sommet $(4\,;4)$.

4. On place $(0\,;0)$, $(2\,;2)$, $(4\,;4)$ et $(6\,;0)$. La courbe monte de plus en plus vite jusqu'à $(2\,;2)$, puis de moins en moins vite jusqu'au sommet $(4\,;4)$, où la tangente est horizontale, puis redescend jusqu'à $(6\,;0)$ en restant tournée vers le bas.

   ```courbe
   x: 0 ; 6
   y: -1 ; 5
   grille: 1 ; 1
   f(x) = x^2*(6-x)/8   bleu   nom=C_f
   points: O(0 ; 0), I(2 ; 2), S(4 ; 4), B(6 ; 0)
   tangente: f ; 2
   taille: grande
   description: Courbe de f, de O(0 ; 0) au sommet S(4 ; 4) en passant par le point d'inflexion I(2 ; 2) où elle traverse sa tangente, puis jusqu'à B(6 ; 0).
   ```

   Remarque : $O$, $I$ et $S$ sont alignés. Sur $[0\,;2]$, la courbe (convexe) est sous le segment $[OI]$ ; sur $[2\,;4]$, elle (concave) est au-dessus du segment $[IS]$.

Pour information, une fonction qui convient est ~f(x)=(x^2(6-x))/8~, avec ~f'(x)=(3x(4-x))/8~ et ~f''(x)=(3(2-x))/4~.
