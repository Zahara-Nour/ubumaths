L'idée est que la distance de chute dépend du carré de la durée, et pas de la masse du corps.

1. La petite pierre freine la grosse, donc l'ensemble tombe à une vitesse plus petite que ~8~. Mais l'ensemble est plus lourd que la grosse pierre. D'après la supposition, il tombe donc à une vitesse plus grande que ~8~. C'est une contradiction. **Par l'absurde, la supposition est fausse : un corps plus lourd ne tombe pas plus vite.**

2. Les distances totales sont ~1~, ~1+3=4~, ~4+5=9~ et ~9+7=16~. **Ce sont les carrés ~1^2~, ~2^2~, ~3^2~ et ~4^2~.**

   Après ~n~ durées, la distance totale est ~n^2~. Une durée plus tard, elle est ~(n+1)^2~. Pendant cette durée, la bille parcourt :

   $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

   **Elle parcourt ~2n+1~ unités.** Avant la 10e durée, il s'est écoulé ~9~ durées. On prend ~n=9~ : ~2*9+1=19~. **La bille parcourt ~19~ unités pendant la 10e durée**, et ~10^2=100~ unités en tout.

3. Soit ~a~ et ~b~ deux nombres tels que ~0<=a<b~.

   $$\begin{align*} d(b)-d(a) &= 4.9b^2-4.9a^2 \\ &= 4.9(b-a)(b+a) \end{align*}$$

   Comme ~b-a>0~ et ~b+a>0~, ce produit est strictement positif, donc ~d(a)<d(b)~. **La fonction ~d~ est croissante sur $[0\,;+\infty[$.**

   ~4.9t^2=78.4~ équivaut à ~t^2=16~, donc ~t=4~ ou ~t=-4~. Une durée est positive. **La chute de ~78.4~ m dure ~4~ s.**

   Comme ~d~ est croissante, ~t<2.5~ équivaut à ~d(t)<d(2.5)~. Or ~4.9*2.5^2=30.625~. **La chute dure moins de ~2.5~ s quand la hauteur est inférieure à ~30.625~ m, soit environ ~30.6~ m.**

   Sur toute la chute, ~78.4/4=19.6~ et ~19.6*3.6=70.56~. **La vitesse moyenne est ~19.6~ m/s, soit environ ~71~ km/h.**

   En ~3~ s, le corps est tombé de ~4.9*9=44.1~ m. Pendant la dernière seconde, il parcourt ~78.4-44.1=34.3~ m, et ~34.3*3.6=123.48~. **Sa vitesse moyenne pendant cette seconde est ~34.3~ m/s, soit environ ~123~ km/h.** Le corps va de plus en plus vite.

4. Sur la Lune, ~0.81t^2=1.6~ avec ~t>=0~, donc $t=\sqrt{\dfrac{1.6}{0.81}}$, soit $t\approx1.4$. Sur Terre, ~4.9t^2=1.6~ avec ~t>=0~, donc $t=\sqrt{\dfrac{1.6}{4.9}}$, soit $t\approx0.57$. **La chute dure environ ~1.4~ s sur la Lune et ~0.57~ s sur Terre.**

   Pour une hauteur quelconque, on note ~s~ la durée de la chute sur Terre et ~t~ sa durée sur la Lune, avec ~s>0~ et ~t>0~. La hauteur est la même, donc ~0.81t^2=4.9s^2~. On en déduit :

   $$\left(\dfrac{t}{s}\right)^2=\dfrac{4.9}{0.81}$$

   Le quotient est positif, donc $\dfrac{t}{s}=\sqrt{\dfrac{4.9}{0.81}}$, soit environ ~2.5~. Ce nombre ne dépend pas de la hauteur. **La chute dure toujours environ ~2.5~ fois plus longtemps sur la Lune.**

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
