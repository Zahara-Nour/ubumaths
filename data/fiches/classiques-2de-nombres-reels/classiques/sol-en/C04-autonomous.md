Each triangle adds ~1~ to the square of the hypotenuse: in this way we obtain all the square roots of whole numbers, one after the other.

1. We have $OA_1=1=\sqrt{1}$. Suppose that the equality $OA_n=\sqrt{n}$ is true for a certain integer ~n~. The triangle $OA_nA_{n+1}$ is right-angled at $A_n$, with $A_nA_{n+1}=1$. According to Pythagoras' theorem:

   $$\begin{align*} OA_{n+1}^2 &= OA_n^2+A_nA_{n+1}^2 \\ &= n+1 \end{align*}$$

   A length is positive, so $OA_{n+1}=\sqrt{n+1}$: the equality is still true for the next integer. It is true for ~1~, so for ~2~, so for ~3~, and so on. Step by step, we reach all the integers: **$OA_n=\sqrt{n}$ for every integer $n\geqslant1$**.

2. In the triangle $OA_nA_{n+1}$ right-angled at $A_n$, the tangent of the angle with vertex ~O~ is $\dfrac{A_nA_{n+1}}{OA_n}=\dfrac{1}{\sqrt{n}}$. We add the angles as long as their sum is not greater than ~360~ degrees:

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

   The program displays ~16~ and about ~351.2~. With one more triangle, the sum would be about ~364.8~, which is more than ~360~. **We can draw ~16~ triangles.** The last one is $OA_{16}A_{17}$, so the last segment drawn from ~O~ has length **$OA_{17}=\sqrt{17}$**. This is precisely the square root at which Theodorus stopped: an amusing coincidence!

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

3. We recognise the identity ~(x-y)(x+y)=x^2-y^2~: the product is equal to ~(n+1)-n=1~. Since $\sqrt{n+1}+\sqrt{n}$ is strictly positive, we deduce:

   $$OA_{n+1}-OA_n=\dfrac{1}{\sqrt{n+1}+\sqrt{n}}$$

   This difference is less than $0.01=\dfrac{1}{100}$ if and only if $\sqrt{n+1}+\sqrt{n}>100$. We know that $\sqrt{2500}=50$.

   If $n\geqslant2500$, then $\sqrt{n}\geqslant50$ and $\sqrt{n+1}>50$. The sum is strictly greater than ~100~: these integers are suitable.

   If $n\leqslant2499$, then $\sqrt{n}<50$ and $\sqrt{n+1}\leqslant50$. The sum is strictly less than ~100~: these integers are not suitable.

   **The required integers are all the integers $n\geqslant2500$.**

4. For $\sqrt{7}$, we notice that ~7=16-9=4^2-3^2~. **We construct a right-angled triangle with hypotenuse ~4~ in which one side of the right angle has length ~3~.** To do this, we draw a right angle, mark off ~3~ on one side, then cut the other side with an arc of radius ~4~. According to Pythagoras' theorem, the third side has length $\sqrt{16-9}=\sqrt{7}$.

   For $\sqrt{13}$, we notice that $13=4+9=2^2+3^2$. **We construct a right-angled triangle in which the sides of the right angle have lengths ~2~ and ~3~.** Its hypotenuse has length $\sqrt{4+9}=\sqrt{13}$.
