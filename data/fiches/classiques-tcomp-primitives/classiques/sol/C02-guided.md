On remonte de l'accélération à la vitesse, puis de la vitesse à la distance : à chaque étape, on cherche une primitive, et une condition initiale fixe la constante.

1.
   a. L'accélération est la dérivée de la vitesse, donc **$v'(t)=9.8$**. Les primitives de cette fonction constante sont les fonctions $t\mapsto9.8t+C$, où ~C~ est un réel. Or ~v(0)=0~, donc ~C=0~. **Pour tout ~t>=0~, ~v(t)=9.8t~.** La vitesse augmente de ~9.8~ m/s chaque seconde : c'est bien la loi de Galilée.
   b. La vitesse est la dérivée de la distance, donc $d'(t)=9.8t$. Une primitive de $t\mapsto t$ est $t\mapsto\dfrac{t^2}{2}$, donc ~d(t)=4.9t^2+C~, où ~C~ est un réel. Or ~d(0)=0~, donc ~C=0~. **Pour tout ~t>=0~, ~d(t)=4.9t^2~.**
   c. **Deux primitives d'une même fonction sur un intervalle diffèrent d'une constante.** Il reste donc un seul nombre à trouver, la constante ~C~. Une seule valeur connue de la fonction suffit pour cela.
   d. Pour ~T>0~, on a ~v(T)=9.8T~, donc :

      $$T\times\dfrac{v(T)}{2}=T\times4.9T=4.9T^2=d(T)$$

      **On a bien $d(T)=T\times\dfrac{v(T)}{2}$.** La pierre parcourt la même distance qu'un corps qui irait, pendant toute la durée ~T~, à la moitié de la vitesse finale de la pierre.

      Pour ~T=3~, **$v(3)=9.8\times3=29.4$ m/s** et **$d(3)=3\times\dfrac{29.4}{2}=44.1$ m**.

2.
   a. L'équation est de la forme $y'=ay$, avec ~a=k~. **Ses solutions sont les fonctions $f:t\mapsto C e^{kt}$, où ~C~ est un réel.**
   b. On a $f(0)=C e^0=C$, donc ~C=0~. **Pour tout ~t>=0~, ~f(t)=0~ : lâchée sans élan, la pierre ne tomberait jamais.** À distance nulle, la vitesse est nulle, donc la pierre resterait sur place.
   c. Cette fois, ~C=0.01~ et ~k=2~, donc $f(t)=0.01\,e^{2t}$. On résout ~f(t)=1~ :

      $$\begin{align*} 0.01\,e^{2t} &= 1 \\ e^{2t} &= 100 \\ t &= \dfrac{\ln(100)}{2} \end{align*}$$

      **La pierre a parcouru ~1~ m au bout de $\dfrac{\ln(100)}{2}\approx2.30$ s.** On résout de même ~f(t)=100~ :

      $$\begin{align*} e^{2t} &= 10\,000 \\ t &= \dfrac{\ln(100^2)}{2} \\ t &= \ln(100) \end{align*}$$

      Pour passer de ~1~ m à ~100~ m, il faut $\ln(100)-\dfrac{\ln(100)}{2}=\dfrac{\ln(100)}{2}$. **Il faut encore environ ~2.30~ s.** La pierre mettrait autant de temps pour aller de ~1~ cm à ~1~ m que de ~1~ m à ~100~ m.

   d. On résout ~4.9t^2=1~ avec ~t>=0~ : $t=\sqrt{\dfrac{1}{4.9}}\approx0.45$. **Une pierre lâchée met environ ~0.45~ s pour parcourir ~1~ m.**

      **La fausse loi est à rejeter.** Sans aide, la pierre ne tomberait pas, alors que toute pierre lâchée tombe. Et si on l'aide, les durées obtenues ne ressemblent pas à celles d'une chute. Galilée avait raison d'y renoncer.

3.
   a. Une primitive de la fonction constante ~-9.8~ est $t\mapsto-9.8t$, donc ~w(t)=-9.8t+C~, où ~C~ est un réel. Or ~w(0)=24.5~. **Donc ~w(t)=24.5-9.8t~.**

      Comme $z'(t)=24.5-9.8t$, on a ~z(t)=24.5t-4.9t^2+C~, où ~C~ est un réel. Or ~z(0)=29.4~. **Donc ~z(t)=-4.9t^2+24.5t+29.4~.**

   b. On a $z'(t)=w(t)$. Or ~24.5-9.8t>=0~ équivaut à $t\leqslant\dfrac{24.5}{9.8}$, c'est-à-dire ~t<=2.5~. La hauteur ~z~ est donc croissante jusqu'à ~t=2.5~, puis décroissante. Son maximum est :

      $$\begin{align*} z(2.5) &= -4.9\times6.25+24.5\times2.5+29.4 \\ &= -30.625+61.25+29.4 \\ &= 60.025 \end{align*}$$

      **La pierre est au plus haut au bout de ~2.5~ s, à ~60.025~ m au-dessus de la mer.** À cet instant, sa vitesse est nulle.

   c. On résout ~z(t)=0~. Comme $24.5=4.9\times5$ et $29.4=4.9\times6$ :

      $$z(t)=-4.9\left(t^2-5t-6\right)$$

      Le trinôme ~t^2-5t-6~ a pour discriminant ~25+24=49~. Ses racines sont $\dfrac{5-7}{2}=-1$ et $\dfrac{5+7}{2}=6$. Seule la seconde est positive. **La pierre arrive dans la mer au bout de ~6~ s.**

      Sa vitesse est alors $w(6)=24.5-9.8\times6=-34.3$. Le signe moins indique qu'elle descend. Or $34.3\times3.6=123.48$. **La pierre arrive à ~34.3~ m/s, soit environ ~123~ km/h.**

   d. La dérivée de ~w^2~ est $2ww'$. Donc :

      $$\begin{align*} Q'(t) &= 2w(t)w'(t)+19.6\,z'(t) \\ &= 2w(t)\times(-9.8)+19.6\,w(t) \\ &= 0 \end{align*}$$

      **La dérivée de ~Q~ est nulle sur un intervalle, donc ~Q~ est constante.** Sa valeur est celle de l'instant ~0~ :

      $$\begin{align*} Q(0) &= 24.5^2+19.6\times29.4 \\ &= 600.25+576.24 \\ &= 1\,176.49 \end{align*}$$

      À l'arrivée dans la mer, ~z=0~, donc ~w^2=1176.49~. Or $\sqrt{1\,176.49}=34.3$. **On retrouve une vitesse d'arrivée de ~34.3~ m/s**, sans utiliser l'instant d'arrivée.

   e. On a toujours $w'(t)=-9.8$ et $z'(t)=w(t)$, donc ~Q~ est encore constante. De plus, ~(-24.5)^2=24.5^2~ : la constante est la même, $1\,176.49$. **La pierre arrive donc aussi à ~34.3~ m/s.** Lancer vers le haut ou vers le bas ne change pas la vitesse d'arrivée.

      Cette fois, ~w(t)=-24.5-9.8t~. La pierre descend, donc à l'arrivée ~w(t)=-34.3~ :

      $$\begin{align*} -24.5-9.8t &= -34.3 \\ 9.8t &= 9.8 \\ t &= 1 \end{align*}$$

      **La chute dure ~1~ s, au lieu de ~6~ s.**

      ```courbe
      x: 0 ; 7
      y: 0 ; 70
      grille: 1 ; 10
      axes: x = Temps (s) ; y = Hauteur (m)
      f(x) = -4.9*x^2+24.5*x+29.4 sur [0 ; 6]   bleu
      g(x) = 29.4-24.5*x-4.9*x^2 sur [0 ; 1]   orange pointillé
      points: S(2.5 ; 60.025)
      taille: grande
      description: Deux courbes partent du point (0 ; 29.4). En bleu, la pierre lancée vers le haut monte jusqu'au point S(2.5 ; 60.025), puis descend et atteint l'axe des abscisses au temps 6. En orange pointillé, la pierre lancée vers le bas atteint l'axe des abscisses au temps 1.
      ```

      Lancée vers le haut, la pierre repasse à la hauteur de la falaise au bout de ~5~ s. Elle descend alors à ~24.5~ m/s, comme si on venait de la lancer vers le bas. Il lui reste ~1~ s de chute.

4.
   a. On a $u'(t)=-7$ et ~u(0)=u_0~, donc **~u(t)=u_0-7t~**. Comme $p'(t)=u_0-7t$ et ~p(0)=0~, on obtient **~p(t)=u_0 t-3.5t^2~**.
   b. La voiture s'arrête quand ~u(t)=0~, c'est-à-dire ~7t=u_0~. **Le freinage dure $\dfrac{u_0}{7}$ secondes.** La distance de freinage est :

      $$\begin{align*} p\left(\dfrac{u_0}{7}\right) &= \dfrac{u_0^2}{7}-3.5\times\dfrac{u_0^2}{49} \\ &= \dfrac{u_0^2}{7}-\dfrac{u_0^2}{14} \\ &= \dfrac{u_0^2}{14} \end{align*}$$

      **La distance de freinage est $\dfrac{u_0^2}{14}$ mètres.**

      | Vitesse initiale | Durée | Distance |
      | --- | --- | --- |
      | $14$ m/s ($50.4$ km/h) | $2$ s | $14$ m |
      | $28$ m/s ($100.8$ km/h) | $4$ s | $56$ m |

      **Quand la vitesse double, la distance de freinage est multipliée par ~4~**, car elle est proportionnelle au carré de la vitesse.

   c. On dérive, avec $u'(t)=-7$ et $p'(t)=u(t)$ :

      $$\begin{align*} 2u(t)u'(t)+14\,p'(t) &= 2u(t)\times(-7)+14\,u(t) \\ &= 0 \end{align*}$$

      La dérivée est nulle sur un intervalle, donc $u(t)^2+14\,p(t)$ est constant. À ~t=0~, on a ~u(0)=u_0~ et ~p(0)=0~. **La constante est ~u_0^2~.**

   d. La première voiture s'arrête après ~14~ m, d'après la question 4) b). Pour la seconde, la constante est ~20^2=400~. Quand elle a parcouru ~14~ m, sa vitesse ~u~ vérifie :

      $$\begin{align*} u^2+14\times14 &= 400 \\ u^2 &= 204 \end{align*}$$

      Donc $u=\sqrt{204}\approx14.3$ m/s, et $\sqrt{204}\times3.6\approx51.4$. **La seconde voiture roule encore à environ ~51~ km/h.**

      Elle roulait à ~72~ km/h et la première à ~50.4~ km/h. **Là où la première est arrêtée, la seconde va encore un peu plus vite que la première avant de freiner.** Un peu de vitesse en plus change tout devant un obstacle.

5.
   a. Une primitive de $t\mapsto e^{-0.2t}$ est $t\mapsto\dfrac{e^{-0.2t}}{-0.2}=-5\,e^{-0.2t}$. Donc $g(t)=-30\,e^{-0.2t}+C$, où ~C~ est un réel. La voiture est à l'arrêt à ~t=0~, donc ~g(0)=0~ et ~C=30~. **Pour tout ~t>=0~, $g(t)=30-30\,e^{-0.2t}$.**

      On cherche une primitive de ~g~. Une primitive de $t\mapsto-30\,e^{-0.2t}$ est $t\mapsto150\,e^{-0.2t}$, donc $h(t)=30t+150\,e^{-0.2t}+C$, où ~C~ est un réel. Or ~h(0)=0~, donc ~150+C=0~ et ~C=-150~. **Pour tout ~t>=0~, $h(t)=30t+150\,e^{-0.2t}-150$.**

   b. On a $g'(t)=6\,e^{-0.2t}>0$ : **~g~ est strictement croissante**. Quand ~t~ tend vers $+\infty$, $e^{-0.2t}$ tend vers ~0~. **La limite de ~g~ en $+\infty$ est ~30~.**

      La voiture va de plus en plus vite et sa vitesse se rapproche de ~30~ m/s, soit ~108~ km/h. Comme $30\,e^{-0.2t}>0$, on a toujours ~g(t)<30~. **La vitesse limite n'est jamais atteinte.**

      ```courbe
      x: 0 ; 30
      y: 0 ; 35
      grille: 5 ; 5
      axes: x = Temps (s) ; y = Vitesse (m/s)
      f(x) = 30   gris pointillé
      g(x) = 30-30*e^(-0.2*x) sur [0 ; 30]   bleu nom=g
      taille: grande
      description: La courbe de la vitesse g, en bleu, part du point (0 ; 0). Elle monte vite, puis de plus en plus lentement, et se rapproche par-dessous de la droite horizontale d'équation y = 30, en gris pointillé.
      ```

   c. On calcule :

      $$\begin{align*} g(10) &= 30-30\,e^{-2}\approx25.9 \\ h(10) &= 150+150\,e^{-2}\approx170.3 \end{align*}$$

      **Au bout de ~10~ s, la voiture roule à environ ~25.9~ m/s et a parcouru environ ~170~ m.**

      Avec une accélération constante de ~6~ m/s², la vitesse serait ~6t~ et la distance ~3t^2~. **Au bout de ~10~ s, on aurait ~60~ m/s et ~300~ m.** Une vitesse de ~60~ m/s, soit ~216~ km/h, n'est pas réaliste ici.

   d. On cherche ~t~ tel que $g(t)=0.9\times30$ :

      $$\begin{align*} 30-30\,e^{-0.2t} &= 27 \\ e^{-0.2t} &= 0.1 \\ -0.2t &= -\ln(10) \\ t &= 5\ln(10) \end{align*}$$

      **La voiture atteint ~90~ % de sa vitesse limite au bout de $5\ln(10)\approx11.5$ s.**

   e. On calcule le second membre avec ~y=g~ :

      $$\begin{align*} -0.2\,g(t)+6 &= -0.2\left(30-30\,e^{-0.2t}\right)+6 \\ &= -6+6\,e^{-0.2t}+6 \\ &= 6\,e^{-0.2t} \end{align*}$$

      C'est $g'(t)$. **La fonction ~g~ est donc solution de $y'=-0.2y+6$.**

      Une fonction constante a une dérivée nulle. On résout ~-0.2y+6=0~ : ~y=30~. **La solution constante est ~30~ : c'est la vitesse limite de la voiture.** À cette vitesse, l'accélération serait nulle.

      L'équation dit que l'accélération est ~6~ moins ~0.2~ fois la vitesse. **Plus la voiture va vite, plus son accélération est faible.**
