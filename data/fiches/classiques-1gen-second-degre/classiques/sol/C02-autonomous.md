L'idée de Galilée : on étudie à part le mouvement horizontal et la chute, puis on les réunit. On obtient alors la hauteur du boulet en fonction de la distance, et sa courbe est une parabole.

1.
   a. À l'horizontale, le boulet avance de ~20~ m chaque seconde : ~x=20t~. À la verticale, il part de ~45~ m et il est tombé de ~5t^2~ mètres : ~y=45-5t^2~.

      | $t$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $x$ | $0$ | $20$ | $40$ | $60$ |
      | $y$ | $45$ | $40$ | $25$ | $0$ |

   b. Comme ~x=20t~, on a $t=\dfrac{x}{20}$. On remplace ~t~ dans l'expression de ~y~ :

      $$\begin{align*} y &= 45-5\times\left(\dfrac{x}{20}\right)^2 \\ &= 45-\dfrac{5x^2}{400} \\ &= 45-0.0125x^2 \end{align*}$$

      **C'est une expression de la forme $ax^2+c$ : le boulet suit une parabole**, du haut de la falaise jusqu'à l'eau.

      ```courbe
      x: 0 ; 80
      y: 0 ; 50
      grille: 10 ; 10
      axes: x = x (m) ; y = hauteur (m)
      p(x) = 45-0.0125*x^2 sur [0 ; 60]   bleu
      points: A(0 ; 45), B(20 ; 40), C(40 ; 25), D(60 ; 0)
      taille: moyenne
      description: Les quatre points A(0 ; 45), B(20 ; 40), C(40 ; 25) et D(60 ; 0), reliés par la trajectoire du boulet, qui descend de plus en plus vite.
      ```

   c. La pierre touche l'eau quand elle est tombée de ~45~ mètres :

      $$\begin{align*} 5t^2 &= 45 \\ t^2 &= 9 \end{align*}$$

      Comme ~t~ est positif, ~t=3~. D'après le tableau, le boulet touche l'eau aussi à ~t=3~. **Les deux touchent l'eau en même temps, au bout de ~3~ secondes.** La vitesse horizontale du boulet ne change rien à sa chute.

2.
   a. On met ~x~ en facteur : ~f(x)=x(1-0.005x)~. Un produit est nul quand l'un de ses facteurs est nul. Donc ~x=0~, le départ du boulet, ou bien ~0.005x=1~, c'est-à-dire ~x=200~. **La portée est de ~200~ m.**

      Le coefficient de ~x^2~ est ~-0.005~, négatif : la parabole est tournée vers le bas, et son sommet est le point le plus haut. L'axe de symétrie passe au milieu des racines ~0~ et ~200~ : c'est la droite d'équation ~x=100~.

      $$f(100)=100-0.005\times10\,000=50$$

      **La hauteur maximale du boulet est ~50~ m.**

   b. On calcule la hauteur du boulet à ~160~ m du canon :

      $$\begin{align*} f(160) &= 160-0.005\times25\,600 \\ &= 160-128 \\ &= 32 \end{align*}$$

      Or ~32-30=2~. **Oui, le boulet passe ~2~ m au-dessus du rempart.**

3. On part du membre de droite et on développe :

   $$\begin{align*} &-0.005(x-40)(x-160) \\ &= -0.005(x^2-200x+6\,400) \\ &= -0.005x^2+x-32 \end{align*}$$

   C'est bien ~f(x)-32~. Le facteur ~-0.005~ est toujours négatif. Les facteurs ~x-40~ et ~x-160~ sont nuls pour ~x=40~ et pour ~x=160~. Chacun est négatif avant cette valeur et positif après.

   ```variation
   variable: x
   domain: 0, 40, 160, 200

   sign: -0.005
     0,40: -
     40,160: -
     160,200: -

   sign: x-40
     0,40: -
     40: z
     40,160: +
     160,200: +

   sign: x-160
     0,40: -
     40,160: -
     160: z
     160,200: +

   sign: f(x)-32
     0,40: -
     40: z
     40,160: +
     160: z
     160,200: -
   ```

   Le boulet est à plus de ~32~ m de haut quand ~f(x)-32~ est strictement positif. **C'est le cas entre ~40~ m et ~160~ m du canon.**

4. On procède comme à la question 2) a). On factorise : ~g(x)=x(2-0.0125x)~ et ~h(x)=x(0.5-0.003125x)~.

   - Pour ~g~ : ~x=0~, ou bien ~0.0125x=2~, c'est-à-dire ~x=160~.
   - Pour ~h~ : ~x=0~, ou bien ~0.003125x=0.5~, c'est-à-dire ~x=160~.

   Les racines sont les mêmes, donc l'axe de symétrie aussi : c'est la droite d'équation ~x=80~. Les deux paraboles sont tournées vers le bas. La hauteur maximale est l'image de ~80~ :

   $$\begin{align*} g(80) &= 160-0.0125\times6\,400=80 \\ h(80) &= 40-0.003125\times6\,400=20 \end{align*}$$

   | Tir | $f$ | $g$ | $h$ |
   | --- | --- | --- | --- |
   | Portée (m) | $200$ | $160$ | $160$ |
   | Hauteur maximale (m) | $50$ | $80$ | $20$ |

   ```courbe
   x: 0 ; 220
   y: 0 ; 90
   grille: 20 ; 10
   axes: x = x (m) ; y = hauteur (m)
   g(x) = 2*x-0.0125*x^2 sur [0 ; 160]   orange   nom=g
   f(x) = x-0.005*x^2 sur [0 ; 200]   bleu   nom=f
   h(x) = 0.5*x-0.003125*x^2 sur [0 ; 160]   violet pointillé   nom=h
   points: S(100 ; 50), T(80 ; 80), U(80 ; 20)
   taille: moyenne
   description: Trois trajectoires qui partent de l'origine. Celle de g monte jusqu'à T(80 ; 80) et retombe en 160. Celle de f monte jusqu'à S(100 ; 50) et retombe en 200. Celle de h, en pointillé, monte jusqu'à U(80 ; 20) et retombe en 160.
   ```

   **Le tir ~f~ va le plus loin, et le tir ~g~ monte le plus haut. Les tirs ~g~ et ~h~ ont la même portée, avec des hauteurs très différentes.** Le tir ~f~ est fait à $45^\circ$ : Galilée montre qu'aucune autre inclinaison ne va plus loin.

   Tous ces calculs négligent l'effet de l'air. En réalité, l'air freine le boulet : la portée est plus courte et la trajectoire n'est plus symétrique.
