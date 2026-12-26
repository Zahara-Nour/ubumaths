L'idée : la recette est un pourcentage des revenus déclarés. Quand le taux augmente, le pourcentage est plus grand, mais, dans ces modèles, les revenus déclarés sont plus petits. La recette monte donc, puis descend.

1.
   a. L'État reçoit ~x~ % des revenus déclarés :

      $$\begin{align*} f(x) &= \dfrac{x}{100}(800-8x) \\ &= 8x-0.08x^2 \\ &= -0.08x(x-100) \end{align*}$$

      Les racines sont ~0~ et ~100~. Le coefficient de ~x^2~ est ~-0.08~, négatif : la parabole est tournée vers le bas. Son axe passe au milieu des racines : c'est la droite d'équation ~x=50~.

      $$\begin{align*} f(50) &= 8\times50-0.08\times2\,500 \\ &= 400-200 \\ &= 200 \end{align*}$$

      ```variation
      variable: x
      domain: 0, 50, 100

      variation: f(x)
        0: 0, bottom
        50: 200, top
        100: 0, bottom
      ```

      **Dans ce modèle, le taux de ~50~ % donne la plus grande recette : ~200~ milliards d'euros.**

   b. On calcule les quatre recettes :

      $$\begin{align*} f(70) &= 560-0.08\times4\,900=168 \\ f(60) &= 480-0.08\times3\,600=192 \\ f(30) &= 240-0.08\times900=168 \\ f(20) &= 160-0.08\times400=128 \end{align*}$$

      De ~70~ % à ~60~ %, **la recette augmente** : elle passe de ~168~ à ~192~ milliards. De ~30~ % à ~20~ %, **la recette diminue** : elle passe de ~168~ à ~128~ milliards.

      **La différence vient du sommet, au taux de ~50~ %.** À droite du sommet, la recette augmente quand le taux baisse. À gauche du sommet, elle diminue quand le taux baisse.

2. On part du membre de droite et on développe :

   $$\begin{align*} &-0.08(x-30)(x-70) \\ &= -0.08(x^2-100x+2\,100) \\ &= -0.08x^2+8x-168 \end{align*}$$

   C'est bien ~f(x)-168~. Le facteur ~-0.08~ est toujours négatif. Les facteurs ~x-30~ et ~x-70~ sont nuls pour ~x=30~ et pour ~x=70~. Chacun est négatif avant cette valeur et positif après.

   ```variation
   variable: x
   domain: 0, 30, 70, 100

   sign: -0.08
     0,30: -
     30,70: -
     70,100: -

   sign: x-30
     0,30: -
     30: z
     30,70: +
     70,100: +

   sign: x-70
     0,30: -
     30,70: -
     70: z
     70,100: +

   sign: f(x)-168
     0,30: -
     30: z
     30,70: +
     70: z
     70,100: -
   ```

   La recette est d'au moins ~168~ milliards quand ~f(x)-168~ est positif ou nul. **Tous les taux de ~30~ % à ~70~ % conviennent.**

3.
   a. On factorise : ~g(x)=x(8-0.1x)~ et ~h(x)=x(8-0.05x)~. Les deux paraboles sont tournées vers le bas.

      - Pour ~g~ : ~x=0~, ou bien ~0.1x=8~, c'est-à-dire ~x=80~. L'axe est la droite d'équation ~x=40~.
      - Pour ~h~ : ~x=0~, ou bien ~0.05x=8~, c'est-à-dire ~x=160~. Un taux de ~160~ % n'a pas de sens ici, mais cette racine sert à trouver l'axe : c'est la droite d'équation ~x=80~.

      On calcule les ordonnées des sommets :

      $$\begin{align*} g(40) &= 320-0.1\times1\,600=160 \\ h(80) &= 640-0.05\times6\,400=320 \end{align*}$$

      **Avec le modèle ~g~, la plus grande recette est de ~160~ milliards d'euros, au taux de ~40~ %. Avec le modèle ~h~, elle est de ~320~ milliards d'euros, au taux de ~80~ %.**

   b. On compare les recettes à ~45~ % et à ~40~ %, en milliards d'euros. Par exemple, $f(45)=360-0.08\times2\,025=198$.

      | Modèle | $f$ | $g$ | $h$ |
      | --- | --- | --- | --- |
      | Recette à $45$ % | $198$ | $157.5$ | $258.75$ |
      | Recette à $40$ % | $192$ | $160$ | $240$ |

      **Le ministre a raison avec le modèle ~g~, mais il a tort avec les modèles ~f~ et ~h~.** Le taux de ~45~ % est à droite du sommet pour ~g~, et à gauche du sommet pour ~f~ et ~h~.

      ```courbe
      x: 0 ; 140
      y: 0 ; 350
      grille: 10 ; 50
      axes: x = taux (%) ; y = recette (milliards d'euros)
      f(x) = 8*x-0.08*x^2 sur [0 ; 100]   bleu   nom=f
      g(x) = 8*x-0.1*x^2 sur [0 ; 80]   orange   nom=g
      h(x) = 8*x-0.05*x^2 sur [0 ; 100]   violet pointillé   nom=h
      points: S(50 ; 200), T(40 ; 160), U(80 ; 320)
      taille: moyenne
      description: Trois courbes qui partent de l'origine. Celle de g a son sommet en T(40 ; 160) et revient à 0 au taux 80. Celle de f a son sommet en S(50 ; 200) et revient à 0 au taux 100. Celle de h, en pointillé, a son sommet en U(80 ; 320) et finit à 300 au taux 100.
      ```

4. **Ce que l'on peut conclure.** Dans ces trois modèles, la recette monte puis descend. Il existe donc un taux au-delà duquel augmenter l'impôt fait baisser la recette.

   **Ce que la courbe ne dit pas.** Elle ne dit pas où est le sommet : on a trouvé ~50~ %, ~40~ % et ~80~ % selon le modèle. On ne sait donc pas si le taux d'un pays est à gauche ou à droite du sommet. Les économistes en discutent, et la réponse dépend de l'impôt et du pays.

   Elle ne dit pas non plus quel taux est le meilleur. Pour en juger, on peut se demander à quoi sert l'argent de l'impôt et comment l'effort est partagé entre les habitants. C'est un choix de société, et les avis peuvent être différents.
