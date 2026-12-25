L'idée : avec l'air, la vitesse se rapproche d'une valeur limite, celle pour laquelle le freinage compense la gravité.

1. La fonction ~v~ est une primitive de la fonction constante ~9.8~ et ~v(0)=0~, donc ~v(t)=9.8t~. De même, ~d~ est une primitive de ~v~ et ~d(0)=0~, donc ~d(t)=4.9t^2~. La goutte touche le sol quand ~4.9t^2=1000~, c'est-à-dire, comme $t\geqslant0$, à l'instant $t=\dfrac{100}{7}\approx14.3$ secondes. Sa vitesse est alors $9.8\times\dfrac{100}{7}=140$ m/s, soit **~504~ km/h**.

   C'est ~20~ fois la vitesse mesurée. **On ne peut pas négliger l'air.**

2. L'équation $y'=-1.4y+9.8$ est du type $y'=ay+b$. Sa solution constante est ~7~, car $-1.4\times7+9.8=0$. Les solutions sont donc les fonctions $t\mapsto Ce^{-1.4t}+7$, où ~C~ est un réel. La condition ~v(0)=0~ donne ~C=-7~ : **$v(t)=7(1-e^{-1.4t})$**.

   Quand ~t~ tend vers $+\infty$, ~-1.4t~ tend vers $-\infty$, donc $e^{-1.4t}$ tend vers ~0~ :

   $$\lim\limits_{t \to +\infty} v(t)=7$$

   **La vitesse limite est ~7~ m/s**, la vitesse mesurée. On cherche ensuite ~t~ tel que $v(t)=0.99\times7=6.93$ :

   $$\begin{align*} 7(1-e^{-1.4t}) &= 6.93 \\ e^{-1.4t} &= 0.01 \\ -1.4t &= -\ln 100 \\ t &= \dfrac{\ln 100}{1.4} \end{align*}$$

   **C'est à l'instant $\dfrac{\ln 100}{1.4}\approx3.3$ secondes.**

   Pour la distance, on cherche une primitive de $v(t)=7-7e^{-1.4t}$. Comme $\dfrac{7}{1.4}=5$, il existe un réel ~K~ tel que $d(t)=7t+5e^{-1.4t}+K$. La condition ~d(0)=0~ donne ~K=-5~, donc $d(t)=7t-5(1-e^{-1.4t})$. À l'instant trouvé, $e^{-1.4t}=0.01$ :

   $$d(t)=7\times\dfrac{\ln 100}{1.4}-5\times0.99\approx18.1$$

   **La goutte a alors parcouru environ ~18.1~ mètres.**

3. Comme $v(t)\geqslant0$, le nombre ~7+v(t)~ n'est pas nul : ~u~ est définie et dérivable sur $[0\,;+\infty[$. On dérive le quotient :

   $$\begin{align*} u'(t) &= \dfrac{-v'(t)(7+v(t))-(7-v(t))v'(t)}{(7+v(t))^2} \\ &= -\dfrac{14v'(t)}{(7+v(t))^2} \end{align*}$$

   Or, d'après l'équation du modèle :

   $$\begin{align*} v'(t) &= 0.2\left(49-v(t)^2\right) \\ &= 0.2(7-v(t))(7+v(t)) \end{align*}$$

   On remplace, puis on simplifie par ~7+v(t)~ :

   $$\begin{align*} u'(t) &= -\dfrac{14\times0.2(7-v(t))(7+v(t))}{(7+v(t))^2} \\ &= -2.8\times\dfrac{7-v(t)}{7+v(t)} \\ &= -2.8u(t) \end{align*}$$

   Les solutions de $y'=-2.8y$ sont les fonctions $t\mapsto Ce^{-2.8t}$, où ~C~ est un réel. Or $u(0)=\dfrac{7-0}{7+0}=1$, donc $u(t)=e^{-2.8t}$. On revient à ~v(t)~ ; comme ~u(t)>0~, le nombre ~1+u(t)~ n'est pas nul :

   $$\begin{align*} (7+v(t))u(t) &= 7-v(t) \\ v(t)(1+u(t)) &= 7(1-u(t)) \\ v(t) &= \dfrac{7(1-u(t))}{1+u(t)} \end{align*}$$

   Ainsi :

   $$v(t)=\dfrac{7(1-e^{-2.8t})}{1+e^{-2.8t}}$$

   Vérification : cette fonction vaut ~0~ à l'instant ~0~. De plus, $u'(t)=-2.8u(t)$. En écrivant ~u~ et ~v~ pour ~u(t)~ et ~v(t)~ :

   $$\begin{align*} v' &= -\dfrac{14u'}{(1+u)^2} \\ &= \dfrac{39.2u}{(1+u)^2} \\ 9.8-0.2v^2 &= 9.8\times\dfrac{(1+u)^2-(1-u)^2}{(1+u)^2} \\ &= \dfrac{39.2u}{(1+u)^2} \end{align*}$$

   Les deux expressions sont égales, et $0\leqslant v(t)<7$ car $0<u(t)\leqslant1$. C'est bien la solution.

   Quand ~t~ tend vers $+\infty$, $e^{-2.8t}$ tend vers ~0~, donc ~v(t)~ tend vers ~7~ : **la vitesse limite est encore ~7~ m/s**. On cherche ~t~ tel que ~v(t)=6.93~, en utilisant $u(t)=\dfrac{7-v(t)}{7+v(t)}$ :

   $$\begin{align*} e^{-2.8t} &= \dfrac{7-6.93}{7+6.93} \\ e^{-2.8t} &= \dfrac{0.07}{13.93} \\ e^{-2.8t} &= \dfrac{1}{199} \\ t &= \dfrac{\ln 199}{2.8} \end{align*}$$

   **C'est à l'instant $\dfrac{\ln 199}{2.8}\approx1.9$ seconde.**

   Pour la distance, on vérifie d'abord l'égalité proposée : $1-\dfrac{2X}{1+X}=\dfrac{1+X-2X}{1+X}=\dfrac{1-X}{1+X}$. Avec $X=e^{-2.8t}$ :

   $$v(t)=7-\dfrac{14e^{-2.8t}}{1+e^{-2.8t}}$$

   On pose $w(t)=1+e^{-2.8t}$. Alors $w'(t)=-2.8e^{-2.8t}$ et $-14e^{-2.8t}=5w'(t)$, donc $v(t)=7+5\times\dfrac{w'(t)}{w(t)}$. La fonction ~w~ est strictement positive, donc une primitive de $\dfrac{w'}{w}$ est ~ln(w)~. Avec ~d(0)=0~, on obtient :

   $$d(t)=7t+5\ln(1+e^{-2.8t})-5\ln 2$$

   À l'instant trouvé, $e^{-2.8t}=\dfrac{1}{199}$, donc :

   $$d(t)=7\times\dfrac{\ln 199}{2.8}+5\ln\dfrac{200}{199}-5\ln 2\approx9.8$$

   **La goutte a alors parcouru environ ~9.8~ mètres.**

4. Sans l'air, la vitesse augmente sans limite. Avec l'air, les deux modèles donnent la même vitesse limite, ~7~ m/s, celle qu'on mesure. Le second modèle l'approche plus vite.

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

   Si le nuage était deux fois plus haut, la réponse serait oui sans l'air : la goutte toucherait le sol quand ~4.9t^2=2000~, à la vitesse $140\sqrt{2}\approx198$ m/s.

   **Avec l'air, la réponse est non.** La goutte atteint ~99~ % de la vitesse limite après une dizaine ou une vingtaine de mètres. Elle tombe ensuite à une vitesse presque constante, toujours inférieure à ~7~ m/s. **La hauteur du nuage ne change presque rien à la vitesse d'arrivée.**
