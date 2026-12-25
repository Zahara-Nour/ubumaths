Each triple corresponds to a point of the circle with radius ~1~. The lines through ~A~ allow us to reach all the points of the circle, and a rational gradient gives a triple.

1.
   a. Since $c\neq0$, we can divide ~a^2+b^2=c^2~ by ~c^2~: $\left(\dfrac{a}{c}\right)^2+\left(\dfrac{b}{c}\right)^2=1$. The point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ is at distance ~1~ from ~O~: **it belongs to $\mathcal{C}$**.
   b. The triple $(3\,;4\,;5)$ gives $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$. The triple $(6\,;8\,;10)$ gives $\left(\dfrac{6}{10}\,;\dfrac{8}{10}\right)$: **it is the same point**.

2.
   a. The line ~d_t~ has gradient ~t~ and passes through $A(-1\,;0)$: its equation is **~y=t(x+1)~**.
   b. The circle $\mathcal{C}$ has equation ~x^2+y^2=1~. The point ~M~ has ~y~-coordinate ~t(x+1)~. It belongs to $\mathcal{C}$ if and only if ~x^2-1+t^2 (x+1)^2=0~. Now ~x^2-1=(x-1)(x+1)~, so we can take out the factor ~x+1~: this equation is equivalent to $(x+1)\left(x-1+t^2(x+1)\right)=0$.
   c. A product is zero if and only if one of its factors is zero. The first factor gives ~x=-1~: this is the point ~A~. The second gives ~(1+t^2)x=1-t^2~ and, since $1+t^2\neq0$, $x=\dfrac{1-t^2}{1+t^2}$. We then calculate:

      $$\begin{align*} x+1 &= \dfrac{1-t^2+1+t^2}{1+t^2}=\dfrac{2}{1+t^2} \\ y &= t(x+1)=\dfrac{2t}{1+t^2} \end{align*}$$

      Since $x+1\neq0$, this point is different from ~A~. It is the second point of intersection: **$M_t\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$**.

3.
   a. For $t=\dfrac{1}{2}$, we have $1-t^2=\dfrac{3}{4}$ and $1+t^2=\dfrac{5}{4}$:

      $$x=\dfrac{3}{4}\times\dfrac{4}{5}=\dfrac{3}{5} \text{ and } y=1\times\dfrac{4}{5}=\dfrac{4}{5}$$

      We read the triple **$(3\,;4\,;5)$**.

      For $t=\dfrac{2}{3}$, we have $1-t^2=\dfrac{5}{9}$ and $1+t^2=\dfrac{13}{9}$:

      $$x=\dfrac{5}{9}\times\dfrac{9}{13}=\dfrac{5}{13} \text{ and } y=\dfrac{4}{3}\times\dfrac{9}{13}=\dfrac{12}{13}$$

      We read the triple **$(5\,;12\,;13)$**.

      For $t=\dfrac{1}{4}$, we have $1-t^2=\dfrac{15}{16}$ and $1+t^2=\dfrac{17}{16}$:

      $$x=\dfrac{15}{16}\times\dfrac{16}{17}=\dfrac{15}{17} \text{ and } y=\dfrac{1}{2}\times\dfrac{16}{17}=\dfrac{8}{17}$$

      We read the triple **$(15\,;8\,;17)$**.

   b. We expand:

      $$\begin{align*} &(q^2-p^2)^2+(2pq)^2 \\ &= q^4-2p^2q^2+p^4+4p^2q^2 \\ &= q^4+2p^2q^2+p^4 \\ &= (q^2+p^2)^2 \end{align*}$$

      Since ~0<p<q~, the numbers ~q^2-p^2~, ~2pq~ and ~q^2+p^2~ are strictly positive integers. So **$(q^2-p^2\,;2pq\,;q^2+p^2)$ is a Pythagorean triple**.

   c. We replace ~t~ with $\dfrac{p}{q}$, then we multiply the numerator and the denominator by ~q^2~:

      $$\begin{align*} \dfrac{1-t^2}{1+t^2} &= \dfrac{1-\frac{p^2}{q^2}}{1+\frac{p^2}{q^2}}=\dfrac{q^2-p^2}{q^2+p^2} \\ \dfrac{2t}{1+t^2} &= \dfrac{\frac{2p}{q}}{1+\frac{p^2}{q^2}}=\dfrac{2pq}{q^2+p^2} \end{align*}$$

      These are indeed the coordinates of the point associated with the triple from question b).

   d. We take ~p=1~ and ~q=2~, ~3~, ~4~, and so on. The gradients $\dfrac{1}{2}$, $\dfrac{1}{3}$, $\dfrac{1}{4}$, and so on, are all different. The corresponding lines all pass through ~A~ and are distinct, so their second points of intersection with $\mathcal{C}$ are all different. Now two proportional triples give the same point: **so no two of these infinitely many triples are proportional**.

4.
   a. The integer ~p~ goes from ~1~ to ~q-1~: in Python, `range(1, q)`.

      ```python
      def triplets(n):
          liste = []
          for q in range(2, n + 1):
              for p in range(1, q):
                  a = q**2 - p**2
                  b = 2 * p * q
                  c = q**2 + p**2
                  liste.append((a, b, c))
          return liste
      ```

   b. The pairs $(p\,;q)$ are, in order, $(1\,;2)$, $(1\,;3)$, $(2\,;3)$, $(1\,;4)$, $(2\,;4)$ and $(3\,;4)$. The list contains six triples:

      $$\begin{align*} &(3\,;4\,;5),\ (8\,;6\,;10), \\ &(5\,;12\,;13),\ (15\,;8\,;17), \\ &(12\,;16\,;20),\ (7\,;24\,;25) \end{align*}$$

5.
   a. If we had ~x=-1~, the equality ~x^2+y^2=1~ would give ~y=0~, and ~M~ would be the point ~A~. So $x\neq-1$ and we can let $t=\dfrac{y}{x+1}$. Then ~y=t(x+1)~: ~M~ is on the line ~d_t~ and on $\mathcal{C}$, and it is different from ~A~. **So it is ~M_t~.** Moreover, ~y~ and ~x+1~ are rational and $x+1\neq0$: their quotient ~t~ is **rational**.
   b. We calculate, multiplying the numerator and the denominator by ~c~:

      $$t=\dfrac{\frac{b}{c}}{\frac{a}{c}+1}=\dfrac{b}{a+c}$$

      The numbers ~a~, ~b~ and ~c~ are strictly positive, so ~t>0~. Moreover ~b^2=c^2-a^2<c^2~, so ~b<c<a+c~ and ~t<1~.

   c. Let $(a\,;b\,;c)$ be a Pythagorean triple. According to questions a) and b), the point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ is the point ~M_t~, where ~t~ is rational and ~0<t<1~. We write $t=\dfrac{p}{q}$, where ~p~ and ~q~ are integers and ~0<p<q~. According to question 3) c):

      $$\dfrac{a}{c}=\dfrac{q^2-p^2}{q^2+p^2} \text{ and } \dfrac{b}{c}=\dfrac{2pq}{q^2+p^2}$$

      Let $r=\dfrac{c}{q^2+p^2}$. Then ~a=r(q^2-p^2)~, $b=r\times2pq$ and ~c=r(q^2+p^2)~: **the triple $(a\,;b\,;c)$ is proportional to the triple $(q^2-p^2\,;2pq\,;q^2+p^2)$**.

   d. For $(21\,;20\,;29)$: $t=\dfrac{20}{21+29}=\dfrac{20}{50}=\dfrac{2}{5}$. We take **~p=2~ and ~q=5~** and we find again ~25-4=21~, $2\times2\times5=20$ and ~25+4=29~.

      For $(119\,;120\,;169)$: $t=\dfrac{120}{119+169}=\dfrac{120}{288}=\dfrac{5}{12}$. We take **~p=5~ and ~q=12~** and we find again ~144-25=119~, $2\times5\times12=120$ and ~144+25=169~.
