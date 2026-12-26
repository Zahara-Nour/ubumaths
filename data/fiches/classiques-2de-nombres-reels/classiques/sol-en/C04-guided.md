Each triangle adds ~1~ to the square of the hypotenuse: in this way we obtain all the square roots of whole numbers, one after the other.

1.
   a. The triangle $OA_1A_2$ is right-angled at $A_1$. According to Pythagoras' theorem, $OA_2^2=1^2+1^2=2$, so **$OA_2=\sqrt{2}$**. Similarly, in the triangle $OA_2A_3$ right-angled at $A_2$, $OA_3^2=2+1=3$, so **$OA_3=\sqrt{3}$**. Finally, $OA_4^2=3+1=4$, so **$OA_4=2$**.
   b. Suppose that $OA_n=\sqrt{n}$. The triangle $OA_nA_{n+1}$ is right-angled at $A_n$, with $A_nA_{n+1}=1$. According to Pythagoras' theorem:

      $$\begin{align*} OA_{n+1}^2 &= OA_n^2+A_nA_{n+1}^2 \\ &= n+1 \end{align*}$$

      A length is positive, so **$OA_{n+1}=\sqrt{n+1}$**.

      Now $OA_1=1=\sqrt{1}$. We deduce $OA_2=\sqrt{2}$, then $OA_3=\sqrt{3}$, then $OA_4=\sqrt{4}$, and so on: step by step, we reach all the integers. So **$OA_n=\sqrt{n}$ for every integer $n\geqslant1$**.

   c. The number $\sqrt{n}$ is a whole number when ~n~ is the square of a whole number. Between ~1~ and ~17~, these squares are ~1~, ~4~, ~9~ and ~16~. The whole-number lengths are **$OA_1=1$, $OA_4=2$, $OA_9=3$ and $OA_{16}=4$**.

2. We look for the greatest square which divides the number under the root sign:

   $$\begin{align*} OA_8 &= \sqrt{4\times2}=2\sqrt{2} \\ OA_{12} &= \sqrt{4\times3}=2\sqrt{3} \\ OA_{18} &= \sqrt{9\times2}=3\sqrt{2} \end{align*}$$

   So $OA_8=2\times OA_2$ and $OA_{18}=3\times OA_2$: **$OA_8$ and $OA_{18}$ are whole-number multiples of $OA_2$**. Similarly $OA_{12}=2\times OA_3$: **$OA_{12}$ is a whole-number multiple of $OA_3$**.

   There are no others: we calculate $\dfrac{OA_{12}}{OA_2}=\sqrt{6}$, $\dfrac{OA_8}{OA_3}=\sqrt{\dfrac{8}{3}}$ and $\dfrac{OA_{18}}{OA_3}=\sqrt{6}$, which are not whole numbers.

3.
   a. In the triangle $OA_nA_{n+1}$ right-angled at $A_n$, the side opposite the angle with vertex ~O~ is $[A_nA_{n+1}]$ and the adjacent side is $[OA_n]$. So:

      $$\tan(t_n)=\dfrac{A_nA_{n+1}}{OA_n}=\dfrac{1}{\sqrt{n}}$$

   b. We have $\tan(t_1)=1$, $\tan(t_2)=\dfrac{1}{\sqrt{2}}$ and $\tan(t_3)=\dfrac{1}{\sqrt{3}}$. With a calculator, **$t_1=45^\circ$, $t_2\approx35.3^\circ$ and $t_3=30^\circ$**.

4.
   a. The tangent of ~t_n~ is $\dfrac{1}{\sqrt{n}}$, and each time round the loop we add the angle of the new triangle:

      ```python
      from math import atan, degrees
      from math import sqrt

      def angle(n):
          return degrees(atan(1 / sqrt(n)))

      n = 0
      total = 0
      while total + angle(n + 1) <= 360:
          n = n + 1
          total = total + angle(n)
      print(n, total)
      ```

      At the end, `n` is **the number of triangles drawn** before the overlap and `total` is **the sum of their angles at ~O~**, in degrees.

   b. The program displays ~16~ and about ~351.2~. With one more triangle, the sum would be about ~364.8~, which is more than ~360~. **We can draw ~16~ triangles.** The last one is $OA_{16}A_{17}$, so the last segment drawn from ~O~ is $[OA_{17}]$, of length **$\sqrt{17}$**. This is precisely the square root at which Theodorus stopped: an amusing coincidence!

      ```figure
      fenetre: -4.6 ; 4.9 ; -4.4 ; 3.8
      taille: moyenne
      description: The complete spiral, made of sixteen triangles, from the point A₁ to the point A₁₇.
      ---
      O = point(0, 0, visible=faux)
      A1 = point(1, 0, visible=faux)
      A2 = point(1, 1, visible=faux)
      A3 = point(0.293, 1.707, visible=faux)
      A4 = point(-0.693, 1.876, visible=faux)
      A5 = point(-1.631, 1.53, visible=faux)
      A6 = point(-2.315, 0.801, visible=faux)
      A7 = point(-2.642, -0.145, visible=faux)
      A8 = point(-2.587, -1.143, visible=faux)
      A9 = point(-2.183, -2.058, visible=faux)
      A10 = point(-1.497, -2.785, visible=faux)
      A11 = point(-0.616, -3.259, visible=faux)
      A12 = point(0.366, -3.445, visible=faux)
      A13 = point(1.361, -3.339, visible=faux)
      A14 = point(2.287, -2.962, visible=faux)
      A15 = point(3.078, -2.35, visible=faux)
      A16 = point(3.685, -1.556, visible=faux)
      A17 = point(4.074, -0.634, visible=faux)
      segment(O, A1, couleur="bleu")
      segment(O, A2, couleur="bleu")
      segment(O, A3, couleur="bleu")
      segment(O, A4, couleur="bleu")
      segment(O, A5, couleur="bleu")
      segment(O, A6, couleur="bleu")
      segment(O, A7, couleur="bleu")
      segment(O, A8, couleur="bleu")
      segment(O, A9, couleur="bleu")
      segment(O, A10, couleur="bleu")
      segment(O, A11, couleur="bleu")
      segment(O, A12, couleur="bleu")
      segment(O, A13, couleur="bleu")
      segment(O, A14, couleur="bleu")
      segment(O, A15, couleur="bleu")
      segment(O, A16, couleur="bleu")
      segment(O, A17, couleur="bleu")
      segment(A1, A2, couleur="orange", epaisseur=2)
      segment(A2, A3, couleur="orange", epaisseur=2)
      segment(A3, A4, couleur="orange", epaisseur=2)
      segment(A4, A5, couleur="orange", epaisseur=2)
      segment(A5, A6, couleur="orange", epaisseur=2)
      segment(A6, A7, couleur="orange", epaisseur=2)
      segment(A7, A8, couleur="orange", epaisseur=2)
      segment(A8, A9, couleur="orange", epaisseur=2)
      segment(A9, A10, couleur="orange", epaisseur=2)
      segment(A10, A11, couleur="orange", epaisseur=2)
      segment(A11, A12, couleur="orange", epaisseur=2)
      segment(A12, A13, couleur="orange", epaisseur=2)
      segment(A13, A14, couleur="orange", epaisseur=2)
      segment(A14, A15, couleur="orange", epaisseur=2)
      segment(A15, A16, couleur="orange", epaisseur=2)
      segment(A16, A17, couleur="orange", epaisseur=2)
      texte(1.42, 0.16, "A₁")
      texte(-0.838, 2.27, "A₄")
      texte(-2.489, -2.346, "A₉")
      texte(4.072, -1.719, "A₁₆")
      texte(4.489, -0.699, "A₁₇")
      ```

5.
   a. We recognise the identity ~(x-y)(x+y)=x^2-y^2~:

      $$\begin{align*} &(\sqrt{n+1}-\sqrt{n})(\sqrt{n+1}+\sqrt{n}) \\ &= (n+1)-n \\ &= 1 \end{align*}$$

      The number $\sqrt{n+1}+\sqrt{n}$ is strictly positive. Dividing by this number, we obtain **the required equality**.

   b. If $n\geqslant2500$, then $\sqrt{n}\geqslant\sqrt{2500}=50$ and $\sqrt{n+1}\geqslant\sqrt{2501}>50$. So $\sqrt{n+1}+\sqrt{n}>100$. When a positive number increases, its reciprocal decreases, so:

      $$OA_{n+1}-OA_n=\dfrac{1}{\sqrt{n+1}+\sqrt{n}}<\dfrac{1}{100}$$

      This is indeed **$OA_{n+1}-OA_n<0.01$**.

6. In a right-angled triangle with hypotenuse ~4~, we want one side equal to $\sqrt{7}$. According to Pythagoras' theorem, the square of the other side is ~16-7=9~: **this other side has length ~3~**. So we draw a right angle, mark off ~3~ on one side, then cut the other side with an arc of radius ~4~. The segment obtained on this other side has length $\sqrt{7}$.

   For $\sqrt{13}$, we notice that $13=4+9=2^2+3^2$. **The hypotenuse of a right-angled triangle in which the sides of the right angle have lengths ~2~ and ~3~ has length $\sqrt{13}$.**
