On remonte de l'accélération à la vitesse, puis de la vitesse à la distance : à chaque étape, on cherche une primitive, et une condition initiale fixe la constante. En effet, deux primitives d'une même fonction sur un intervalle diffèrent d'une constante.

1. On a $v'(t)=9.8$, donc ~v(t)=9.8t+C~, où ~C~ est un réel. La pierre est lâchée sans élan : ~v(0)=0~, donc ~C=0~. **Pour tout ~t>=0~, ~v(t)=9.8t~.**

   On a $d'(t)=9.8t$, donc ~d(t)=4.9t^2+C~, où ~C~ est un réel. Or ~d(0)=0~, donc ~C=0~. **Pour tout ~t>=0~, ~d(t)=4.9t^2~.**

   Un corps qui irait à la vitesse constante $\dfrac{v(T)}{2}$ pendant la durée ~T~ parcourrait :

   $$T\times\dfrac{v(T)}{2}=T\times4.9T=4.9T^2=d(T)$$

   **C'est bien la distance parcourue par la pierre.** Par exemple, en ~3~ s, la pierre atteint ~29.4~ m/s et parcourt $3\times14.7=44.1$ m.

2. L'équation est de la forme $y'=ay$, avec ~a=k~. Ses solutions sont les fonctions $t\mapsto C e^{kt}$, où ~C~ est un réel, et ~f(0)=C~.

   Si ~f(0)=0~, alors ~C=0~ et ~f(t)=0~ pour tout ~t>=0~. **Selon cette loi, une pierre lâchée ne tomberait jamais.**

   Si ~f(0)=0.01~ et ~k=2~, alors $f(t)=0.01\,e^{2t}$. On résout ~f(t)=1~, puis ~f(t)=100~ :

   - $e^{2t}=100$ donne $t=\dfrac{\ln(100)}{2}$ ;
   - $e^{2t}=100^2$ donne $t=\ln(100)$.

   Pour aller de ~1~ m à ~100~ m, il faut donc $\ln(100)-\dfrac{\ln(100)}{2}=\dfrac{\ln(100)}{2}$. **Les deux durées sont égales, à $\dfrac{\ln(100)}{2}\approx2.30$ s**, alors que la seconde distance est ~100~ fois plus grande (~99~ m au lieu de ~0.99~ m).

   Avec la loi de la question 1), ~4.9t^2=1~ donne $t=\sqrt{\dfrac{1}{4.9}}\approx0.45$ : la pierre met environ ~0.45~ s pour parcourir ~1~ m.

   **La fausse loi est à rejeter.** Sans aide, la pierre ne tomberait pas, alors que toute pierre lâchée tombe. Et si on l'aide, les durées obtenues ne ressemblent pas à celles d'une chute.

3.
   a. On a $w'(t)=-9.8$ et ~w(0)=24.5~, donc ~w(t)=24.5-9.8t~. Comme $z'(t)=w(t)$ et ~z(0)=29.4~, on obtient ~z(t)=-4.9t^2+24.5t+29.4~.

      Or ~w(t)>=0~ équivaut à ~t<=2.5~ : la hauteur ~z~ est croissante jusqu'à ~t=2.5~, puis décroissante. De plus :

      $$z(2.5)=-30.625+61.25+29.4=60.025$$

      **La hauteur maximale est ~60.025~ m, atteinte au bout de ~2.5~ s.**

      Pour l'arrivée dans la mer, on résout ~z(t)=0~ :

      $$z(t)=-4.9\left(t^2-5t-6\right)$$

      Le trinôme ~t^2-5t-6~ a pour discriminant ~49~ et pour racines ~-1~ et ~6~. Le temps est positif, donc ~t=6~. De plus, $w(6)=24.5-58.8=-34.3$. **La pierre arrive dans la mer au bout de ~6~ s, à ~34.3~ m/s**, soit environ ~123~ km/h.

   b. La dérivée de ~w^2~ est $2ww'$. Donc :

      $$\begin{align*} Q'(t) &= 2w(t)w'(t)+19.6\,z'(t) \\ &= 2w(t)\times(-9.8)+19.6\,w(t) \\ &= 0 \end{align*}$$

      **La dérivée de ~Q~ est nulle sur un intervalle, donc ~Q~ est constante.** On n'a pas utilisé la vitesse de lancer : c'est vrai dans tous les cas.

      Si on lance la pierre vers le bas, ~w(0)=-24.5~. La constante est :

      $$\begin{align*} Q(0) &= (-24.5)^2+19.6\times29.4 \\ &= 600.25+576.24 \\ &= 1\,176.49 \end{align*}$$

      À l'arrivée, ~z=0~, donc ~w^2=1176.49~, et $\sqrt{1\,176.49}=34.3$. **La pierre arrive à ~34.3~ m/s, comme si on l'avait lancée vers le haut** : le carré de la vitesse de lancer est le même dans les deux cas.

      Ici, ~w(t)=-24.5-9.8t~. La pierre descend, donc on résout ~-24.5-9.8t=-34.3~, ce qui donne ~t=1~. **Cette chute dure ~1~ s, au lieu de ~6~ s.**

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

4. On a $u'(t)=-7$ et ~u(0)=u_0~, donc ~u(t)=u_0-7t~. Comme $p'(t)=u(t)$ et ~p(0)=0~, on obtient ~p(t)=u_0 t-3.5t^2~. La voiture s'arrête quand ~u(t)=0~, donc à l'instant $\dfrac{u_0}{7}$ :

   $$\begin{align*} p\left(\dfrac{u_0}{7}\right) &= \dfrac{u_0^2}{7}-3.5\times\dfrac{u_0^2}{49} \\ &= \dfrac{u_0^2}{7}-\dfrac{u_0^2}{14} \\ &= \dfrac{u_0^2}{14} \end{align*}$$

   **La distance de freinage est $\dfrac{u_0^2}{14}$ mètres.** Elle est proportionnelle au carré de la vitesse : **quand la vitesse double, elle est multipliée par ~4~**.

   On dérive $u(t)^2+14\,p(t)$ :

   $$\begin{align*} 2u(t)u'(t)+14\,p'(t) &= 2u(t)\times(-7)+14\,u(t) \\ &= 0 \end{align*}$$

   La dérivée est nulle sur un intervalle : **$u(t)^2+14\,p(t)$ est constant, égal à sa valeur ~u_0^2~ à l'instant ~0~**.

   La première voiture s'arrête après $\dfrac{14^2}{14}=14$ m. Quand la seconde a parcouru ~14~ m, sa vitesse ~u~ vérifie :

   $$\begin{align*} u^2+14\times14 &= 20^2 \\ u^2 &= 204 \end{align*}$$

   Donc $u=\sqrt{204}\approx14.3$ m/s, et $\sqrt{204}\times3.6\approx51.4$. **La seconde voiture roule encore à environ ~51~ km/h**, un peu plus vite que la première avant de freiner (~50.4~ km/h).

5. Une primitive de $t\mapsto6\,e^{-0.2t}$ est $t\mapsto-30\,e^{-0.2t}$, donc $g(t)=-30\,e^{-0.2t}+C$, où ~C~ est un réel. Or ~g(0)=0~, donc ~C=30~. **Pour tout ~t>=0~, $g(t)=30-30\,e^{-0.2t}$.**

   On cherche une primitive de ~g~ : $h(t)=30t+150\,e^{-0.2t}+C$, où ~C~ est un réel. Or ~h(0)=0~, donc ~C=-150~. **Pour tout ~t>=0~, $h(t)=30t+150\,e^{-0.2t}-150$.**

   Quand ~t~ tend vers $+\infty$, $e^{-0.2t}$ tend vers ~0~, donc ~g(t)~ tend vers ~30~. **La vitesse limite est ~30~ m/s, soit ~108~ km/h.** Comme $30\,e^{-0.2t}>0$, elle n'est jamais atteinte.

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

   On résout $g(t)=0.9\times30$ :

   $$\begin{align*} 30-30\,e^{-0.2t} &= 27 \\ e^{-0.2t} &= 0.1 \\ t &= 5\ln(10) \end{align*}$$

   **La voiture atteint ~90~ % de la vitesse limite au bout de $5\ln(10)\approx11.5$ s.**

   On a $h(10)=300+150\,e^{-2}-150\approx170.3$. **Au bout de ~10~ s, la voiture a parcouru environ ~170~ m.**

   Enfin, on calcule le second membre de l'équation avec ~y=g~ :

   $$\begin{align*} -0.2\,g(t)+6 &= -0.2\left(30-30\,e^{-0.2t}\right)+6 \\ &= 6\,e^{-0.2t} \\ &= g'(t) \end{align*}$$

   **La fonction ~g~ est donc solution de $y'=-0.2y+6$.** La solution constante de cette équation vérifie ~-0.2y+6=0~, donc ~y=30~ : **on retrouve la vitesse limite**. Plus la voiture va vite, plus son accélération est faible ; à ~30~ m/s, elle serait nulle.
