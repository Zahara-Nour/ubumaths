Only one new rule is needed: replace $i^2$ by ~-1~. Everything else is ordinary algebra.

1.
   a. We collect the terms without $i$, then the terms in $i$:

      $$(2+i)+(3-4i)=5-3i$$

   b. We expand, then replace $i^2$ by ~-1~:

      $$\begin{align*} (2+i)(3-4i) &= 6-8i+3i-4i^2 \\ &= 6-5i+4 \\ &= 10-5i \end{align*}$$

   c. Using the identity $(A+B)^2=A^2+2AB+B^2$:

      $$(1+i)^2=1+2i+i^2=2i$$

      This is the form $a+ib$ with ~a=0~ and ~b=2~.

   d. Using the identity $(A+B)(A-B)=A^2-B^2$:

      $$(2+3i)(2-3i)=4-9i^2=4+9=13$$

      This is the form $a+ib$ with ~a=13~ and ~b=0~: the product is a real number.

2.
   a. We square each factor:

      $$\left(i\sqrt{60}\right)^2=i^2\times60=-60$$

      So the negative number ~-60~, the discriminant in Cardano's problem, is the **square of a complex number**.

   b. In the sum, the terms in $i$ cancel out:

      $$\left(5+i\sqrt{15}\right)+\left(5-i\sqrt{15}\right)=10$$

      The product is of the form $(A+B)(A-B)$:

      $$\begin{align*} \left(5+i\sqrt{15}\right)\left(5-i\sqrt{15}\right) &= 5^2-\left(i\sqrt{15}\right)^2 \\ &= 25-(-15) \\ &= 40 \end{align*}$$

      **The two numbers $5+i\sqrt{15}$ and $5-i\sqrt{15}$ solve Cardano's problem.** They are not real, which is why nothing could be found among the real numbers.

3.
   a. Since $-\Delta$ is positive, the square of $\sqrt{-\Delta}$ is $-\Delta$. So:

      $$\left(i\sqrt{-\Delta}\right)^2=i^2\times(-\Delta)=-1\times(-\Delta)=\Delta$$

      We divide by $4a^2=(2a)^2$:

      $$\left(\dfrac{i\sqrt{-\Delta}}{2a}\right)^2=\dfrac{\left(i\sqrt{-\Delta}\right)^2}{(2a)^2}=\dfrac{\Delta}{4a^2}$$

   b. The completed square form becomes a difference of two squares, with $A=x+\dfrac{b}{2a}$ and $B=\dfrac{i\sqrt{-\Delta}}{2a}$:

      $$\begin{align*} ax^2+bx+c &= a\left(A^2-B^2\right) \\ &= a(A-B)(A+B) \end{align*}$$

      We replace ~A~ and ~B~:

      $$\begin{align*} A-B &= x-\dfrac{-b+i\sqrt{-\Delta}}{2a} \\ A+B &= x-\dfrac{-b-i\sqrt{-\Delta}}{2a} \end{align*}$$

      The real number ~a~ is not zero. So the product $a(A-B)(A+B)$ is zero only if $A-B=0$ or $A+B=0$. **The equation has two complex solutions:**

      $$\dfrac{-b-i\sqrt{-\Delta}}{2a} \text{ and } \dfrac{-b+i\sqrt{-\Delta}}{2a}$$

      These are the formulas of the case $\Delta>0$, with $\sqrt{\Delta}$ replaced by $i\sqrt{-\Delta}$.

   c. Here ~a=1~, ~b=-4~ and ~c=13~. The discriminant is $\Delta=(-4)^2-4\times1\times13=-36$. It is strictly negative and $\sqrt{-\Delta}=\sqrt{36}=6$. The solutions are:

      $$\begin{align*} \dfrac{4-6i}{2} &= 2-3i \\ \dfrac{4+6i}{2} &= 2+3i \end{align*}$$

      **The solutions are $2-3i$ and $2+3i$.** We check the second one. First $(2+3i)^2=4+12i+9i^2=-5+12i$, then:

      $$\begin{align*} &(2+3i)^2-4(2+3i)+13 \\ &= -5+12i-8-12i+13 \\ &= 0 \end{align*}$$

4.
   a. For ~x=4~, the left-hand side is ~4^3=64~ and the right-hand side is ~15*4+4=64~. They are equal, so **~4~ is a solution**.

      The formula, however, involves the number $i$: at first sight, it does not seem to give the number ~4~.

   b. We first work out the square, then multiply by $2+i$:

      $$\begin{align*} (2+i)^2 &= 4+4i+i^2=3+4i \\ (2+i)^3 &= (3+4i)(2+i) \\ &= 6+3i+8i+4i^2 \\ &= 2+11i \end{align*}$$

      In the same way:

      $$\begin{align*} (2-i)^2 &= 4-4i+i^2=3-4i \\ (2-i)^3 &= (3-4i)(2-i) \\ &= 6-3i-8i+4i^2 \\ &= 2-11i \end{align*}$$

   c. The cube of $2+i$ is $2+11i$, and the cube of $2-i$ is $2-11i$. So the formula gives:

      $$x=(2+i)+(2-i)=4$$

      **We find the solution ~4~ again.** The surprise is that the calculation goes through numbers that are not real, then the terms in $i$ cancel out and the result is a real number. A detour through $i$ leads to a real solution.

   d. We expand the right-hand side:

      $$\begin{align*} &(x-4)(x^2+4x+1) \\ &= x^3+4x^2+x-4x^2-16x-4 \\ &= x^3-15x-4 \end{align*}$$

      So the equation ~x^3=15x+4~ can be written $(x-4)(x^2+4x+1)=0$, that is ~x=4~ or ~x^2+4x+1=0~.

      The discriminant of ~x^2+4x+1~ is $\Delta=4^2-4\times1\times1=12$. It is strictly positive and $\sqrt{12}=2\sqrt{3}$. The two solutions are:

      $$\begin{align*} \dfrac{-4-2\sqrt{3}}{2} &= -2-\sqrt{3}\approx-3.73 \\ \dfrac{-4+2\sqrt{3}}{2} &= -2+\sqrt{3}\approx-0.27 \end{align*}$$

      **Bombelli's equation has three real solutions: $4$, $-2-\sqrt{3}$ and $-2+\sqrt{3}$.**
