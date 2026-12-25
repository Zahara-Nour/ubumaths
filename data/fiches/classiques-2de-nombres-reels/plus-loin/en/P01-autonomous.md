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

1. Apply the process to $\sqrt{2}$. You may work out the product of $\sqrt{2}-1$ and $\sqrt{2}+1$. Prove that the process stops for every fraction $\dfrac{a}{b}$, where ~a~ and ~b~ are strictly positive integers. You may compare the successive denominators. Deduce that $\sqrt{2}$ is irrational.
2. We keep only the first integer of the continued fraction of $\sqrt{2}$, then the first two, then the first three, and so on. We obtain a list of fractions, which begins with $\dfrac{1}{1}$.
   a. Prove that the fraction which follows $\dfrac{p}{q}$ in the list is $\dfrac{p+2q}{p+q}$. Work out the first six fractions.
   b. Prove that, for every fraction $\dfrac{p}{q}$ in the list, the distance between $\dfrac{p}{q}$ and $\sqrt{2}$ is strictly less than $\dfrac{1}{2q^2}$. You may study the number ~p^2-2q^2~. Is the sixth fraction more accurate than $\dfrac{141}{100}$?
3. Carry out the same study for $\sqrt{5}$: find its continued fraction, then the rule which gives the next fraction from $\dfrac{p}{q}$, and the first four fractions. Work out ~p^2-5q^2~ for the fourth one. Is it smaller or larger than $\sqrt{5}$?
4. We are given $\pi\approx3.14159265$. With a calculator, find the first four integers of the continued fraction of $\pi$, then the four fractions obtained by cutting it. Check that the fourth one gives $\pi$ with an error of less than $10^{-6}$.
