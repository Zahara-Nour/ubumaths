The lines through ~A~ allow us to reach all the points of the circle with radius ~1~, and a rational gradient gives a triple.

1. The line ~d_t~ has equation ~y=t(x+1)~ and the circle $\mathcal{C}$ has equation ~x^2+y^2=1~. The point of ~d_t~ with ~x~-coordinate ~x~ belongs to $\mathcal{C}$ if and only if ~x^2-1+t^2 (x+1)^2=0~. Since ~x^2-1=(x-1)(x+1)~, this equation is equivalent to:

   $$(x+1)\left(x-1+t^2(x+1)\right)=0$$

   The solution ~x=-1~ corresponds to the point ~A~. The other factor is zero when ~(1+t^2)x=1-t^2~, that is, $x=\dfrac{1-t^2}{1+t^2}$, because $1+t^2\neq0$. We then calculate:

   $$\begin{align*} x+1 &= \dfrac{1-t^2+1+t^2}{1+t^2}=\dfrac{2}{1+t^2} \\ y &= t(x+1)=\dfrac{2t}{1+t^2} \end{align*}$$

   Since $x+1\neq0$, this point is different from ~A~. So **$M_t\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$**.

2. We replace ~t~ with $\dfrac{p}{q}$, then we multiply the numerator and the denominator by ~q^2~:

   $$\begin{align*} \dfrac{1-t^2}{1+t^2} &= \dfrac{1-\frac{p^2}{q^2}}{1+\frac{p^2}{q^2}}=\dfrac{q^2-p^2}{q^2+p^2} \\ \dfrac{2t}{1+t^2} &= \dfrac{\frac{2p}{q}}{1+\frac{p^2}{q^2}}=\dfrac{2pq}{q^2+p^2} \end{align*}$$

   Since ~M_t~ is on $\mathcal{C}$, the sum of the squares of its coordinates is ~1~. Multiplying by ~(q^2+p^2)^2~:

   $$(q^2-p^2)^2+(2pq)^2=(q^2+p^2)^2$$

   These three numbers are strictly positive integers, because ~0<p<q~. So we read the triple **$(q^2-p^2\,;2pq\,;q^2+p^2)$**.

   Let us take ~p=1~ and ~q=2~, ~3~, ~4~, and so on. The gradients are all different, so the lines, which all pass through ~A~, are distinct and the points ~M_t~ are all different. Now two proportional triples give the same point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$. **So we obtain infinitely many triples, no two of which are proportional.**

3. For each integer ~q~ from ~2~ to ~n~, the integer ~p~ goes from ~1~ to ~q-1~.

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

   `triplets(4)` returns a list of six triples:

   $$\begin{align*} &(3\,;4\,;5),\ (8\,;6\,;10), \\ &(5\,;12\,;13),\ (15\,;8\,;17), \\ &(12\,;16\,;20),\ (7\,;24\,;25) \end{align*}$$

4.
   a. We divide ~a^2+b^2=c^2~ by ~c^2~: $\left(\dfrac{a}{c}\right)^2+\left(\dfrac{b}{c}\right)^2=1$, so ~M~ is on $\mathcal{C}$. Its ~x~-coordinate is strictly positive, so ~M~ is different from ~A~. The line ~(AM)~ has gradient:

      $$t=\dfrac{\frac{b}{c}}{\frac{a}{c}+1}=\dfrac{b}{a+c}$$

      So **~M=M_t~** and ~t~ is a strictly positive **rational** number. Moreover ~b^2=c^2-a^2<c^2~, so ~b<c<a+c~ and **~t<1~**.

      We write $t=\dfrac{p}{q}$, where ~p~ and ~q~ are integers and ~0<p<q~. According to question 2):

      $$\dfrac{a}{c}=\dfrac{q^2-p^2}{q^2+p^2} \text{ and } \dfrac{b}{c}=\dfrac{2pq}{q^2+p^2}$$

      Let $r=\dfrac{c}{q^2+p^2}$. Then ~a=r(q^2-p^2)~, $b=r\times2pq$ and ~c=r(q^2+p^2)~: **the triple $(a\,;b\,;c)$ is proportional to the triple $(q^2-p^2\,;2pq\,;q^2+p^2)$**.

   b. For $(21\,;20\,;29)$: $t=\dfrac{20}{21+29}=\dfrac{20}{50}=\dfrac{2}{5}$. We take **~p=2~ and ~q=5~** and we find again ~25-4=21~, $2\times2\times5=20$ and ~25+4=29~.

      For $(119\,;120\,;169)$: $t=\dfrac{120}{119+169}=\dfrac{120}{288}=\dfrac{5}{12}$. We take **~p=5~ and ~q=12~** and we find again ~144-25=119~, $2\times5\times12=120$ and ~144+25=169~.
