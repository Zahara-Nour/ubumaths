A car goes over a speed bump, then its body moves up and down. At time ~t~, in seconds, the displacement of the body from its equilibrium position is, in centimetres:

$$y(t)=10\mathrm{e}^{-0.7t}\cos(2.4t)$$

with $t\geqslant0$. A shock absorber reduces these oscillations. After how long can they no longer be felt?

1. Between two curves.
   a. Show that $-10\mathrm{e}^{-0.7t}\leqslant y(t)\leqslant10\mathrm{e}^{-0.7t}$ for every $t\geqslant0$. Deduce the limit of $y(t)$ as ~t~ tends to $+\infty$.
   b. For which values of ~t~ is $y(t)=10\mathrm{e}^{-0.7t}$? Show that they are the whole-number multiples of $T=\dfrac{5\pi}{6}$.
   c. Show that $y(t+T)=\mathrm{e}^{-0.7T}y(t)$ for every $t\geqslant0$. Calculate $\mathrm{e}^{-0.7T}$ to three decimal places. Is the function ~y~ periodic?
2. The derivative.
   a. Show that:

      $$y'(t)=-\mathrm{e}^{-0.7t}\,(7\cos(2.4t)+24\sin(2.4t))$$

   b. For every real number ~\theta~, let $N(\theta)=7\cos\theta+24\sin\theta$. Show that $N(\theta)>0$ on $\left[0\,;\dfrac{\pi}{2}\right]$, and that ~N~ is strictly decreasing on $\left[\dfrac{\pi}{2}\,;\pi\right]$. Deduce that ~N~ is zero exactly once on $[0\,;\pi]$, at a real number written $\theta_0$, and give the sign of $N(\theta)$ on $[0\,;\pi]$.
   c. Show that $\cos\theta_0=-\dfrac{24}{25}$ and $\sin\theta_0=\dfrac{7}{25}$. Give $\theta_0$ to three decimal places.
3. The variations.
   a. Compare $N(\theta+\pi)$ and $N(\theta)$. Deduce that, on $[0\,;T]$, $y'(t)$ is zero exactly twice: at $t_1=\dfrac{\theta_0}{2.4}$ and at $t_2=t_1+\dfrac{T}{2}$.
   b. Draw up the table of variations of ~y~ on $[0\,;T]$, with values rounded to two decimal places.
   c. Is the maximum reached at $t_2$ a common point of the curve of ~y~ and that of $t\mapsto10\mathrm{e}^{-0.7t}$?
4. Damping. Let $q=\mathrm{e}^{-\frac{7\pi}{24}}$.
   a. Show that $y\left(t+\dfrac{T}{2}\right)=-q\,y(t)$ for every $t\geqslant0$. Calculate ~q~ to three decimal places. What happens to the height of the oscillations from one extremum to the next?
   b. Find a time after which the displacement stays at or below ~1~ mm.
5. The total distance. Let $y_1$, $y_2$, $y_3$… be the successive values of the extrema, in order, starting with $y_1=y(t_1)$. We accept that $y_{n+1}=-q\,y_n$ for every integer $n\geqslant1$.
   a. What distance does the body travel between time ~0~ and $t_1$? Between $t_1$ and $t_2$?
   b. Show that the distance travelled between time ~0~ and the ~n~-th extremum is:

      $$10+2\left|y_1\right|\left(1+q+\ldots+q^{n-2}\right)+q^{n-1}\left|y_1\right|$$

      with $n\geqslant2$. Determine its limit, to one decimal place. Comment.
6. The law of motion. Calculate $y''(t)$, then check that $y''(t)+1.4y'(t)+6.25y(t)=0$ for every $t\geqslant0$. This is the law of a spring with friction.
