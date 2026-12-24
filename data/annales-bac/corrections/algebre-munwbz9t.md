1. Le plus grand côté mesure ~5~. On a $3^2+4^2=9+16=25$ et $5^2=25$, donc $3^2+4^2=5^2$ : d'après la réciproque du théorème de Pythagore, le triangle est rectangle et son hypoténuse mesure ~5~, un nombre entier. Les côtés de l'angle droit, ~3~ et ~4~, sont des entiers consécutifs. **Ce triangle est donc rectangle presque isocèle.**
2. Notons ~n~ et ~n+1~ les côtés de l'angle droit, avec ~n~ entier supérieur ou égal à ~1~. D'après le théorème de Pythagore, l'hypoténuse ~c~ vérifie $c^2=n^2+(n+1)^2$. Le triangle convient si ce nombre est le carré d'un entier.

   L'algorithme essaie toutes les valeurs de ~n~ de ~1~ à ~1000~. Pour chacune, il augmente ~c~ de ~1~ en ~1~ tant que ~c^2~ est trop petit, puis regarde si ~c^2~ est égal au nombre cherché.

   ```python
   c = 1
   for n in range(1, 1001):
       s = n**2 + (n + 1)**2
       while c**2 < s:
           c = c + 1
       if c**2 == s:
           print(n, n + 1, c)
   ```

   Il n'est pas utile de remettre ~c~ à ~1~ pour chaque ~n~ : quand ~n~ augmente, l'hypoténuse augmente aussi.

   Le programme affiche quatre triangles :

   | Côtés de l'angle droit | Hypoténuse |
   |:---:|:---:|
   | ~3~ et ~4~ | ~5~ |
   | ~20~ et ~21~ | ~29~ |
   | ~119~ et ~120~ | ~169~ |
   | ~696~ et ~697~ | ~985~ |

   On vérifie le deuxième : $20^2+21^2=400+441=841=29^2$.
