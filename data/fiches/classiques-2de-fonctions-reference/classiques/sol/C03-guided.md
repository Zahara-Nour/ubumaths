L'idée est que la distance de chute dépend du carré de la durée, et pas de la masse du corps.

1.
   a. La petite pierre retient la grosse : **l'ensemble tombe à une vitesse plus petite que ~8~**.
   b. L'ensemble est plus lourd que la grosse pierre, donc il devrait tomber plus vite qu'elle : **à une vitesse plus grande que ~8~**.
   c. Une vitesse ne peut pas être à la fois plus petite et plus grande que ~8~ : c'est une contradiction. **La supposition est fausse : un corps plus lourd ne tombe pas plus vite.** C'est un **raisonnement par l'absurde**.

2.
   a. On ajoute les distances : ~1~, puis ~1+3=4~, puis ~4+5=9~, puis ~9+7=16~. **On obtient les carrés ~1^2~, ~2^2~, ~3^2~ et ~4^2~.**
   b. On développe :

      $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

      Après ~n~ durées, la distance totale est ~n^2~. Une durée plus tard, elle est ~(n+1)^2~. La bille parcourt donc ~2n+1~ unités pendant cette durée. **Ce nombre est impair** : pour ~n=0~, ~1~, ~2~, ~3~, on retrouve ~1~, ~3~, ~5~, ~7~.

   c. Avant la 10e durée, il s'est écoulé ~9~ durées. On prend ~n=9~ : ~2*9+1=19~. **La bille parcourt ~19~ unités pendant la 10e durée.** La distance totale est ~10^2=100~ : **~100~ unités**.

3.
   a. **~d(1)=4.9~**, puis ~4.9*4=19.6~ et ~4.9*9=44.1~, donc **~d(2)=19.6~ et ~d(3)=44.1~**.
   b. On factorise :

      $$\begin{align*} d(b)-d(a) &= 4.9b^2-4.9a^2 \\ &= 4.9(b^2-a^2) \\ &= 4.9(b-a)(b+a) \end{align*}$$

      Comme ~0<=a<b~, on a ~b-a>0~ et ~b+a>0~. Le produit est strictement positif, donc ~d(a)<d(b)~. **La fonction ~d~ est croissante sur $[0\,;+\infty[$.**

   c. ~d(2t)=4.9*(2t)^2~, donc ~d(2t)=4*4.9t^2~, c'est-à-dire ~d(2t)=4d(t)~. **Quand la durée double, la distance est multipliée par ~4~.**

4.
   a. On résout ~4.9t^2=78.4~. On divise par ~4.9~ : ~t^2=16~, donc ~t=4~ ou ~t=-4~. Une durée est positive. **La chute dure ~4~ s.**
   b. ~4.9t^2=57~ équivaut à $t^2=\dfrac{57}{4.9}$. Comme ~t>=0~, $t=\sqrt{\dfrac{57}{4.9}}$, soit $t\approx3.4$. **La chute dure environ ~3.4~ s.**
   c. La fonction ~d~ est croissante sur $[0\,;+\infty[$, donc ~t<2.5~ équivaut à ~d(t)<d(2.5)~. Or ~4.9*2.5^2=30.625~. **La chute dure moins de ~2.5~ s quand la hauteur est inférieure à ~30.625~ m, soit environ ~30.6~ m.**

5.
   a. La chute dure ~4~ s et ~78.4/4=19.6~. **La vitesse moyenne est ~19.6~ m/s.** On multiplie par ~3.6~ : ~19.6*3.6=70.56~, **soit environ ~71~ km/h**.
   b. En ~3~ s, le corps est tombé de ~d(3)=44.1~ m. Pendant la dernière seconde, il parcourt ~78.4-44.1=34.3~ m. **Sa vitesse moyenne pendant cette seconde est ~34.3~ m/s.** Or ~34.3*3.6=123.48~, **soit environ ~123~ km/h**.
   c. La vitesse moyenne pendant la dernière seconde est bien plus grande que sur toute la chute. **Le corps va de plus en plus vite.**

6.
   a. Sur la Lune, ~0.81t^2=1.6~ avec ~t>=0~, donc $t=\sqrt{\dfrac{1.6}{0.81}}$, soit $t\approx1.4$. **La chute dure environ ~1.4~ s sur la Lune.**

      Sur Terre, ~4.9t^2=1.6~ avec ~t>=0~, donc $t=\sqrt{\dfrac{1.6}{4.9}}$, soit $t\approx0.57$. **Sans air, elle durerait environ ~0.57~ s sur Terre.**

   b. Pour une même durée, on tombe de moins haut sur la Lune : la courbe de ~m~ est en dessous de celle de ~d~.

      ```courbe
      x: 0 ; 3.5
      y: 0 ; 50
      grille: 0.5 ; 5
      axes: x = t (s) ; y = distance (m)
      d(x) = 4.9*x^2 sur [0 ; 3]   bleu   nom=C_d
      m(x) = 0.81*x^2 sur [0 ; 3]   orange   nom=C_m
      taille: moyenne
      description: Courbes des fonctions d et m sur l'intervalle [0 ; 3]. Elles partent de l'origine et montent. La courbe de d monte beaucoup plus vite que celle de m.
      ```

   c. Les deux chutes ont la même hauteur, donc ~0.81t^2=4.9s^2~. On divise les deux membres par ~0.81~, puis par ~s^2~, qui n'est pas nul :

      $$\dfrac{t^2}{s^2}=\dfrac{4.9}{0.81}$$

      Donc $\left(\dfrac{t}{s}\right)^2=\dfrac{4.9}{0.81}$. Le quotient est positif, donc $\dfrac{t}{s}=\sqrt{\dfrac{4.9}{0.81}}$, soit environ ~2.5~. Ce nombre ne dépend pas de ~y~. **Quelle que soit la hauteur, la chute dure environ ~2.5~ fois plus longtemps sur la Lune.**
