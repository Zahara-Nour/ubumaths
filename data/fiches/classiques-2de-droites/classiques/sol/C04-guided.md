L'idée est que la vitesse d'un train est la pente de son trait, et qu'une rencontre est un point d'intersection.

1.
   a. On lit les points $(0\,;0)$, $(1\,;60)$, $(1.5\,;60)$ et $(3\,;240)$.

      - De 8 h à 9 h, l'omnibus va de A à B : ~60~ km en ~1~ h. **Sa vitesse est ~60~ km/h.**
      - De 9 h à 9 h 30, sa position ne change pas. **Le segment horizontal représente un arrêt de ~30~ min en gare B.**
      - De 9 h 30 à 11 h, il va de B à E : ~180~ km en ~1.5~ h. **Sa vitesse est ~180/1.5=120~ km/h.**

      Dans chaque cas, la vitesse est la pente du segment.

   b. Il parcourt ~240~ km en ~3~ h. **Sa vitesse moyenne est ~240/3=80~ km/h.**
   c. Sur un segment vertical, le train serait à plusieurs endroits au même instant : **c'est impossible**. Quand la pente est négative, la position ~y~ diminue : **le train roule de E vers A**.

2.
   a. À l'instant ~t~, le train 1 a roulé pendant ~t~ heures à ~80~ km/h : **~y=80t~**. Il est en E quand ~80t=240~, donc quand ~t=3~. **Il arrive en E à 11 h.**
   b. Le train 2 roule vers A à ~120~ km/h : sa position diminue de ~120~ km par heure. **La pente est ~-120~.**

      L'équation est donc de la forme ~y=-120t+k~. À 8 h 30, on a ~t=0.5~ et ~y=240~. Ainsi ~240=-60+k~, donc ~k=300~. **L'équation est ~y=-120t+300~.**

      Le train est en A quand ~-120t+300=0~, donc quand ~t=300/120=2.5~. **Il arrive en A à 10 h 30.**

   c. On note $T_1$ et $T_2$ les traits des trains 1 et 2.

      ```courbe
      x: 0 ; 3.2
      y: 0 ; 260
      grille: 0.5 ; 60
      axes: x = t (h) ; y = y (km)
      f(x) = 80*x sur [0 ; 3]   bleu   nom=T_1
      g(x) = -120*x+300 sur [0.5 ; 2.5]   orange   nom=T_2
      points: M(1.5 ; 120)
      taille: grande
      description: Le trait T1 du train 1 monte de (0 ; 0) à (3 ; 240). Le trait T2 du train 2 descend de (0.5 ; 240) à (2.5 ; 0). Ils se coupent au point M (1.5 ; 120).
      ```

3. Les trains se croisent quand ils ont la même position au même instant :

   $$\begin{align*} 80t &= -120t+300 \\ 200t &= 300 \\ t &= 1.5 \end{align*}$$

   Alors ~y=80*1.5=120~. **Les trains 1 et 2 se croisent à 9 h 30, en gare C.** C'est le point $M$ du graphique.

4.
   a. La pente est ~180~, donc l'équation est de la forme ~y=180t+k~. À 9 h, on a ~t=1~ et ~y=0~. Ainsi ~180+k=0~, donc ~k=-180~. **L'équation est ~y=180t-180~.**
   b. On cherche l'intersection des traits des trains 2 et 3 :

      $$\begin{align*} 180t-180 &= -120t+300 \\ 300t &= 480 \\ t &= 1.6 \end{align*}$$

      Alors ~y=180*1.6-180=108~. Or ~0.6~ h, c'est ~0.6*60=36~ min. **Ils se rencontreraient à 9 h 36, au km ~108~, entre les gares B et C. C'est interdit.**

   c. On cherche l'intersection des traits des trains 1 et 3 :

      $$\begin{align*} 180t-180 &= 80t \\ 100t &= 180 \\ t &= 1.8 \end{align*}$$

      Alors ~y=80*1.8=144~. Or ~0.8~ h, c'est ~0.8*60=48~ min. **Le train 3 rattraperait le train 1 à 9 h 48, au km ~144~, entre les gares C et D. C'est interdit aussi.**

      Le train 3 est tracé en pointillé. Les rencontres interdites sont les points $K$ et $L$.

      ```courbe
      x: 0 ; 3.2
      y: 0 ; 260
      grille: 0.5 ; 60
      axes: x = t (h) ; y = y (km)
      f(x) = 80*x sur [0 ; 3]   bleu   nom=T_1
      g(x) = -120*x+300 sur [0.5 ; 2.5]   orange   nom=T_2
      h(x) = 180*x-180 sur [1 ; 7/3]   rouge pointillé   nom=T_3
      points: K(1.6 ; 108), L(1.8 ; 144)
      taille: grande
      description: Les traits des trains 1 et 2, et en pointillé le trait T3 du train 3 parti à 9 h. T3 coupe T2 au point K (1.6 ; 108), puis T1 au point L (1.8 ; 144).
      ```

5.
   a. Le train 3 part après le train 1 et ne doit pas le dépasser. Il ne peut donc pas arriver en E avant lui : **l'arrivée la plus tôt possible est 11 h**, en même temps que le train 1.

      Le trait a pour pente ~180~ et passe par $(3\,;240)$. Avec ~y=180t+k~, on a ~240=540+k~, donc ~k=-300~. **L'équation est ~y=180t-300~.**

      Le train part de A quand ~180t-300=0~, donc quand $t=\dfrac{300}{180}=\dfrac{5}{3}$. Cela fait $\dfrac{5}{3}\times60=100$ min, soit 1 h 40 min. **Le train 3 part à 9 h 40.**

   b. On cherche l'intersection avec le trait du train 2 :

      $$\begin{align*} 180t-300 &= -120t+300 \\ 300t &= 600 \\ t &= 2 \end{align*}$$

      Alors ~y=180*2-300=60~. **Les trains 2 et 3 se croisent à 10 h, en gare B : c'est permis.**

      ```courbe
      x: 0 ; 3.2
      y: 0 ; 260
      grille: 0.5 ; 60
      axes: x = t (h) ; y = y (km)
      f(x) = 80*x sur [0 ; 3]   bleu   nom=T_1
      g(x) = -120*x+300 sur [0.5 ; 2.5]   orange   nom=T_2
      h(x) = 180*x-300 sur [5/3 ; 3]   rouge   nom=T_3
      points: M(1.5 ; 120), N(2 ; 60)
      taille: grande
      description: L'horaire qui convient. Le trait T3 du train 3 part de l'axe des abscisses pour t = 5/3, coupe T2 au point N (2 ; 60) et rejoint T1 au point (3 ; 240).
      ```

      Vérifions les trois rencontres.

      - Les trains 1 et 2 se croisent en gare C, à 9 h 30.
      - Les trains 2 et 3 se croisent en gare B, à 10 h.
      - Les traits des trains 1 et 3 ont des pentes différentes : ils ont un seul point commun, $(3\,;240)$. Ces trains ne se retrouvent qu'à l'arrivée, en gare E, à 11 h.

      **Toutes les rencontres ont lieu en gare, deux trains à la fois : l'horaire convient.**

6.
   a. Le premier trait a pour équation ~y=80t~. Le deuxième train part un quart d'heure plus tard, donc ~y=80(t-0.25)~, c'est-à-dire **~y=80t-20~**. Les droites ont la même pente ~80~ et des ordonnées à l'origine différentes. **Elles sont strictement parallèles : ces deux trains ne se rencontrent jamais.**
   b. À un même instant, l'écart entre les positions est ~80t-(80t-20)=20~. **Il y a toujours ~20~ km entre les deux trains.** C'est la distance que le premier parcourt en un quart d'heure.
