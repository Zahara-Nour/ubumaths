L'idée : l'équation est nouvelle, mais l'inverse ~z~ de la solution vérifie une équation très simple.

1.
   a. La fonction ~y~ est dérivable et ne s'annule pas sur ~I~, donc son inverse ~z~ est dérivable sur ~I~. Comme $y'=y^2$ :

      $$z'=-\dfrac{y'}{y^2}=-\dfrac{y^2}{y^2}=-1$$

   b. Sur l'intervalle ~I~, ~z~ est une primitive de la fonction constante ~-1~. Il existe donc un réel ~C~ tel que ~z(t)=-t+C~ pour tout ~t~ de ~I~. Or $y=\dfrac{1}{z}$, donc **$y(t)=\dfrac{1}{C-t}$**. En particulier, ~C-t~ ne s'annule pas sur ~I~ : le réel ~C~ n'est pas dans ~I~.
   c. Soit $y(t)=\dfrac{1}{C-t}$ sur un intervalle qui ne contient pas ~C~. La fonction $t\mapsto C-t$ y est dérivable, ne s'annule pas et a pour dérivée ~-1~. Donc :

      $$y'(t)=-\dfrac{-1}{(C-t)^2}=\dfrac{1}{(C-t)^2}=y(t)^2$$

      **C'est bien une solution de $(E)$.** La fonction nulle a pour dérivée ~0~, qui est aussi son carré : **la fonction nulle est une solution**.

2.
   a. D'après la question 1), il existe un réel ~C~ tel que $f(t)=\dfrac{1}{C-t}$. La condition ~f(0)=1~ donne $\dfrac{1}{C}=1$, donc ~C=1~. Sur $]-\infty\,;1[$, le nombre ~1-t~ ne s'annule pas, et la réciproque de la question 1) c) s'applique : **$f(t)=\dfrac{1}{1-t}$**.
   b. Quand ~t~ tend vers ~1~ avec ~t<1~, ~1-t~ tend vers ~0~ en restant strictement positif. Donc :

      $$\lim\limits_{t \to 1,\ t<1} f(t)=+\infty$$

      **La droite d'équation ~t=1~ est asymptote verticale à la courbe de ~f~.**
   c. Les solutions de $y'=y$ sont les fonctions $t\mapsto Ce^t$, où ~C~ est un réel. La condition ~g(0)=1~ donne ~C=1~ : **$g(t)=e^t$**. Quand ~t~ tend vers $+\infty$, ~g(t)~ tend vers $+\infty$ : elle **dépasse tout nombre fixé d'avance**. Mais elle est définie et a une valeur finie à tout instant : **elle n'explose jamais**.

3.
   a. Pour tout $t\geqslant0$, $y'(t)=y(t)^2\geqslant0$ : **~y~ est croissante sur $[0\,;+\infty[$**. Donc, pour tout $t\geqslant0$, $y(t)\geqslant y(0)=1$. **La fonction ~y~ ne s'annule pas.**
   b. D'après la question 1), appliquée sur l'intervalle $[0\,;+\infty[$, ~z(t)=-t+C~. Or $z(0)=\dfrac{1}{y(0)}=1$, donc ~C=1~ et ~z(t)=1-t~ pour tout $t\geqslant0$. Ainsi **~z(1)=0~**.

      C'est impossible : ~z(1)~ est l'inverse du nombre ~y(1)~, et un inverse n'est jamais nul. **Aucune solution de $(E)$ définie sur $[0\,;+\infty[$ ne vaut ~1~ à l'instant ~0~.**

4.
   a. D'après la question 1), $y(t)=\dfrac{1}{C-t}$. La condition ~y(0)=A~ donne $C=\dfrac{1}{A}$. On multiplie en haut et en bas par ~A~ :

      $$y(t)=\dfrac{1}{C-t}=\dfrac{A}{1-At}$$

      Cette fonction est une solution sur $\left]-\infty\,;\dfrac{1}{A}\right[$, et ~0~ est dans cet intervalle car ~A>0~. Quand ~t~ tend vers $\dfrac{1}{A}$ par valeurs inférieures, ~1-At~ tend vers ~0~ en restant strictement positif, donc ~y(t)~ tend vers $+\infty$. **La solution explose à l'instant $\dfrac{1}{A}$.** Si on double ~A~, l'instant devient $\dfrac{1}{2A}$ : **l'explosion arrive deux fois plus tôt**.
   b. Cette fois, $\dfrac{1}{C}=-1$, donc ~C=-1~ et **$y(t)=-\dfrac{1}{1+t}$**. Pour $t\geqslant0$, on a $1+t\geqslant1$ : le dénominateur ne s'annule pas, et la fonction est bien une solution sur $[0\,;+\infty[$. Quand ~t~ tend vers $+\infty$, ~1+t~ tend vers $+\infty$, donc **~y(t)~ tend vers ~0~**. Elle existe à tout instant : **elle n'explose pas**.

      ```courbe
      x: -3 ; 4
      y: -2 ; 8
      grille: 1 ; 1
      f(x) = 1/(1-x) sur [-10 ; 1[   bleu
      g(x) = e^x   orange pointillé
      k(x) = -1/(1+x) sur [0 ; 10]   vert
      asymptotes: x=1
      axes: x = t
      taille: moyenne
      description: Trois courbes. En bleu, 1/(1 - t) monte le long de la droite verticale t = 1. En orange pointillé, l'exponentielle monte sans asymptote verticale. En vert, -1/(1 + t) part de -1 et se rapproche de 0.
      ```

      En bleu, $t\mapsto\dfrac{1}{1-t}$ ; en orange pointillé, $t\mapsto e^t$ ; en vert, $t\mapsto-\dfrac{1}{1+t}$ sur $[0\,;+\infty[$.

5.
   a. Le pas est ~1/n~. À chaque tour, on remplace ~y~ par $y+\dfrac{1}{n}\times y^2$.

      ```python
      def euler(n):
          y = 1
          for i in range(n):
              y = y + y**2 / n
          return y
      ```

   b. **Non** : le programme renvoie toujours un nombre, alors que la solution n'a pas de valeur à l'instant ~1~. Mais quand on augmente ~n~, le résultat devrait se stabiliser. Ici, il semble au contraire grandir sans limite : ~6.13~, puis ~30.4~, puis ~193~. **C'est ce qui trahit l'explosion.** Une seule exécution ne suffit pas : il faut recommencer avec un pas plus petit.

6.
   a. Sur $]-\infty\,;2027[$, la fonction $t\mapsto2027-t$ est dérivable, ne s'annule pas et a pour dérivée ~-1~. Donc ~P~ est dérivable et :

      $$\begin{align*} P'(t) &= \dfrac{200}{(2027-t)^2} \\ \dfrac{1}{200}P(t)^2 &= \dfrac{1}{200}\times\dfrac{200^2}{(2027-t)^2} \\ &= \dfrac{200}{(2027-t)^2} \end{align*}$$

      **Les deux expressions sont égales : ~P~ est solution de $y'=\dfrac{1}{200}y^2$.**
   b. On calcule par exemple $P(1960)=\dfrac{200}{67}\approx2.99$.

      | Année | Modèle | Observé |
      | --- | --- | --- |
      | $1700$ | $0.61$ | $0.6$ |
      | $1800$ | $0.88$ | $1.0$ |
      | $1900$ | $1.57$ | $1.6$ |
      | $1960$ | $2.99$ | $3.0$ |
      | $2000$ | $7.41$ | $6.1$ |
      | $2020$ | $28.57$ | $7.8$ |

      **Le modèle est bon jusqu'en 1960, l'année de l'article, puis il devient faux** : en 2020, il donne plus de trois fois la population observée. La croissance de la population a ralenti.
   c. On cherche la durée ~d~ telle que ~P(t+d)=2P(t)~, avec ~t+d<2027~ :

      $$\begin{align*} \dfrac{200}{2027-t-d} &= \dfrac{400}{2027-t} \\ 2027-t &= 2(2027-t-d) \\ 2d &= 2027-t \\ d &= \dfrac{2027-t}{2} \end{align*}$$

      Cette durée est inférieure à ~2027-t~, donc l'année ~t+d~ est bien avant 2027. À partir de 1700, on trouve $\dfrac{327}{2}=163.5$ ans ; à partir de 1960, $\dfrac{67}{2}=33.5$ ans.

      **Le temps de doublement diminue sans cesse. Pour une croissance exponentielle, il est constant** : si $y(t)=Ce^{kt}$ avec ~k>0~, la valeur double à chaque durée $\dfrac{\ln 2}{k}$, quel que soit l'instant de départ.
