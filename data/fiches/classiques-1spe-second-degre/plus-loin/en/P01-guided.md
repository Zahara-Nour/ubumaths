In the 16th century, the Italian mathematician Cardano looks for two numbers whose sum is ~10~ and whose product is ~40~. They would be the solutions of the equation ~x^2-10x+40=0~, whose discriminant is ~-60~: no real number works. Another Italian, Bombelli, whose *Algebra* is published in 1572, dares to calculate with a number whose square is ~-1~. Today this number is written $i$.

Sources: G. Cardano, Ars magna, 1545; R. Bombelli, L'Algebra, 1572.

**The rules of calculation (assumed)**

- There is a set of numbers, the **complex numbers**, which contains all the real numbers and a number $i$ such that $i^2=-1$.
- Every complex number can be written $a+ib$, where ~a~ and ~b~ are real numbers. When ~b=0~, it is a real number.
- We calculate as with real numbers (expanding, simplifying, factorising, using the standard identities), replacing $i^2$ by ~-1~ whenever it appears.
- As with real numbers, a product is zero only if one of its factors is zero.
- The notation $\sqrt{A}$ is still used only for real numbers ~A~ that are positive or zero.

**Three examples**

$$\begin{align*} (1+2i)+(4-i) &= 5+i \\ (3i)^2 &= 3^2\times i^2=-9 \\ (1+2i)(4-i) &= 4-i+8i-2i^2 \\ &= 4+7i+2 \\ &= 6+7i \end{align*}$$

In the last calculation, $-2i^2=-2\times(-1)=2$.

1. Write each number in the form $a+ib$, where ~a~ and ~b~ are real numbers.
   a. $(2+i)+(3-4i)$
   b. $(2+i)(3-4i)$
   c. $(1+i)^2$
   d. $(2+3i)(2-3i)$
2. Cardano's problem.
   a. Work out $\left(i\sqrt{60}\right)^2$. Which negative number has been written as a square?
   b. Check that the numbers $5+i\sqrt{15}$ and $5-i\sqrt{15}$ have sum ~10~ and product ~40~.
3. The general case. Let ~a~, ~b~ and ~c~ be three real numbers, with ~a~ not zero. Suppose that the discriminant $\Delta=b^2-4ac$ is strictly negative. Then the real number $-\Delta$ is strictly positive, so $\sqrt{-\Delta}$ exists. Recall the completed square form, which also holds when ~x~ is a complex number:

   $$ax^2+bx+c=a\left(\left(x+\dfrac{b}{2a}\right)^2-\dfrac{\Delta}{4a^2}\right)$$

   a. Work out $\left(i\sqrt{-\Delta}\right)^2$. Deduce that:

      $$\dfrac{\Delta}{4a^2}=\left(\dfrac{i\sqrt{-\Delta}}{2a}\right)^2$$

   b. Using the identity $A^2-B^2=(A-B)(A+B)$, factorise $ax^2+bx+c$. Deduce that the equation $ax^2+bx+c=0$ has two complex solutions:

      $$\dfrac{-b-i\sqrt{-\Delta}}{2a} \text{ and } \dfrac{-b+i\sqrt{-\Delta}}{2a}$$

   c. Solve the equation ~x^2-4x+13=0~ in the set of complex numbers. Check one of the solutions by replacing ~x~ by its value.
4. Bombelli's equation. Bombelli studies the equation ~x^3=15x+4~. A formula known in his time, **assumed** here, gives a solution by adding two well-chosen numbers: the cube of one is $2+11i$, and the cube of the other is $2-11i$. We write:

   $$x=\sqrt[3]{2+11i}+\sqrt[3]{2-11i}$$

   This is read “a number whose cube is $2+11i$, plus a number whose cube is $2-11i$”.
   a. Check that ~4~ is a solution of the equation. Does the formula seem to give this number?
   b. Work out $(2+i)^2$, then $(2+i)^3=(2+i)^2\times(2+i)$. Work out $(2-i)^3$ in the same way.
   c. Which number does the formula give with the two numbers found in question b)? What is surprising about this?
   d. Check that $x^3-15x-4=(x-4)(x^2+4x+1)$ for every real number ~x~. Deduce all the real solutions of Bombelli's equation.
