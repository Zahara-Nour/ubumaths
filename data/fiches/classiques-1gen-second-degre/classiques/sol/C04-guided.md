L'idée : la recette est un pourcentage des revenus déclarés. Quand le taux augmente, le pourcentage est plus grand, mais, dans ces modèles, les revenus déclarés sont plus petits. La recette monte donc, puis descend.

1.
   a. On remplace ~x~ par chaque taux : ~800-8*0=800~, ~800-8*50=400~ et ~800-8*100=0~. **Les revenus déclarés sont de ~800~, puis ~400~, puis ~0~ milliards d'euros.**

      Le modèle suppose que, plus le taux est élevé, moins les habitants ont intérêt à travailler ou à déclarer leurs revenus, car ils en gardent une plus petite part.

   b. L'État reçoit ~x~ % des revenus déclarés :

      $$\begin{align*} f(x) &= \dfrac{x}{100}(800-8x) \\ &= \dfrac{800x}{100}-\dfrac{8x^2}{100} \\ &= 8x-0.08x^2 \end{align*}$$

   c. On développe : ~-0.08x(x-100)=-0.08x^2+8x~. C'est bien ~f(x)~.

      **Les racines sont ~0~ et ~100~.** Au taux de ~0~ %, l'État ne prélève rien. Au taux de ~100~ %, il n'y a plus aucun revenu déclaré. **Dans les deux cas, la recette est nulle** : c'est l'idée de départ.

2.
   a. L'axe passe au milieu des racines ~0~ et ~100~ : **c'est la droite d'équation ~x=50~**. L'ordonnée du sommet est l'image de ~50~ :

      $$\begin{align*} f(50) &= 8\times50-0.08\times2\,500 \\ &= 400-200 \\ &= 200 \end{align*}$$

      **Le sommet est le point $(50\,;200)$.**

   b. Le coefficient de ~x^2~ est ~-0.08~, négatif : la parabole est tournée vers le bas.

      ```variation
      variable: x
      domain: 0, 50, 100

      variation: f(x)
        0: 0, bottom
        50: 200, top
        100: 0, bottom
      ```

      **Dans ce modèle, le taux de ~50~ % donne la plus grande recette : ~200~ milliards d'euros.**

   c. On calcule les quatre recettes :

      $$\begin{align*} f(70) &= 560-0.08\times4\,900=168 \\ f(60) &= 480-0.08\times3\,600=192 \\ f(30) &= 240-0.08\times900=168 \\ f(20) &= 160-0.08\times400=128 \end{align*}$$

      De ~70~ % à ~60~ %, **la recette augmente** : elle passe de ~168~ à ~192~ milliards. De ~30~ % à ~20~ %, **la recette diminue** : elle passe de ~168~ à ~128~ milliards.

      **Non, ce n'est pas toujours vrai.** Baisser le taux augmente la recette seulement si l'on reste à droite du sommet. À gauche du sommet, c'est l'inverse : la recette augmente quand le taux augmente.

3.
   a. On part du membre de droite et on développe :

      $$\begin{align*} &-0.08(x-30)(x-70) \\ &= -0.08(x^2-100x+2\,100) \\ &= -0.08x^2+8x-168 \end{align*}$$

      **C'est bien ~f(x)-168~.**

   b. Le facteur ~-0.08~ est toujours négatif. Le facteur ~x-30~ est nul pour ~x=30~, négatif avant et positif après. Le facteur ~x-70~ est nul pour ~x=70~, négatif avant et positif après.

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

   c. Les deux taux sont ~30~ % et ~70~ %. **Les habitants préfèrent sans doute ~30~ %** : l'État reçoit la même somme, et chacun garde une plus grande part de ses revenus.

4.
   a. On factorise : ~g(x)=x(8-0.1x)~. Donc ~x=0~, ou bien ~0.1x=8~, c'est-à-dire ~x=80~. La parabole est tournée vers le bas et son axe passe au milieu des racines : c'est la droite d'équation ~x=40~.

      $$\begin{align*} g(40) &= 8\times40-0.1\times1\,600 \\ &= 320-160 \\ &= 160 \end{align*}$$

      **Avec ce modèle, le taux de ~40~ % donne la plus grande recette : ~160~ milliards d'euros.**

   b. On factorise : ~h(x)=x(8-0.05x)~. Donc ~x=0~, ou bien ~0.05x=8~, c'est-à-dire ~x=160~. Un taux de ~160~ % n'a pas de sens ici, mais cette racine sert à trouver l'axe. Le milieu de ~0~ et ~160~ est ~80~ : **l'axe est la droite d'équation ~x=80~**.

      $$\begin{align*} h(80) &= 8\times80-0.05\times6\,400 \\ &= 640-320 \\ &= 320 \end{align*}$$

      **Le sommet est le point $(80\,;320)$.** La parabole est tournée vers le bas : la plus grande recette est de ~320~ milliards d'euros, au taux de ~80~ %.

      $$\begin{align*} h(100) &= 8\times100-0.05\times10\,000 \\ &= 800-500 \\ &= 300 \end{align*}$$

      Au taux de ~100~ %, la recette serait encore de ~300~ milliards : les habitants déclareraient ~300~ milliards de revenus et n'en garderaient rien. **Ce modèle ne respecte pas l'idée de départ. Il est peu réaliste pour les taux très élevés.**

   c. On compare les recettes à ~45~ % et à ~40~ %, en milliards d'euros. Par exemple, $f(45)=360-0.08\times2\,025=198$.

      | Modèle | $f$ | $g$ | $h$ |
      | --- | --- | --- | --- |
      | Recette à $45$ % | $198$ | $157.5$ | $258.75$ |
      | Recette à $40$ % | $192$ | $160$ | $240$ |

      **Le ministre a raison avec le modèle ~g~, mais il a tort avec les modèles ~f~ et ~h~.** Le taux de ~45~ % est à droite du sommet pour ~g~, et à gauche du sommet pour ~f~ et ~h~.

      Le graphique montre les trois recettes, avec leurs sommets.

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

5.
   a. Avec les trois modèles, la plus grande recette est au taux de ~50~ %, de ~40~ % ou de ~80~ %. **Non : savoir que la courbe monte puis descend ne suffit pas.** Il faut aussi savoir si le taux du pays est à gauche ou à droite du sommet, et la courbe de Laffer ne le dit pas. Les économistes en discutent, et la réponse dépend de l'impôt et du pays.
   b. C'est une question ouverte. **Le modèle dit seulement quel taux rapporte le plus à l'État. Il ne dit pas quel taux est le meilleur.** Pour en juger, on peut se demander à quoi sert l'argent de l'impôt et comment l'effort est partagé entre les habitants. C'est un choix de société, et les avis peuvent être différents.
