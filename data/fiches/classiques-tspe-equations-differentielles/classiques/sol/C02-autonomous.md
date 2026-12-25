L'idée : l'équation est nouvelle, mais l'inverse de la solution vérifie une équation très simple.

1. Soit ~y~ une solution qui ne s'annule pas sur ~I~. Alors $z=\dfrac{1}{y}$ est dérivable sur ~I~ et, comme $y'=y^2$ :

   $$z'=-\dfrac{y'}{y^2}=-\dfrac{y^2}{y^2}=-1$$

   Sur l'intervalle ~I~, ~z~ est donc une primitive de la fonction constante ~-1~ : il existe un réel ~C~ tel que ~z(t)=C-t~ pour tout ~t~ de ~I~. Comme $y=\dfrac{1}{z}$, on obtient $y(t)=\dfrac{1}{C-t}$, et ~C~ n'est pas dans ~I~.

   Réciproquement, sur un intervalle qui ne contient pas ~C~, la fonction $t\mapsto\dfrac{1}{C-t}$ est dérivable, ne s'annule pas et a pour dérivée :

   $$-\dfrac{-1}{(C-t)^2}=\dfrac{1}{(C-t)^2}=\left(\dfrac{1}{C-t}\right)^2$$

   **Les solutions qui ne s'annulent pas sur ~I~ sont les fonctions $t\mapsto\dfrac{1}{C-t}$, où ~C~ est un réel qui n'est pas dans ~I~.**

2. La condition ~y(0)=A~ s'écrit $\dfrac{1}{C}=A$, donc $C=\dfrac{1}{A}$. On multiplie en haut et en bas par ~A~ :

   $$y(t)=\dfrac{1}{C-t}=\dfrac{A}{1-At}$$

   L'intervalle doit contenir ~0~, mais pas $\dfrac{1}{A}$.

   **Si ~A>0~**, le plus grand intervalle possible est $\left]-\infty\,;\dfrac{1}{A}\right[$. Quand ~t~ tend vers $\dfrac{1}{A}$ par valeurs inférieures, ~1-At~ tend vers ~0~ en restant strictement positif, donc ~y(t)~ tend vers $+\infty$. **La solution explose à l'instant $\dfrac{1}{A}$** : plus la valeur de départ est grande, plus l'explosion est proche.

   **Si ~A<0~**, le plus grand intervalle possible est $\left]\dfrac{1}{A}\,;+\infty\right[$. Quand ~t~ tend vers $+\infty$, ~1-At~ tend vers $+\infty$, car ~A<0~, donc ~y(t)~ tend vers ~0~. **La solution existe à tout instant $t\geqslant0$ et n'explose pas.** Par exemple, pour ~A=-1~, on trouve $y(t)=-\dfrac{1}{1+t}$.

   Pour ~A=1~, on a $y(t)=\dfrac{1}{1-t}$ sur $]-\infty\,;1[$, et la droite d'équation ~t=1~ est asymptote verticale à sa courbe. La solution de l'équation $y'=y$ qui vaut ~1~ à l'instant ~0~ est la fonction $t\mapsto e^t$. Elle aussi tend vers $+\infty$, mais quand ~t~ tend vers $+\infty$ : **elle dépasse tout nombre fixé d'avance, sans jamais exploser**.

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

3. On suppose qu'il existe une solution ~y~ de $(E)$ sur $[0\,;+\infty[$ telle que ~y(0)=1~. Pour appliquer la question 1), il faut d'abord vérifier que ~y~ ne s'annule pas. Pour tout $t\geqslant0$, $y'(t)=y(t)^2\geqslant0$, donc ~y~ est croissante et $y(t)\geqslant y(0)=1$. Elle ne s'annule pas.

   D'après la question 1), son inverse vérifie ~z(t)=C-t~ pour tout $t\geqslant0$, et ~z(0)=1~ donne ~C=1~. Alors ~z(1)=0~. C'est impossible : ~z(1)~ est l'inverse du nombre ~y(1)~, et un inverse n'est jamais nul.

   **Aucune solution de $(E)$ définie sur $[0\,;+\infty[$ ne vaut ~1~ à l'instant ~0~.**

4. Sur $]-\infty\,;2027[$, la fonction ~P~ est dérivable et :

   $$\begin{align*} P'(t) &= \dfrac{200}{(2027-t)^2} \\ P(t)^2 &= \dfrac{40\,000}{(2027-t)^2} \end{align*}$$

   Donc $P'(t)=\dfrac{1}{200}P(t)^2$ : **~P~ est solution de $y'=\dfrac{1}{200}y^2$**.

   On compare le modèle aux observations, au centième près :

   | Année | Modèle | Observé |
   | --- | --- | --- |
   | $1700$ | $0.61$ | $0.6$ |
   | $1800$ | $0.88$ | $1.0$ |
   | $1900$ | $1.57$ | $1.6$ |
   | $1960$ | $2.99$ | $3.0$ |
   | $2000$ | $7.41$ | $6.1$ |
   | $2020$ | $28.57$ | $7.8$ |

   **Le modèle est bon jusqu'en 1960, l'année de l'article, puis il devient faux** : en 2020, il donne plus de trois fois la population observée. La croissance de la population a ralenti.

   On cherche enfin la durée ~d~ telle que ~P(t+d)=2P(t)~, avec ~t+d<2027~ :

   $$\begin{align*} \dfrac{200}{2027-t-d} &= \dfrac{400}{2027-t} \\ 2027-t &= 2(2027-t-d) \\ d &= \dfrac{2027-t}{2} \end{align*}$$

   Cette durée est inférieure à ~2027-t~, donc l'année ~t+d~ est bien avant 2027. **La population de l'année ~t~ double en $\dfrac{2027-t}{2}$ années** : $163.5$ ans à partir de 1700, mais seulement $33.5$ ans à partir de 1960.

   Le temps de doublement diminue sans cesse. **Pour une croissance exponentielle, il est constant** : si $y(t)=Ce^{kt}$ avec ~k>0~, la valeur double à chaque durée $\dfrac{\ln 2}{k}$, quel que soit l'instant de départ.
