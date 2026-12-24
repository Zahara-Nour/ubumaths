Le théorème de Pythagore permet d'exprimer le volume avec la seule hauteur ~x~ ; on étudie ensuite cette fonction grâce à sa dérivée.

1. La hauteur est strictement positive et plus petite que le diamètre de la sphère : **~0<x<12~**. Dans le triangle ~OHA~, rectangle en ~H~, on a ~OA=6~, ~HA=r~ et $OH=\dfrac{x}{2}$. D'après le théorème de Pythagore, $r^2=36-\dfrac{x^2}{4}$. Donc :

   $$\begin{align*} V(x) &= \pi r^2x \\ &= \pi\left(36x-\dfrac{x^3}{4}\right) \end{align*}$$

2. On dérive :

   $$\begin{align*} V'(x) &= \pi\left(36-\dfrac{3x^2}{4}\right) \\ &= \dfrac{3\pi}{4}(48-x^2) \end{align*}$$

   Comme $\dfrac{3\pi}{4}>0$, $V'(x)$ a le signe de ~48-x^2~, qui s'annule sur $]0\,;12[$ pour $x=\sqrt{48}=4\sqrt{3}$, est positif avant et négatif après.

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

   Le volume est maximal pour $x=4\sqrt{3}$. Alors ~r^2=36-12=24~, donc $r=\sqrt{24}=2\sqrt{6}$, et $V(4\sqrt{3})=\pi\times24\times4\sqrt{3}=96\sqrt{3}\,\pi$.

   Le plus grand cylindre a **une hauteur de $4\sqrt{3}\approx6.93$ cm, un rayon de $2\sqrt{6}\approx4.90$ cm et un volume de $96\sqrt{3}\,\pi\approx522.4$ cm³**.

3. Le volume de la sphère est $\dfrac{4}{3}\pi\times6^3=288\pi$. Donc :

   $$\dfrac{96\sqrt{3}\,\pi}{288\pi}=\dfrac{\sqrt{3}}{3}\approx0.577$$

   Le cylindre occupe **$\dfrac{\sqrt{3}}{3}$ du volume de la sphère, soit environ ~57.7~ %**. De plus :

   $$\dfrac{2r}{x}=\dfrac{4\sqrt{6}}{4\sqrt{3}}=\sqrt{2}$$

   **Le diamètre est égal à $\sqrt{2}$ fois la hauteur.**

4. Avec un rayon ~R~, on a $r^2=R^2-\dfrac{x^2}{4}$ et $V(x)=\pi\left(R^2x-\dfrac{x^3}{4}\right)$ pour ~0<x<2R~. ~R~ est un nombre fixé, donc :

   $$\begin{align*} V'(x) &= \pi\left(R^2-\dfrac{3x^2}{4}\right) \\ &= \dfrac{3\pi}{4}\left(\dfrac{4R^2}{3}-x^2\right) \end{align*}$$

   $V'(x)$ s'annule sur $]0\,;2R[$ pour $x=\dfrac{2R}{\sqrt{3}}$, est positive avant et négative après : le volume est maximal pour cette hauteur. Alors $r^2=R^2-\dfrac{R^2}{3}=\dfrac{2R^2}{3}$. Le quotient des volumes est :

   $$\begin{align*} \dfrac{\pi r^2x}{\frac{4}{3}\pi R^3} &= \dfrac{3}{4R^3}\times\dfrac{2R^2}{3}\times\dfrac{2R}{\sqrt{3}} \\ &= \dfrac{1}{\sqrt{3}} \\ &= \dfrac{\sqrt{3}}{3} \end{align*}$$

   Pour les dimensions :

   $$\left(\dfrac{2r}{x}\right)^2=\dfrac{4r^2}{x^2}=\dfrac{8R^2}{3}\times\dfrac{3}{4R^2}=2$$

   Donc $\dfrac{2r}{x}=\sqrt{2}$. **Les deux réponses ne changent pas** : elles sont les mêmes pour toutes les sphères.
