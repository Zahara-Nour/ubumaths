We translate "the needle touches a crack" into an inequality between ~x~ and $\theta$; the probability we want becomes a quotient of two areas.

1.
   a. The midpoint of the needle is between two neighbouring cracks, a distance ~d~ apart. The sum of its distances to these two cracks is ~d~: so the smaller one is at most $\dfrac{d}{2}$. A distance is positive or zero, so **$0\leqslant x\leqslant\dfrac{d}{2}$**.

   b. The half-needle, of length $\dfrac{a}{2}$, is the hypotenuse of a right-angled triangle with one side parallel to the cracks and the other perpendicular to them. The latter is opposite the angle $\theta$, or the angle $\pi-\theta$ if $\theta$ is obtuse. Now $\sin(\pi-\theta)=\sin(\theta)$. **So its length is $\dfrac{a}{2}\sin(\theta)$ in all cases.** For $\theta=0$ or $\theta=\pi$, the needle is parallel to the cracks and the formula does give ~0~.

   c. One of the two halves of the needle goes towards the nearest crack, at distance ~x~ from the midpoint. It reaches it if, and only if, it moves forward by at least ~x~ in this direction, that is, $\dfrac{a}{2}\sin(\theta)\geqslant x$. The other crack is at distance ~d-x~, which is greater than or equal to ~x~: if the needle touches it, it also touches the nearest one. **So the needle touches a crack if, and only if, $x\leqslant\dfrac{a}{2}\sin(\theta)$.**

2.
   a. The area of the square is ~1~, so each probability is the area of a part. The points such that $w\leqslant u$ form half of the square, under a diagonal: **the probability is $\dfrac{1}{2}$**. The points such that $w\leqslant u^2$ are under a parabola:

      $$\int_0^1u^2\,du=\left[\dfrac{u^3}{3}\right]_0^1=\dfrac{1}{3}$$

      **The probability is $\dfrac{1}{3}$.**

   b. **The area of the rectangle is $\pi\times\dfrac{d}{2}=\dfrac{\pi d}{2}$.** On $[0\,;\pi]$, the sine is positive or zero. An antiderivative of $\sin$ is $-\cos$, so the area under the curve is:

      $$\begin{align*} \int_0^{\pi}\dfrac{a}{2}\sin(\theta)\,d\theta &= \left[-\dfrac{a}{2}\cos(\theta)\right]_0^{\pi} \\ &= \dfrac{a}{2}+\dfrac{a}{2}=a \end{align*}$$

      **The area under the curve is ~a~.**

   c. For the part under the curve to be entirely inside the rectangle, we need $\dfrac{a}{2}\sin(\theta)\leqslant\dfrac{d}{2}$ for every $\theta$. The maximum of $\dfrac{a}{2}\sin(\theta)$ is $\dfrac{a}{2}$, reached at $\dfrac{\pi}{2}$. **The condition $a\leqslant d$ ensures that the curve does not go over the top of the rectangle.** Here is the case ~a=d=1~:

      ```courbe
      x: 0 ; 1.15*pi
      y: 0 ; 0.6
      grille: pi/4 ; 0.1
      f(x) = 0.5*sin(x) sur [0 ; pi]   bleu
      g(x) = 0.5 sur [0 ; pi]   orange pointillé
      aire: f ; 0 ; pi
      axes: x = θ ; y = x
      taille: moyenne
      description: In the case where a = d = 1, the curve of half the sine between 0 and π, in blue, starts at 0, rises to 0.5 at π/2, then falls back to 0. The area under the curve is shaded. The top of the rectangle, at height 0.5, is in dashed orange: the curve touches it without going over it.
      ```

   d. We divide the two areas:

      $$p=\dfrac{a}{\dfrac{\pi d}{2}}=\dfrac{2a}{\pi d}$$

      When ~a=d~, **$p=\dfrac{2}{\pi}\approx0.6366$**.

3.
   a. We number the small wires from ~1~ to ~k~, and let $C_i$ be the number of contacts of wire number ~i~. Except in a case of probability ~0~, the number of contacts of the whole wire is $C_1+C_2+\ldots+C_k$. By linearity of expectation:

      $$E(C_1+\ldots+C_k)=E(C_1)+\ldots+E(C_k)=km$$

      **The mean number of contacts is ~km~.** The small wires are attached, so they do not behave independently, but **linearity of expectation does not need independence**.

   b. The centre of the circle is between two neighbouring cracks, and the radius is $\dfrac{d}{2}$. If the centre is closer to one crack, its distance to it is strictly less than $\dfrac{d}{2}$: the circle cuts it at two points. The other crack is at a distance strictly greater than $\dfrac{d}{2}$: the circle does not touch it. If the centre is in the middle, both cracks are tangent to the circle: again, this makes two points. **The circle always has exactly two contacts.**

      So its mean number of contacts is ~2~. Its length is $\pi d$, so $N(\pi d)=c\pi d=2$, and **$c=\dfrac{2}{\pi d}$**.

   c. Except in a case of probability ~0~, the needle has ~1~ contact, with probability ~p~, or none, with probability ~1-p~. So its mean number of contacts is $1\times p+0\times(1-p)=p$. Since its length is ~a~:

      $$p=N(a)=\dfrac{2}{\pi d}\times a=\dfrac{2a}{\pi d}$$

      **We find the result of question 2) d) again, without any integral.**

4.
   a. The throws are independent with the same distribution, and each one gives a contact with probability $p=\dfrac{2}{\pi}$. By the law of large numbers, the probability that $F_n$ is further from ~p~ than a fixed distance tends to ~0~. Now $\pi=\dfrac{2}{p}$. **When ~n~ is large, $F_n$ is probably close to ~p~, so $\dfrac{2}{F_n}$ is probably close to $\pi$.**

   b. We have $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, so $p(1-p)\leqslant\dfrac{1}{4}$.

      $F_n$ is the mean of a sample of variables with expected value ~p~ and variance ~p(1-p)~. The concentration inequality, with $\delta=0.01$, gives:

      $$\begin{align*} P(|F_n-p|\geqslant0.01) &\leqslant \dfrac{p(1-p)}{n\times0.01^2} \\ &\leqslant \dfrac{1}{4n\times0.0001}=\dfrac{2500}{n} \end{align*}$$

      It is enough to have $\dfrac{2500}{n}\leqslant0.05$, that is, $n\geqslant\dfrac{2500}{0.05}=50000$. **~50000~ throws are enough.**

   c. We have $\dfrac{2}{\pi}-0.01<F_n<\dfrac{2}{\pi}+0.01$, and these numbers are strictly positive. The reciprocal function is decreasing on $]0\,;+\infty[$, so:

      $$\dfrac{2}{\dfrac{2}{\pi}+0.01}<\dfrac{2}{F_n}<\dfrac{2}{\dfrac{2}{\pi}-0.01}$$

      **So $\dfrac{2}{F_n}$ is between ~3.093~ and ~3.192~, approximately.** Even with ~50000~ throws, we cannot guarantee the first decimal place of $\pi$: this method is very slow.

5.
   a. The needle touches a crack when $x\leqslant\dfrac{1}{2}\sin(\theta)$:

      ```python
      from math import pi, sin
      from random import random
      
      def frequency(n):
          contacts = 0
          for i in range(n):
              x = random() / 2
              theta = pi * random()
              if x <= sin(theta) / 2:
                  contacts = contacts + 1
          return contacts / n
      ```

   b. The results change with every run. For example, if we first write `from random import seed`, then `seed(5)`, the two calls return ~0.6376~ and ~0.63422~. **We get $\dfrac{2}{0.6376}\approx3.137$ and $\dfrac{2}{0.63422}\approx3.153$.**

   c. No: to choose the angle $\theta$ at random between ~0~ and $\pi$, **the program already uses the value of $\pi$**. It checks the formula of question 2) d), but it does not discover $\pi$. With real needles, on the other hand, we do not need to know $\pi$ to throw them.

6.
   a. Here $p=\dfrac{2}{\pi}\times\dfrac{5}{6}=\dfrac{5}{3\pi}$, so $\pi=\dfrac{5}{3p}$. We replace ~p~ with the frequency $\dfrac{S}{n}$: **we estimate $\pi$ by $\dfrac{5}{3}\times\dfrac{n}{S}$**. With Lazzarini's numbers:

      $$\begin{align*} \dfrac{5}{3}\times\dfrac{3408}{1808} &= \dfrac{5}{3}\times\dfrac{16\times213}{16\times113} \\ &= \dfrac{5\times71}{113} \\ &= \dfrac{355}{113}\approx3.1415929 \end{align*}$$

      Now $\pi\approx3.1415927$: **the first six decimal places are correct.**

   b. $\dfrac{5}{3}\times\dfrac{3408}{1807}\approx3.1433$ and $\dfrac{5}{3}\times\dfrac{3408}{1809}\approx3.1399$. Both estimates are more than ~0.001~ away from $\pi$.

      The estimate decreases as ~S~ increases. So with fewer than ~1807~ contacts, it is even larger than ~3.1433~; with more than ~1809~ contacts, it is even smaller than ~3.1399~. **Only one value of ~S~ gives $\pi$ to within ~0.001~: ~1808~.**

   c. The ~3408~ throws are identical and independent, and ~S~ counts the contacts, so **~S~ follows the distribution $\mathcal{B}\left(3408\,;\dfrac{5}{3\pi}\right)$**.

      There was only about a ~1.4~% chance of getting exactly ~1808~ contacts, and a single contact more or fewer would have spoilt everything. Moreover, the fraction $\dfrac{355}{113}$ had long been known as an excellent approximation of $\pi$, and the estimate can only be equal to it if $S=\dfrac{113}{213}n$. Now $3408=16\times213$: this number of throws, strange at first sight, is precisely a multiple of ~213~.

      **The announcement is very suspicious**: the number of throws was probably chosen so as to land on $\dfrac{355}{113}$, or else the experiment was stopped at the right moment. The calculation does not prove it, but such a precise result with so few throws is not credible.
