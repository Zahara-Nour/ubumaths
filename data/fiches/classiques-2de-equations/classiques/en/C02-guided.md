The Rhind papyrus is an Egyptian text from around 1550 BC, copied by the scribe Ahmes. Its problem 24 looks for a quantity which, added to its seventh, gives ~19~.

The papyrus does not write an equation. A convenient number is tried, then the result is corrected: this is the **method of false position**.

1. The method of the papyrus.
   a. Try ~7~. Work out the sum of ~7~ and its seventh. By what number must this result be multiplied to get ~19~?
   b. Multiply the trial number ~7~ by this same number. Check that the quantity obtained answers the problem.
   c. Problem 26 looks for a quantity which, added to its quarter, gives ~15~. Solve it in the same way, with the trial number ~4~.
2. With an equation. Let ~x~ be the quantity to be found in problem 24, where ~x~ is a real number.
   a. Write the problem as an equation.
   b. Solve this equation and compare with question 1) b).
3. Why it works. The equations of the two problems can be written $ax=c$, with ~a~ non-zero.
   a. Give the values of ~a~ and ~c~ for problem 24, then for problem 26.
   b. Try a non-zero number ~t~. What result do we get? By what number must it be multiplied to get ~c~?
   c. Show that the method always gives the solution of the equation, whatever the trial number ~t~.
4. Where the method fails.
   a. Apply the method to the equation $x+\dfrac{x}{7}+3=19$, with the trial number ~7~. What number do we get? Is it the solution? Solve the equation.
   b. We look for a number ~x>0~ such that ~x^2=100~. What number does the method give with the trial number ~5~? Is it the solution?
   c. Why does the proof in question 3) not apply to these two equations?
5. The method of two trials. It solves the equations $ax+b=c$, with ~a~ non-zero. We make two different trials $x_1$ and $x_2$. Their gaps are written $E_1=ax_1+b-c$ and $E_2=ax_2+b-c$. The solution is then:

   $$\dfrac{x_1E_2-x_2E_1}{E_2-E_1}$$

   a. Go back to the equation $x+\dfrac{x}{7}+3=19$. Work out the gaps of the trials $x_1=7$ and $x_2=21$, then use the formula.
   b. Back to the general case. Show that $E_2-E_1=a(x_2-x_1)$. Why is this number not zero?
   c. Show that $x_1E_2-x_2E_1=(x_1-x_2)(b-c)$.
   d. Deduce that the formula does give the solution of the equation $ax+b=c$.
6. We want to solve ~5x-8=2x+31~ with two trials. The function `ecart(x)` works out the difference between the two sides (the gap). The function `double_essai(x1, x2)` must return the solution.

   ```python
   def ecart(x):
       return 5 * x - 8 - (2 * x + 31)

   def double_essai(x1, x2):
       E1 = ecart(x1)
       E2 = ......
       return ......
   ```

   a. Expand and simplify the gap. Explain why the method of two trials applies.
   b. Fill in the dots.
   c. Work out by hand what `double_essai(10, 20)` returns. Check that it is the solution.
   d. What happens if we run `double_essai(10, 10)`?
