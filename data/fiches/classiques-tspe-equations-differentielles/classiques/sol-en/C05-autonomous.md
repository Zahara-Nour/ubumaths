The idea: the equation contains a square root, but the function $\sqrt{h}$ has a constant derivative.

1. The diameter of the tank is ~50~ times that of the hole, so the area of its cross-section is $50^2=2500$ times that of the hole. Let ~s~ be the area of the hole and $\delta$ a short length of time. The level goes down by about $-h'(t)\times\delta$, so the tank loses a volume of about $2500s\times(-h'(t))\times\delta$. A volume of about $s\times\sqrt{19.6h(t)}\times\delta$ leaves through the hole. These two volumes are equal. We divide by $s\times\delta$, which is not zero:

   $$-2500h'(t)=\sqrt{19.6h(t)}$$

   So **$h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$**.

2. As long as ~h(t)>0~, the function $z=\sqrt{h}$ is differentiable, as the composition of a strictly positive differentiable function with the square root function:

   $$\begin{align*} z'(t) &= \dfrac{h'(t)}{2\sqrt{h(t)}} \\ &= -\dfrac{\sqrt{19.6}\times\sqrt{h(t)}}{2500\times2\sqrt{h(t)}} \\ &= -\dfrac{\sqrt{19.6}}{5000} \end{align*}$$

   This derivative is constant, and $z(0)=\sqrt{2.5}$. As long as ~h(t)>0~:

   $$z(t)=\sqrt{2.5}-\dfrac{\sqrt{19.6}}{5000}t$$

   This number reaches ~0~, and so does the height of water, when $t=5000\dfrac{\sqrt{2.5}}{\sqrt{19.6}}$. So:

   $$\begin{align*} T &= 5000\sqrt{\dfrac{2.5}{19.6}} \\ &= 5000\sqrt{\dfrac{25}{196}} \\ &= 5000\times\dfrac{5}{14} \\ &= \dfrac{12\,500}{7} \end{align*}$$

   **The tank is empty at time $T=\dfrac{12\,500}{7}\approx1786$ seconds, that is about ~29~ minutes and ~46~ seconds.**

   Moreover, $\dfrac{\sqrt{19.6}}{5000}=\dfrac{\sqrt{2.5}}{T}$, so $z(t)=\sqrt{2.5}\left(1-\dfrac{t}{T}\right)$. Since $h(t)=z(t)^2$, we obtain, for every ~t~ in $[0\,;T]$:

   $$h(t)=2.5\left(1-\dfrac{t}{T}\right)^2$$

   Check: this function is equal to ~2.5~ at time ~0~. Moreover, $\dfrac{5}{T}=\dfrac{7}{2500}$ and $1-\dfrac{t}{T}\geqslant0$ on $[0\,;T]$, so:

   $$\begin{align*} h'(t) &= -\dfrac{5}{T}\left(1-\dfrac{t}{T}\right) \\ &= -\dfrac{7}{2500}\left(1-\dfrac{t}{T}\right) \\ \sqrt{19.6h(t)} &= \sqrt{49}\left(1-\dfrac{t}{T}\right) \\ &= 7\left(1-\dfrac{t}{T}\right) \end{align*}$$

   We do have $h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$.

3. We look for ~t~ in $[0\,;T]$ such that $h(t)=1.25$. Since $1-\dfrac{t}{T}\geqslant0$:

   $$\begin{align*} 2.5\left(1-\dfrac{t}{T}\right)^2 &= 1.25 \\ \left(1-\dfrac{t}{T}\right)^2 &= \dfrac{1}{2} \\ 1-\dfrac{t}{T} &= \dfrac{1}{\sqrt{2}} \\ t &= T\left(1-\dfrac{1}{\sqrt{2}}\right) \end{align*}$$

   **Half of the height has been lost at time $T\left(1-\dfrac{1}{\sqrt{2}}\right)\approx523$ seconds**, less than a third of ~T~.

   At the start, the water leaves at the velocity $\sqrt{19.6\times2.5}=7$ m/s, and the level goes down at the rate $\dfrac{7}{2500}$ m/s. If this did not change, the tank would be empty at time:

   $$2.5\times\dfrac{2500}{7}=\dfrac{6250}{7}\approx893$$

   This is exactly $\dfrac{T}{2}$: **the tank would empty twice as fast**. In reality, the lower the water gets, the more slowly it leaves. So the second half of the water takes much longer to leave than the first.

   ```courbe
   x: 0 ; 1800
   y: 0 ; 2.75
   grille: 300 ; 0.5
   f(x) = 2.5*(1-7*x/12500)^2   bleu
   g(x) = 2.5-7*x/2500   orange pointillé
   points: A(523 ; 1.25)
   axes: x = t (s) ; y = height (m)
   taille: moyenne
   description: The height of water, in blue, starts from 2.5 and goes down more and more slowly to 0, reached at about 1786 seconds. The point A marks half of the height, at about 523 seconds. The line, in dotted orange, has the same gradient at the start and reaches 0 at about 893 seconds.
   ```

   In blue, the height of water; in dotted orange, what it would be if the water always left at its starting velocity. The point ~A~ marks half of the height.

4. Let ~w~ be the constant rate at which the level goes down and ~s~ the area of the hole. During a short length of time $\delta$, the tank loses a volume of about $\pi r^2\times w\times\delta$, and a volume of about $s\times\sqrt{19.6h}\times\delta$ leaves through the hole. So $\pi r^2 w=s\sqrt{19.6h}$. We isolate $\sqrt{h}$, then square:

   $$\begin{align*} \sqrt{h} &= \dfrac{\pi w}{s\sqrt{19.6}}\times r^2 \\ h &= \dfrac{\pi^2 w^2}{19.6s^2}\times r^4 \end{align*}$$

   The numbers ~w~ and ~s~ are constant: **~h~ is proportional to ~r^4~**. Let ~K~ be the coefficient: ~h=Kr^4~.

   We substitute: $0.4=K\times0.2^4=0.0016K$, so $K=\dfrac{0.4}{0.0016}=250$ and ~h=250r^4~. Halfway up, ~h=0.2~ and ~r>0~:

   $$\begin{align*} 250r^4 &= 0.2 \\ r^4 &= 0.0008 \\ r^2 &= \sqrt{0.0008} \\ r &= \sqrt{\sqrt{0.0008}}\approx0.168 \end{align*}$$

   **Halfway up, the radius is about ~0.168~ metres**, that is ~16.8~ centimetres.

   ```courbe
   x: -0.25 ; 0.25
   y: 0 ; 0.5
   grille: 0.1 ; 0.1
   f(x) = 250*x^4   bleu
   points: A(0.2 ; 0.4), B(0.168 ; 0.2)
   axes: x = r (m) ; y = h (m)
   taille: moyenne
   description: The profile of the water clock, seen from the front: a bowl with a very flat base and very steep sides. The point A is 0.4 m high and 0.2 m from the axis, the point B is 0.2 m high and about 0.168 m from the axis.
   ```

   The profile of the water clock, seen from the front, with its axis in the middle: ~A~ is at the rim, ~B~ is halfway up.

   Ten centimetres per hour is ~0.1~ metres in ~3600~ seconds, so $w=\dfrac{1}{36\,000}$ m/s. We use ~r=0.2~ and ~h=0.4~, with $\sqrt{19.6\times0.4}=\sqrt{7.84}=2.8$:

   $$\begin{align*} s &= \dfrac{\pi r^2 w}{\sqrt{19.6h}} \\ &= \dfrac{\pi\times0.04}{36\,000\times2.8} \\ &\approx 1.25\times10^{-6} \end{align*}$$

   Since ~1~ m² is equal to $10^6$ mm², **the area of the hole is about ~1.25~ mm²**. The level goes from ~40~ centimetres to ~0~ in ~4~ hours, with evenly spaced marks.
