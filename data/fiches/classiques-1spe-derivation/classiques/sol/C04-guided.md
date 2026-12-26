Le théorème de Pythagore permet d'exprimer le volume avec la seule hauteur ~x~ ; on étudie ensuite cette fonction grâce à sa dérivée.

1.
   a. La hauteur est strictement positive et plus petite que le diamètre de la sphère, qui mesure ~12~ cm : **~0<x<12~**.
   b. ~O~ est au milieu de la hauteur du cylindre, donc $OH=\dfrac{x}{2}$. Le triangle ~OHA~ est rectangle en ~H~, avec ~OA=6~ et ~HA=r~. D'après le théorème de Pythagore, $r^2+\left(\dfrac{x}{2}\right)^2=6^2$, donc **$r^2=36-\dfrac{x^2}{4}$**.

2. Le volume du cylindre est $\pi r^2x$, donc :

   $$\begin{align*} V(x) &= \pi\left(36-\dfrac{x^2}{4}\right)x \\ &= \pi\left(36x-\dfrac{x^3}{4}\right) \end{align*}$$

3.
   a. $V'(x)=\pi\left(36-\dfrac{3x^2}{4}\right)$.
   b. On factorise par $\dfrac{3}{4}$, avec $36=\dfrac{3}{4}\times48$ : $V'(x)=\dfrac{3\pi}{4}(48-x^2)$. Comme $\dfrac{3\pi}{4}>0$, $V'(x)$ a le signe de ~48-x^2~. Cette expression s'annule sur $]0\,;12[$ pour $x=\sqrt{48}=4\sqrt{3}$. Elle est positive avant et négative après.
   c. On obtient :

      ```variation
      variable: x
      domain: 0, 4\sqrt{3}, 12

      sign: V'(x)
        0,4\sqrt{3}: +
        4\sqrt{3}: z
        4\sqrt{3},12: -

      variation: V(x)
        0: , bottom
        4\sqrt{3}: 96\sqrt{3}\pi, top
        12: , bottom
      ```

      Le volume est maximal pour **$x=4\sqrt{3}$**.

4.
   a. Pour $x=4\sqrt{3}$, on a ~x^2=48~, donc ~r^2=36-12=24~ et $r=\sqrt{24}=2\sqrt{6}$. Le volume est :

      $$\begin{align*} V(4\sqrt{3}) &= \pi\times24\times4\sqrt{3} \\ &= 96\sqrt{3}\,\pi \end{align*}$$

      Le plus grand cylindre a une hauteur de $4\sqrt{3}\approx6.93$ cm, un rayon de $2\sqrt{6}\approx4.90$ cm et un volume d'**environ ~522.4~ cm³**.

   b. Le volume de la sphère est $\dfrac{4}{3}\pi\times6^3=288\pi$ (environ ~904.8~ cm³). Le quotient des volumes est :

      $$\dfrac{96\sqrt{3}\,\pi}{288\pi}=\dfrac{\sqrt{3}}{3}\approx0.577$$

      Le cylindre occupe **$\dfrac{\sqrt{3}}{3}$ du volume de la sphère, soit environ ~57.7~ %**.

   c. Le quotient du diamètre par la hauteur est :

      $$\dfrac{2r}{x}=\dfrac{4\sqrt{6}}{4\sqrt{3}}=\sqrt{\dfrac{6}{3}}=\sqrt{2}$$

      **Le diamètre est donc égal à $\sqrt{2}$ fois la hauteur.**

5.
   a. Le raisonnement est le même avec ~OA=R~ : $r^2=R^2-\dfrac{x^2}{4}$ et la hauteur est comprise entre ~0~ et ~2R~. Donc :

      $$\begin{align*} V(x) &= \pi r^2x \\ &= \pi\left(R^2x-\dfrac{x^3}{4}\right) \end{align*}$$

   b. ~R~ est un nombre fixé, donc :

      $$\begin{align*} V'(x) &= \pi\left(R^2-\dfrac{3x^2}{4}\right) \\ &= \dfrac{3\pi}{4}\left(\dfrac{4R^2}{3}-x^2\right) \end{align*}$$

      $V'(x)$ s'annule sur $]0\,;2R[$ pour $x=\dfrac{2R}{\sqrt{3}}$ ; elle est positive avant et négative après. Donc ~V~ est croissante, puis décroissante : le volume est maximal pour **$x=\dfrac{2R}{\sqrt{3}}$**.

   c. Pour cette hauteur, $\dfrac{x^2}{4}=\dfrac{R^2}{3}$, donc $r^2=R^2-\dfrac{R^2}{3}=\dfrac{2R^2}{3}$. Le quotient des volumes est :

      $$\begin{align*} \dfrac{\pi r^2x}{\frac{4}{3}\pi R^3} &= \dfrac{3}{4R^3}\times\dfrac{2R^2}{3}\times\dfrac{2R}{\sqrt{3}} \\ &= \dfrac{1}{\sqrt{3}} \\ &= \dfrac{\sqrt{3}}{3} \end{align*}$$

      Pour les dimensions, on calcule le carré du quotient :

      $$\left(\dfrac{2r}{x}\right)^2=\dfrac{4r^2}{x^2}=\dfrac{8R^2}{3}\times\dfrac{3}{4R^2}=2$$

      Donc $\dfrac{2r}{x}=\sqrt{2}$. **Les résultats ne changent pas** : dans toute sphère, le plus grand cylindre occupe environ ~57.7~ % du volume et son diamètre est égal à $\sqrt{2}$ fois sa hauteur.
