L'idée est de suivre d'abord le centre, dont le mouvement est très simple, puis de repérer le point ~M~ par rapport au centre.

1.
   a. La roue a avancé de $\dfrac{\pi a}{180}$ : c'est l'abscisse du point de contact. Le centre est juste au-dessus, à une hauteur égale au rayon, qui vaut ~1~. Donc **$C\left(\dfrac{\pi a}{180}\,;1\right)$**.

      - Pour ~a=0~, le point ~M~ est à l'origine : **$M(0\,;0)$**.
      - Pour ~a=90~, la roue a fait un quart de tour dans le sens des aiguilles d'une montre : ~M~ est à gauche de $C\left(\dfrac{\pi}{2}\,;1\right)$, à la même hauteur. Donc **$M\left(\dfrac{\pi}{2}-1\,;1\right)$**, soit environ $(0.57\,;1)$.
      - Pour ~a=180~, le point ~M~ est juste au-dessus de $C(\pi\,;1)$ : **$M(\pi\,;2)$**.

   b. Le segment $[CM]$ est un rayon : **~CM=1~**. Dans le triangle ~CHM~ rectangle en ~H~, l'angle en ~C~ mesure ~a~ degrés, le côté opposé est ~MH~ et le côté adjacent est ~CH~ :

      $$\begin{align*} \sin a &= \dfrac{MH}{CM}=MH \\ \cos a &= \dfrac{CH}{CM}=CH \end{align*}$$

      Donc **$MH=\sin a$ et $CH=\cos a$**.

      Le point ~M~ est à gauche de la droite $(CI)$, à la distance ~MH~. Tous les points de cette droite ont pour abscisse $\dfrac{\pi a}{180}$. Le point ~M~ est à la même hauteur que ~H~, qui est plus bas que ~C~ de la distance ~CH~. Donc :

      $$\begin{align*} x(a) &= \dfrac{\pi a}{180}-\sin a \\ y(a) &= 1-\cos a \end{align*}$$

   c. Voici un dessin de la roue pour ~a=120~, avec le point ~H~ de la droite $(CI)$ tel que ~CHM~ soit rectangle en ~H~.

      ```figure
      fenetre: -0.4 ; 3.4 ; -0.35 ; 2.25
      taille: grande
      axes: oui
      graduations: non
      description: La roue quand elle a tourné de 120 degrés : M est à gauche du centre et plus haut que lui. Le triangle CHM est rectangle en H, situé au-dessus de C.
      ---
      C = point(2*\pi/3, 1, couleur="noir", etiquette="droite")
      I = point(2*\pi/3, 0, couleur="noir", etiquette="bas")
      M = point(2*\pi/3 - sin(120), 1 - cos(120), couleur="rouge", etiquette="gauche")
      H = point(2*\pi/3, 1 - cos(120), couleur="noir", etiquette="droite")
      cercle(C, rayon=1, couleur="bleu", epaisseur=2)
      segment(H, I, couleur="noir")
      segment(C, M, couleur="noir")
      segment(M, H, couleur="noir", trait="pointilles")
      angle(M, H, C, marque="carre", couleur="noir")
      angle(H, C, M, couleur="noir")
      angle(M, C, I, couleur="vert")
      texte(1.75, 0.82, "a", couleur="vert")
      arc(M, C, I, couleur="orange", epaisseur=4)
      segment(point(0, 0, visible=faux), I, couleur="orange", epaisseur=4)
      ```

      Les points ~H~, ~C~ et ~I~ sont alignés, et ~C~ est entre ~H~ et ~I~ : ils forment un angle plat, de $180^\circ$. Le rayon $[CM]$ le partage en deux angles. L'un, entre $[CI]$ et $[CM]$, mesure ~a~ degrés. L'autre est l'angle en ~C~ du triangle ~CHM~. Donc **cet angle mesure ~180-a~ degrés**.

      Dans le triangle ~CHM~ rectangle en ~H~, avec ~CM=1~, on a $MH=\sin(180-a)$ et $CH=\cos(180-a)$. Le point ~M~ est toujours à gauche de la droite $(CI)$, mais ~H~ est maintenant plus haut que ~C~. Donc :

      $$\begin{align*} x(a) &= \dfrac{\pi a}{180}-\sin(180-a) \\ y(a) &= 1+\cos(180-a) \end{align*}$$

2.
   a. Pour ~a=30~, on a $\dfrac{\pi\times30}{180}=\dfrac{\pi}{6}$. Donc :

      $$M\left(\dfrac{\pi}{6}-\dfrac{1}{2}\,;1-\dfrac{\sqrt{3}}{2}\right)$$

      Ses coordonnées sont environ **$(0.02\,;0.13)$**.

      Pour ~a=60~, on a $\dfrac{\pi\times60}{180}=\dfrac{\pi}{3}$. Donc :

      $$M\left(\dfrac{\pi}{3}-\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$$

      Ses coordonnées sont environ **$(0.18\,;0.5)$**.

      Pour ~a=120~, on a ~180-a=60~ et $\dfrac{\pi\times120}{180}=\dfrac{2\pi}{3}$. Donc :

      $$M\left(\dfrac{2\pi}{3}-\dfrac{\sqrt{3}}{2}\,;\dfrac{3}{2}\right)$$

      Ses coordonnées sont environ **$(1.23\,;1.5)$**.

      Pour ~a=150~, on a ~180-a=30~ et $\dfrac{\pi\times150}{180}=\dfrac{5\pi}{6}$. Donc :

      $$M\left(\dfrac{5\pi}{6}-\dfrac{1}{2}\,;1+\dfrac{\sqrt{3}}{2}\right)$$

      Ses coordonnées sont environ **$(2.12\,;1.87)$**.

   b. L'abscisse pour ~360-a~ est $2\pi-x(a)$. Par exemple, pour ~a=150~, on trouve l'abscisse pour ~a=210~ :

      $$2\pi-\left(\dfrac{5\pi}{6}-\dfrac{1}{2}\right)=\dfrac{7\pi}{6}+\dfrac{1}{2}\approx4.17$$

      Dans chaque ligne du tableau, les deux positions ont la même ordonnée.

      | $a$ | $x(a)$ | $y(a)$ | $360-a$ | $2\pi-x(a)$ |
      | --- | --- | --- | --- | --- |
      | $0$ | $0$ | $0$ | $360$ | $6.28$ |
      | $30$ | $0.02$ | $0.13$ | $330$ | $6.26$ |
      | $60$ | $0.18$ | $0.5$ | $300$ | $6.10$ |
      | $90$ | $0.57$ | $1$ | $270$ | $5.71$ |
      | $120$ | $1.23$ | $1.5$ | $240$ | $5.05$ |
      | $150$ | $2.12$ | $1.87$ | $210$ | $4.17$ |
      | $180$ | $3.14$ | $2$ | $180$ | $3.14$ |

      Avec des valeurs déjà arrondies, on peut trouver ~4.16~ au lieu de ~4.17~.

      ```figure
      fenetre: -0.4 ; 6.8 ; -0.4 ; 2.5
      taille: grande
      axes: oui
      graduations: 1
      description: Une arche de cycloïde entre les abscisses 0 et 2 pi, de hauteur 2, symétrique par rapport à une droite verticale en tirets. Treize positions du point sont marquées, serrées près du sol et espacées en haut.
      ---
      segment(point(\pi, 0, visible=faux), point(\pi, 2.35, visible=faux), couleur="gris", trait="tirets")
      pour i de 0 a 72:
          P[i] = point(\pi*5*i/180 - sin(5*i), 1 - cos(5*i), visible=faux)
      pour i de 0 a 71:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      pour k de 0 a 12:
          point(\pi*30*k/180 - sin(30*k), 1 - cos(30*k), couleur="orange", etiquette="aucune")
      texte(0.58, 0.45, "60°", couleur="noir")
      texte(0.97, 0.88, "90°", couleur="noir")
      texte(1.55, 1.28, "120°", couleur="noir")
      texte(2.27, 1.58, "150°", couleur="noir")
      texte(3.56, 1.72, "180°", couleur="noir")
      texte(4.1, 1.52, "210°", couleur="noir")
      texte(4.62, 1.22, "240°", couleur="noir")
      texte(5.12, 0.88, "270°", couleur="noir")
      texte(5.52, 0.45, "300°", couleur="noir")
      ```

3.
   a. L'ordonnée de ~M~ est $1-\cos a$. La longueur d'un segment vient du théorème de Pythagore. L'aire d'un trapèze est sa largeur `dx` multipliée par la moyenne de `y(a)` et de `y(b)`.

      ```python
      from math import sin, cos, sqrt, radians

      def x(a):
          return radians(a) - sin(radians(a))

      def y(a):
          return 1 - cos(radians(a))

      def arche(n):
          longueur = 0
          aire = 0
          for k in range(n):
              a = 360 * k / n
              b = 360 * (k + 1) / n
              dx = x(b) - x(a)
              dy = y(b) - y(a)
              segment = sqrt(dx**2 + dy**2)
              trapeze = dx * (y(a) + y(b)) / 2
              longueur = longueur + segment
              aire = aire + trapeze
          print(longueur, aire)
      ```

      Le programme affiche, en arrondissant à ~0.0001~ :

      | $n$ | longueur | aire |
      | --- | --- | --- |
      | $12$ | $7.9776$ | $9.2832$ |
      | $100$ | $7.9997$ | $9.4227$ |
      | $1000$ | $8.0000$ | $9.4248$ |

   b. La longueur semble s'approcher de ~8~, et le diamètre de la roue vaut ~2~. **On conjecture qu'une arche mesure ~8~, soit quatre diamètres.**

      L'aire du disque est $\pi\times1^2=\pi$, et $3\pi\approx9.4248$. **On conjecture que l'aire sous une arche est $3\pi$, soit trois fois celle du disque.**

      Un programme ne démontre rien, mais ces deux conjectures sont vraies. Elles ont été démontrées au XVIIᵉ siècle : l'aire par Roberval, la longueur par Wren.

   c. En un tour, le vélo avance de $2\pi\times35=70\pi$ cm, soit environ **~220~ cm**. Le point du pneu parcourt $8\times35=280$, soit **~280~ cm**.

      Le chemin du point est plus long que celui du vélo. On calcule le rapport des deux longueurs :

      $$\dfrac{280}{70\pi}=\dfrac{4}{\pi}\approx1.27$$

      Quand le vélo avance de ~10~ km, le point du pneu parcourt $10\times\dfrac{4}{\pi}$ km, soit environ **~12.7~ km**.

4.
   a. Au départ, ~N~ est juste au-dessous de $C(0\,;1)$, à la distance ~1.2~. Comme ~1-1.2=-0.2~, on a **$N(0\,;-0.2)$** : ce point est plus bas que le rail.

      Si ~0<a<90~, on trace le même triangle rectangle qu'à la question 1) b), avec une hypoténuse $CN=1.2$. Ses autres côtés mesurent $1.2\sin a$ et $1.2\cos a$. Le point ~N~ est à gauche du centre et plus bas que lui. Il a donc pour abscisse $\dfrac{\pi a}{180}-1.2\sin a$ et pour ordonnée $1-1.2\cos a$.

   b. Pour ~a=30~, l'abscisse puis l'ordonnée valent :

      $$\dfrac{\pi}{6}-1.2\times\dfrac{1}{2}\approx-0.08$$

      $$1-1.2\times\dfrac{\sqrt{3}}{2}\approx-0.04$$

      Pour ~a=60~, elles valent :

      $$\dfrac{\pi}{3}-1.2\times\dfrac{\sqrt{3}}{2}\approx0.01$$

      $$1-1.2\times\dfrac{1}{2}=0.4$$

      Les positions sont environ **$(-0.08\,;-0.04)$ et $(0.01\,;0.4)$**.

      L'abscisse de ~N~ passe de ~0~ à environ ~-0.08~ : elle a diminué. **Le point ~N~ s'est déplacé vers la gauche, alors que le train avance vers la droite.**

      Voici la courbe de ~N~. À chaque tour, elle fait une petite boucle, dont le bas passe sous le rail.

      ```figure
      fenetre: -1.4 ; 7.7 ; -0.5 ; 2.4
      taille: grande
      description: La courbe du point N pendant un peu plus d'un tour : une grande arche et, à chaque extrémité, une petite boucle qui passe sous le rail.
      ---
      segment(point(-1.4, 0, visible=faux), point(7.7, 0, visible=faux), couleur="noir", epaisseur=2)
      pour i de 0 a 108:
          P[i] = point(\pi*(5*i - 90)/180 - 1.2*sin(5*i - 90), 1 - 1.2*cos(5*i - 90), visible=faux)
      pour i de 0 a 107:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      ```

      Voici cette boucle, agrandie, avec les positions pour $0^\circ$, $30^\circ$ et $60^\circ$ :

      ```figure
      fenetre: -0.5 ; 0.6 ; -0.33 ; 0.6
      taille: moyenne
      description: Agrandissement de la petite boucle autour du départ. Les positions pour 0, 30 et 60 degrés sont marquées ; les deux premières sont sous le rail.
      ---
      segment(point(-0.5, 0, visible=faux), point(0.6, 0, visible=faux), couleur="noir", epaisseur=2)
      texte(0.5, 0.045, "rail", couleur="noir")
      pour i de 0 a 36:
          P[i] = point(\pi*(5*i - 90)/180 - 1.2*sin(5*i - 90), 1 - 1.2*cos(5*i - 90), visible=faux)
      pour i de 0 a 35:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      point(0, -0.2, couleur="orange", etiquette="aucune")
      point(\pi/6 - 0.6, 1 - 1.2*cos(30), couleur="orange", etiquette="aucune")
      point(\pi/3 - 1.2*sin(60), 0.4, couleur="orange", etiquette="aucune")
      texte(0, -0.265, "0°", couleur="noir")
      texte(-0.17, -0.055, "30°", couleur="noir")
      texte(0.15, 0.385, "60°", couleur="noir")
      ```

      À chaque instant, un point du rebord se trouve tout en bas de la roue. Il est dans la même situation que ~N~ au départ : il recule. **Il y a donc toujours des points du train qui reculent**, mais ce ne sont pas toujours les mêmes.

La cycloïde a encore une autre propriété. Si on la retourne vers le bas, elle donne la forme du toboggan sans frottement le plus rapide entre deux points. Ce problème a été posé par Jean Bernoulli en 1696.
