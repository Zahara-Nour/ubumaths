We can approximate $\sqrt{2}$ by the decimal ~1.41~, that is, by the fraction $\dfrac{141}{100}$. Is there a more accurate fraction with a smaller denominator? **Continued fractions** let us find some. They also give a proof that $\sqrt{2}$ is irrational.

**A new way of writing numbers: the continued fraction**

The **integer part** of a positive number is the greatest integer less than or equal to this number. For example, the integer part of ~2.31~ is ~2~. We start from a strictly positive number and apply the following process.

- Write the number as the sum of its integer part and a **remainder**. This remainder is at least ~0~ and strictly less than ~1~.
- If the remainder is zero, stop.
- Otherwise, work out the reciprocal of the remainder and start again with this new number.

**Example.** We start from $\dfrac{30}{13}\approx2.31$.

$$\begin{align*} \dfrac{30}{13} &= 2+\dfrac{4}{13} \\ \dfrac{13}{4} &= 3+\dfrac{1}{4} \\ 4 &= 4+0 \end{align*}$$

On each line, we start from the reciprocal of the previous remainder. The last remainder is zero: the process stops. Since $\dfrac{4}{13}$ is the reciprocal of $\dfrac{13}{4}$, we can replace $\dfrac{4}{13}$ with ~1~ divided by $3+\dfrac{1}{4}$:

$$\dfrac{30}{13}=2+\dfrac{1}{3+\dfrac{1}{4}}$$

This is the **continued fraction** of $\dfrac{30}{13}$. We write it $(2\,;3\,;4)$: these are the successive integer parts.

**The other way round.** To recover the number from $(2\,;3\,;4)$, we begin at the end. We work out $3+\dfrac{1}{4}$, then we add ~2~ to the reciprocal of the result:

$$\begin{align*} 3+\dfrac{1}{4} &= \dfrac{13}{4} \\ 2+\dfrac{4}{13} &= \dfrac{30}{13} \end{align*}$$

1. Practise, then understand.
   a. Apply the process to $\dfrac{43}{19}$ and give its continued fraction.
   b. Which number has the continued fraction $(1\,;2\,;2)$?
   c. Let $\dfrac{a}{b}$ be a fraction, where ~a~ and ~b~ are strictly positive integers. We divide ~a~ by ~b~, with a whole-number quotient ~n~ and a remainder ~r~: ~a=bn+r~, with ~0<=r<b~. Express the remainder of the process in terms of ~r~ and ~b~. If this remainder is not zero, what is the denominator of the next fraction? Compare it with ~b~.
   d. Deduce that the process stops for every fraction of strictly positive integers.
2. The process applied to $\sqrt{2}$.
   a. Justify that $1<\sqrt{2}<2$. What are the integer part and the remainder of $\sqrt{2}$?
   b. Work out $(\sqrt{2}-1)(\sqrt{2}+1)$. Deduce the reciprocal of $\sqrt{2}-1$.
   c. What are the integer part and the remainder of $1+\sqrt{2}$? What happens next? Write the beginning of the continued fraction of $\sqrt{2}$.
   d. Suppose that $\sqrt{2}$ is a rational number. Find a contradiction and conclude.
3. Cutting the fraction. We keep only the first integer of the continued fraction of $\sqrt{2}$, then the first two, then the first three, and so on. We obtain a list of fractions, which begins with $\dfrac{1}{1}$.
   a. Work out the second and the third fractions in the list.
   b. Let $\dfrac{p}{q}$ be a fraction in the list. Explain why the next one is equal to ~1~ plus the reciprocal of $1+\dfrac{p}{q}$.
   c. Show that the next one is $\dfrac{p+2q}{p+q}$. Work out the fractions in the list up to the sixth.
4. Too small or too large?
   a. Work out ~p^2-2q^2~ for the first four fractions $\dfrac{p}{q}$ in the list. What do you notice?
   b. Expand and simplify ~(p+2q)^2-2(p+q)^2~, then compare the result with ~p^2-2q^2~.
   c. Deduce the values taken by ~p^2-2q^2~ throughout the list. Explain why the fractions are alternately smaller and larger than $\sqrt{2}$.
5. Accuracy. Let $\dfrac{p}{q}$ be a fraction in the list. The **error** is the distance between $\dfrac{p}{q}$ and $\sqrt{2}$.
   a. Show that $\left(\dfrac{p}{q}-\sqrt{2}\right)\left(\dfrac{p}{q}+\sqrt{2}\right)=\dfrac{p^2-2q^2}{q^2}$.
   b. Justify that $\dfrac{p}{q}+\sqrt{2}>2$. Deduce that the error is strictly less than $\dfrac{1}{2q^2}$.
   c. What does this result guarantee for the sixth fraction? With a calculator, compare its error with that of $\dfrac{141}{100}$.
   d. A sheet of A4 paper measures ~210~ mm by ~297~ mm. Work out its length divided by its width, as a fraction in its lowest terms. What do you notice?
6. With Python. We look for the first fraction in the list for which $\dfrac{1}{2q^2}$ is strictly less than a given number, called `limit`.
   a. Complete the function.

      ```python
      def approximate(limit):
          p = 1
          q = 1
          while .........:
              new_p = .........
              new_q = .........
              p = new_p
              q = new_q
          return p, q
      ```

   b. Run `approximate(10**(-6))`. Which fraction do we obtain?
   c. Is the error of the previous fraction less than $10^{-6}$?
