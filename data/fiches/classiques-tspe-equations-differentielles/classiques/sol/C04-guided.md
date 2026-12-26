L'idée : avec l'air, la vitesse se rapproche d'une valeur limite, celle pour laquelle le freinage compense la gravité.

1.
   a. La fonction ~v~ est une primitive de la fonction constante ~9.8~ et ~v(0)=0~, donc **~v(t)=9.8t~**. La fonction ~d~ est une primitive de ~v~ et ~d(0)=0~, donc **~d(t)=4.9t^2~**.
   b. La goutte touche le sol quand ~4.9t^2=1000~, c'est-à-dire $t^2=\dfrac{10\,000}{49}$. Comme $t\geqslant0$, **$t=\dfrac{100}{7}\approx14.3$ secondes**. Sa vitesse est alors $9.8\times\dfrac{100}{7}=140$ m/s. On multiplie par ~3.6~ : **~504~ km/h**.

      C'est ~20~ fois la vitesse mesurée : la pluie serait très dangereuse. **On ne peut pas négliger l'air.**

2.
   a. L'équation $y'=-1.4y+9.8$ est du type $y'=ay+b$. Une fonction constante est solution si ~0=-1.4y+9.8~, c'est-à-dire ~y=7~. Les solutions sont donc les fonctions $t\mapsto Ce^{-1.4t}+7$, où ~C~ est un réel. La condition ~v(0)=0~ donne ~C=-7~ : **$v(t)=7(1-e^{-1.4t})$**.
   b. Pour tout $t\geqslant0$, $v'(t)=9.8e^{-1.4t}>0$ : **~v~ est strictement croissante**. Quand ~t~ tend vers $+\infty$, ~-1.4t~ tend vers $-\infty$, donc $e^{-1.4t}$ tend vers ~0~ :

      $$\lim\limits_{t \to +\infty} v(t)=7$$

      **La vitesse limite est ~7~ m/s**, la vitesse mesurée.
   c. On a $v(t)=7-7e^{-1.4t}$. Une primitive de $t\mapsto e^{-1.4t}$ est $t\mapsto-\dfrac{1}{1.4}e^{-1.4t}$, et $\dfrac{7}{1.4}=5$. Il existe donc un réel ~K~ tel que $d(t)=7t+5e^{-1.4t}+K$. La condition ~d(0)=0~ donne ~K=-5~ :

      $$d(t)=7t-5(1-e^{-1.4t})$$

   d. On cherche ~t~ tel que $v(t)=0.99\times7=6.93$ :

      $$\begin{align*} 7(1-e^{-1.4t}) &= 6.93 \\ e^{-1.4t} &= 0.01 \\ -1.4t &= -\ln 100 \\ t &= \dfrac{\ln 100}{1.4} \end{align*}$$

      **C'est à l'instant $\dfrac{\ln 100}{1.4}\approx3.3$ secondes.** À cet instant, $e^{-1.4t}=0.01$, donc :

      $$d(t)=7\times\dfrac{\ln 100}{1.4}-5\times0.99\approx18.1$$

      **La goutte a parcouru environ ~18.1~ mètres.**

3.
   a. Une fonction constante a une dérivée nulle. Elle est solution si ~0=9.8-0.2y^2~, c'est-à-dire ~y^2=49~. **La seule constante positive est ~7~.** C'est aussi la vitesse limite du premier modèle : à ~7~ m/s, dans les deux modèles, le freinage compense la gravité.
   b. Comme $v(t)\geqslant0$, le nombre ~7+v(t)~ n'est pas nul : ~u~ est définie et dérivable sur $[0\,;+\infty[$. On dérive le quotient :

      $$\begin{align*} u'(t) &= \dfrac{-v'(t)(7+v(t))-(7-v(t))v'(t)}{(7+v(t))^2} \\ &= -\dfrac{14v'(t)}{(7+v(t))^2} \end{align*}$$

      Or, d'après l'équation du modèle :

      $$\begin{align*} v'(t) &= 0.2\left(49-v(t)^2\right) \\ &= 0.2(7-v(t))(7+v(t)) \end{align*}$$

      On remplace, puis on simplifie par ~7+v(t)~ :

      $$\begin{align*} u'(t) &= -\dfrac{14\times0.2(7-v(t))(7+v(t))}{(7+v(t))^2} \\ &= -2.8\times\dfrac{7-v(t)}{7+v(t)} \\ &= -2.8u(t) \end{align*}$$

      Les solutions de $y'=-2.8y$ sont les fonctions $t\mapsto Ce^{-2.8t}$, où ~C~ est un réel. Or $u(0)=\dfrac{7-0}{7+0}=1$, donc **$u(t)=e^{-2.8t}$**.
   c. On exprime ~v(t)~ en fonction de ~u(t)~ :

      $$\begin{align*} (7+v(t))u(t) &= 7-v(t) \\ v(t)(1+u(t)) &= 7(1-u(t)) \\ v(t) &= \dfrac{7(1-u(t))}{1+u(t)} \end{align*}$$

      La division par ~1+u(t)~ est possible, car ~u(t)>0~. Avec $u(t)=e^{-2.8t}$, on obtient :

      $$v(t)=\dfrac{7(1-e^{-2.8t})}{1+e^{-2.8t}}$$

      Vérification : cette fonction vaut ~0~ à l'instant ~0~. De plus, $u'(t)=-2.8u(t)$. En écrivant ~u~ et ~v~ pour ~u(t)~ et ~v(t)~ :

      $$\begin{align*} v' &= -\dfrac{14u'}{(1+u)^2} \\ &= \dfrac{39.2u}{(1+u)^2} \\ 9.8-0.2v^2 &= 9.8\times\dfrac{(1+u)^2-(1-u)^2}{(1+u)^2} \\ &= \dfrac{39.2u}{(1+u)^2} \end{align*}$$

      Les deux expressions sont égales, et $0\leqslant v(t)<7$ car $0<u(t)\leqslant1$. C'est bien la solution.

      Quand ~t~ tend vers $+\infty$, $e^{-2.8t}$ tend vers ~0~, donc, par opérations, **~v(t)~ tend vers ~7~**.
   d. On cherche ~t~ tel que ~v(t)=6.93~. On utilise $u(t)=\dfrac{7-v(t)}{7+v(t)}$, avec $u(t)=e^{-2.8t}$ :

      $$\begin{align*} e^{-2.8t} &= \dfrac{7-6.93}{7+6.93} \\ e^{-2.8t} &= \dfrac{0.07}{13.93} \\ e^{-2.8t} &= \dfrac{1}{199} \\ t &= \dfrac{\ln 199}{2.8} \end{align*}$$

      **C'est à l'instant $\dfrac{\ln 199}{2.8}\approx1.9$ seconde**, plus tôt que dans le premier modèle.

      ```courbe
      x: 0 ; 4
      y: 0 ; 9
      grille: 1 ; 1
      f(x) = 9.8*x   orange pointillé
      g(x) = 7*(1-e^(-1.4*x))   bleu
      h(x) = 7*(1-e^(-2.8*x))/(1+e^(-2.8*x))   vert
      asymptotes: y=7
      axes: x = t (s) ; y = v(t) (m/s)
      taille: moyenne
      description: Trois courbes parties de l'origine avec la même pente. Sans l'air, en orange pointillé, la droite sort vite du cadre. Avec l'air, le premier modèle, en bleu, et le second, en vert, se rapprochent de la droite horizontale d'ordonnée 7 ; le second s'en rapproche plus vite.
      ```

      En orange pointillé, la vitesse sans l'air ; en bleu, le premier modèle ; en vert, le second.

4.
   a. On écrit $7(1-e^{-2.8t})=7(1+e^{-2.8t})-14e^{-2.8t}$. Donc :

      $$\begin{align*} v(t) &= \dfrac{7(1+e^{-2.8t})-14e^{-2.8t}}{1+e^{-2.8t}} \\ &= 7-\dfrac{14e^{-2.8t}}{1+e^{-2.8t}} \end{align*}$$

   b. On a $w'(t)=-2.8e^{-2.8t}$. Comme $14=5\times2.8$, on a $-14e^{-2.8t}=5w'(t)$, donc **$v(t)=7+5\times\dfrac{w'(t)}{w(t)}$**.

      La fonction ~w~ est strictement positive, donc une primitive de $\dfrac{w'}{w}$ est ~ln(w)~. Il existe un réel ~K~ tel que $d(t)=7t+5\ln(1+e^{-2.8t})+K$. La condition ~d(0)=0~ donne $K=-5\ln 2$ :

      $$d(t)=7t+5\ln(1+e^{-2.8t})-5\ln 2$$

   c. À l'instant $t=\dfrac{\ln 199}{2.8}$, on a $e^{-2.8t}=\dfrac{1}{199}$, donc :

      $$d(t)=7\times\dfrac{\ln 199}{2.8}+5\ln\dfrac{200}{199}-5\ln 2\approx9.8$$

      **La goutte a parcouru environ ~9.8~ mètres.**

5. Sans l'air, oui. La goutte touche le sol quand ~4.9t^2=2000~, donc $t=\dfrac{100\sqrt{2}}{7}$, et sa vitesse est $140\sqrt{2}\approx198$ m/s au lieu de ~140~ m/s.

   **Avec l'air, non.** Dans les deux modèles, la goutte atteint ~99~ % de la vitesse limite après une dizaine ou une vingtaine de mètres. Elle tombe ensuite à une vitesse presque constante, toujours inférieure à ~7~ m/s. **La hauteur du nuage ne change presque rien à la vitesse d'arrivée.**
