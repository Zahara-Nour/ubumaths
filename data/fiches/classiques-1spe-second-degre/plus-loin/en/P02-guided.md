In 1545, Cardano publishes a formula that gives a solution of certain cubic equations. The idea is to reduce the problem to a quadratic equation. Here we find this formula again, then discover its limitation.

Source: G. Cardano, Ars magna, 1545.

**Tool 1: the cube root (assumed)**

- For every real number ~A~, there is exactly one real number whose cube is ~A~. It is called the **cube root** of ~A~ and is written $\sqrt[3]{A}$. So $\left(\sqrt[3]{A}\right)^3=A$ and, if $B^3=A$, then $B=\sqrt[3]{A}$.
- Unlike the square root, it also exists for a negative number. For example, $\sqrt[3]{8}=2$ because ~2^3=8~, and $\sqrt[3]{-27}=-3$ because ~(-3)^3=-27~. Your calculator has a key or a menu for the cube root.
- For all real numbers ~A~ and ~B~, $\sqrt[3]{A}\times\sqrt[3]{B}=\sqrt[3]{AB}$. For example, $\sqrt[3]{2}\times\sqrt[3]{4}=\sqrt[3]{8}=2$. However, there is no rule of this kind for a sum.

**Tool 2: sum and product (reminder)**

If two real numbers have sum ~S~ and product ~R~, they are the solutions of the equation ~X^2-SX+R=0~. Conversely, if this equation has two real solutions, their sum is ~S~ and their product is ~R~.

1. The starting idea. Let ~u~ and ~v~ be two real numbers.
   a. By writing $(u+v)^3=(u+v)^2\times(u+v)$, check that:

      $$(u+v)^3=u^3+v^3+3uv(u+v)$$

   b. Let ~p~ and ~q~ be two real numbers. Suppose that ~3uv=-p~ and ~u^3+v^3=-q~. Prove that the number ~x=u+v~ is a solution of the equation ~x^3+px+q=0~.
2. A first example: ~x^3+6x-20=0~.
   a. Give ~p~ and ~q~. Which values of ~uv~ and ~u^3+v^3~ are we looking for? Deduce the value of ~u^3*v^3~.
   b. Deduce that ~u^3~ and ~v^3~ are the solutions of the equation ~X^2-20X-8=0~, then solve this equation.
   c. Let $u=\sqrt[3]{10+6\sqrt{3}}$ and $v=\sqrt[3]{10-6\sqrt{3}}$. Work out ~u^3+v^3~, then ~uv~ using the product rule. Deduce that the following number is a solution of the equation ~x^3+6x-20=0~:

      $$x=\sqrt[3]{10+6\sqrt{3}}+\sqrt[3]{10-6\sqrt{3}}$$

3. A simpler form.
   a. Work out $\left(1+\sqrt{3}\right)^2$, then $\left(1+\sqrt{3}\right)^3$. Work out $\left(1-\sqrt{3}\right)^3$ in the same way. Deduce a very simple form of the solution found in question 2) c).
   b. Check that $x^3+6x-20=(x-2)(x^2+2x+10)$ for every real number ~x~. Does the equation have any other real solutions?
4. A solution that is hard to guess. Consider the equation ~x^3+3x-2=0~.
   a. By following the steps of question 2), find a solution of this equation.
   b. Give an approximate value of this solution to the nearest $0.001$. Check the result with a calculator.
5. Getting rid of the square. The method does not apply directly to the equation ~x^3+3x^2+9x-13=0~, because of the term ~3x^2~. Let ~x=y-1~.
   a. Expand ~(y-1)^3~, using the equality in question 1) a) with ~u=y~ and ~v=-1~. Prove that ~y~ is a solution of the equation ~y^3+6y-20=0~.
   b. Deduce the only real solution of the equation ~x^3+3x^2+9x-13=0~, then check it.
6. The limitation of the method. Consider the equation ~x^3-15x-4=0~.
   a. Which quadratic equation should the numbers ~u^3~ and ~v^3~ satisfy? Does it have real solutions?
   b. Check that ~4~ is nevertheless a solution of the equation ~x^3-15x-4=0~. What can be concluded about the method?

To get out of this dead end, we must calculate with a number whose square is negative: this is the subject of the exercise “Bombelli et le nombre i” (Bombelli and the number i).
