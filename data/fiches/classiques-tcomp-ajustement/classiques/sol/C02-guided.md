Plus une galaxie est loin, plus elle s'éloigne vite, en moyenne. Si cette loi est proportionnelle, elle donne un âge à l'Univers. Encore faut-il que les distances soient justes.

1.
   a. Le nuage monte : la vitesse a tendance à augmenter avec la distance. Mais les points sont dispersés. **Cinq galaxies s'approchent de nous** (vitesse négative). **Elles sont toutes assez proches**, à moins de ~1~ Mpc.
   b. On calcule la moyenne des ~24~ distances, puis celle des ~24~ vitesses. **Le point moyen a pour coordonnées $(0.911\,;373)$ environ.** En moyenne, ces galaxies sont à ~0.911~ Mpc et s'éloignent à ~373~ km/s.

2.
   a. La calculatrice donne **$v=454.2d-40.8$** et **$r\approx0.790$**. Sous la figure, ~x~ et ~y~ remplacent ~d~ et ~v~.

      ```nuage
      titre: Le nuage et la droite des moindres carrés
      nom x: d (Mpc)
      nom y: v (km/s)
      x: 0.032 ; 0.034 ; 0.214 ; 0.263 ; 0.275 ; 0.275 ; 0.45 ; 0.5 ; 0.5 ; 0.63 ; 0.8 ; 0.9 ; 0.9 ; 0.9 ; 0.9 ; 1 ; 1.1 ; 1.1 ; 1.4 ; 1.7 ; 2 ; 2 ; 2 ; 2
      y: 170 ; 290 ; -130 ; -70 ; -185 ; -220 ; 200 ; 290 ; 270 ; 200 ; 300 ; -30 ; 650 ; 150 ; 500 ; 920 ; 450 ; 500 ; 500 ; 960 ; 500 ; 850 ; 800 ; 1090
      ajustement: affine
      arrondi: 1
      description: La droite est croissante. Les points sont dispersés autour.
      ```

   b. On remplace ~d~ par ~1.5~ :

      $$454.2\times1.5-40.8=640.5$$

      **La galaxie s'éloigne à environ ~640~ km/s.** C'est une **interpolation** : ~1.5~ est compris entre la plus petite et la plus grande des distances mesurées. L'estimation reste imprécise, car les points sont dispersés.
   c. Pour ~d=0~, on obtient **~-40.8~ km/s**. Une galaxie à distance nulle serait ici même : sa vitesse par rapport à nous devrait être nulle. **Le modèle n'est pas satisfaisant près de ~0~.**

3.
   a. On développe chaque carré. Pour le premier :

      $$(v_1-Hd_1)^2=v_1^2-2H\times d_1\times v_1+H^2\times d_1^2$$

      On additionne les ~24~ résultats, en regroupant les termes en $H^2$, puis en ~H~ :

      $$\begin{align*} S(H) &\approx 29.518H^2-2\times12\,513.7H \\ &\ \ +6\,511\,425 \end{align*}$$

      Or $2\times12\,513.7=25\,027.4$. **On obtient $S(H)\approx29.518H^2-25\,027.4H+6\,511\,425$.**
   b. C'est un trinôme en ~H~, et $29.518>0$ : il a un minimum, atteint en

      $$H=\dfrac{25\,027.4}{2\times29.518}\approx424$$

      **La meilleure droite passant par l'origine est $v=424d$ environ.** Une galaxie située ~1~ Mpc plus loin s'éloigne plus vite de ~424~ km/s.

4.
   a. Comme $v=Hd$ :

      $$\dfrac{d}{v}=\dfrac{d}{Hd}=\dfrac{1}{H}$$

      **Cette durée ne dépend pas de ~d~ : elle est la même pour toutes les galaxies.** Une galaxie deux fois plus loin va deux fois plus vite. Toutes seraient donc parties en même temps.
   b. Une galaxie à ~1~ Mpc doit parcourir $3.09\times10^{19}$ km, à la vitesse de ~H~ km/s. La durée est donc $\dfrac{3.09\times10^{19}}{H}$ secondes. On divise par le nombre de secondes d'une année :

      $$\dfrac{3.09\times10^{19}}{3.16\times10^7}\approx9.78\times10^{11}$$

      **La durée est d'environ $\dfrac{9.78\times10^{11}}{H}$ années.**
   c. Pour ~H=424~, puis pour ~H=500~ :

      $$\dfrac{9.78\times10^{11}}{424}\approx2.3\times10^9$$

      $$\dfrac{9.78\times10^{11}}{500}\approx1.96\times10^9$$

      **L'Univers aurait environ ~2.3~ milliards d'années, ou ~1.96~ milliard. Il serait plus jeune que la Terre : c'est une contradiction.**

5.
   a. On avait $H\approx\dfrac{12\,513.7}{29.518}$. Chaque produit $d_1\times v_1$ devient $k\times d_1\times v_1$ : la somme du numérateur est multipliée par ~k~. Chaque carré $d_1^2$ devient $k^2\times d_1^2$ : la somme du dénominateur est multipliée par $k^2$. Or $\dfrac{k}{k^2}=\dfrac{1}{k}$. **Donc ~H~ est divisé par ~k~.**
   b. On cherche ~k~ tel que $\dfrac{500}{k}=70$ :

      $$k=\dfrac{500}{70}\approx7$$

      **Les distances de Hubble étaient environ sept fois trop petites.** Le coefficient ~r~ ne pouvait pas le montrer, puisqu'il est le même avec les bonnes distances. **Un bon alignement ne garantit pas que les mesures sont justes.**
   c. Avec ~H=70~ :

      $$\dfrac{9.78\times10^{11}}{70}\approx1.40\times10^{10}$$

      **On trouve environ ~14.0~ milliards d'années, proche des ~13.8~ milliards retenus aujourd'hui.** La contradiction disparait. Il faut rester prudent : ce calcul remonte jusqu'au début de l'Univers et suppose que la vitesse est restée constante. C'est une extrapolation.
