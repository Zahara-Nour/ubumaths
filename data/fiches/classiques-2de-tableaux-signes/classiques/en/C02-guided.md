We look for the non-zero real numbers ~x~ such that $\dfrac{1}{x}\leqslant1$. Here is what a pupil wrote:

"I multiply by ~x~: $1\leqslant x$. The solutions are the numbers in $[1\,;+\infty[$."

The working looks right. However, the answer is wrong.

1. Testing the answer.
   a. Is the inequality $\dfrac{1}{x}\leqslant1$ true for ~x=2~? for $x=\dfrac{1}{2}$? for ~x=-1~?
   b. One of these three numbers is a counterexample: it shows that the pupil's answer is wrong. Which one? Explain.
2. Finding the mistake.
   a. We start from ~2<3~. Multiply both sides by ~5~, then by ~-5~. Each time, write a true inequality between the two results.
   b. What must we know about a number before we multiply an inequality by it?
   c. What does the pupil assume about ~x~ without saying it?
3. Two correct methods to solve $\dfrac{1}{x}\leqslant1$.
   a. First method: consider two cases. Solve the inequality when ~x>0~, then when ~x<0~.
   b. Deduce the solution set. Which numbers did the pupil forget?
   c. Second method: compare with zero. Show that, for ~x~ non-zero, $\dfrac{1}{x}-1=\dfrac{1-x}{x}$.
   d. Draw up the sign table of this quotient. Find the solution set again.
4. Another inequality: $\dfrac{2x+1}{x-3}\geqslant1$, with ~x~ different from ~3~.
   a. We multiply by ~x-3~ without thinking about its sign. What inequality do we get? Which numbers do we find?
   b. Test ~x=0~, then ~x=-5~, in the original inequality. What can we conclude?
   c. Show that, for ~x~ different from ~3~:

      $$\dfrac{2x+1}{x-3}-1=\dfrac{x+4}{x-3}$$

   d. Draw up a sign table, then give the solution set.
5. Dividing: the same trap.
   a. To solve ~x^2>3x~, we divide by ~x~ and find ~x>3~. Show that ~-1~ is a solution that has been lost.
   b. Factorise ~x^2-3x~. Solve ~x^2>3x~ with a sign table.
   c. Solve the equation ~x^2=3x~. Which solution is lost when we divide by ~x~?
   d. Why are we allowed to multiply the inequality $\dfrac{4}{x^2+1}\geqslant2$ by ~x^2+1~, without considering cases? Solve it.
6. With Python. The function `vraie(x)` tests the inequality $\dfrac{1}{x}\leqslant1$. The function `copie(x)` tests the pupil's answer. Each one returns `True` or `False`.

   ```python
   def vraie(x):
       return 1 / x <= 1

   def copie(x):
       return x >= 1

   for k in range(-30, 31):
       x = k / 10
       if x != 0:
           if vraie(x) != copie(x):
               print(x)
   ```

   a. Which numbers does the program test? Why did we write `if x != 0`?
   b. When is a number printed? Which numbers does the program print? How many are there?
   c. What does this output tell us about the pupil's mistake?
   d. For another inequality, a program of the same kind prints nothing. Does this prove that the answer tested is right?
