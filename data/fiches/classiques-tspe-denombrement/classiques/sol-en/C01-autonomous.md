We first count the cases where all the birthdays are different: this is much simpler than counting the coincidences.

1. We number the people from ~1~ to ~n~. An outcome is the ~n~-tuple of their birthdays: ~365~ choices for each, so $365^n$ outcomes by the multiplication principle, equally likely according to the model.

   The complement is "all the birthdays are different". It is made up of the ~n~-tuples of **distinct** elements: ~365~ choices for the first person, ~364~ for the second, …, ~365-n+1~ for the last. So, for $2\leqslant n\leqslant365$:

   $$p(n)=1-\dfrac{365\times364\times\ldots\times(365-n+1)}{365^n}$$

   For $n\geqslant366$, there are more people than days: the birthdays cannot all be different, so **$p(n)=1$**.

   We have $p(1)=0$. When someone joins a group of ~n~ people whose birthdays are all different, there are ~365-n~ free days left. So, for ~n~ from ~1~ to ~365~:

   $$1-p(n+1)=(1-p(n))\times\dfrac{365-n}{365}$$

   The number $1-p(n)$ is strictly positive, and we multiply it by a number strictly less than ~1~. So $1-p(n+1)<1-p(n)$: **$p(n)$ strictly increases as ~n~ goes from ~1~ to ~366~**.

2. The variable `q` contains $1-p(n)$, which we calculate step by step with the previous relation:

   ```python
   def seuil(s):
       n = 1
       q = 1
       while 1 - q <= s:
           q = q * (365 - n) / 365
           n = n + 1
       return n
   ```

   The calls `seuil(0.5)`, `seuil(0.9)` and `seuil(0.99)` return `23`, `41` and `57`. **It only takes ~23~ people** to exceed a one in two chance: $p(22)\approx0.476$ and $p(23)\approx0.507$. Most people guess a much larger number.

3. A given person has a birthday different from yours with probability $\dfrac{364}{365}$. The birthdays are independent. With ~22~ other people, the required probability is therefore:

   $$1-\left(\dfrac{364}{365}\right)^{22}\approx0.059$$

   With ~m~ other people, we want $\left(\dfrac{364}{365}\right)^m<\dfrac{1}{2}$. Since $\ln\left(\dfrac{364}{365}\right)$ is negative, this is equivalent to:

   $$m>\dfrac{\ln(2)}{\ln\left(\frac{365}{364}\right)}\approx252.7$$

   **At least ~253~ other people are needed.** Now, with ~23~ people, the number of pairs is:

   $$\dbinom{23}{2}=\dfrac{23\times22}{2}=253$$

   It is the same number. We naturally think of "someone has the same birthday as **me**", which makes only ~22~ comparisons. The question asked is about **all** the pairs, which makes ~253~ comparisons. They are not all independent: this is an explanation, not a proof.

4.
   a. The function $x\mapsto\mathrm{e}^{-x}$ is convex, because its second derivative $x\mapsto\mathrm{e}^{-x}$ is positive. So its curve lies above its tangent at ~0~, with equation ~y=1-x~. **So $\mathrm{e}^{-x}\geqslant1-x$ for every real number ~x~.**

      As in question 1), the probability ~q~ that the ~n~ codes are all different is:

      $$q=1\times\left(1-\dfrac{1}{N}\right)\times\ldots\times\left(1-\dfrac{n-1}{N}\right)$$

      These factors are positive, because $n\leqslant N$, and each factor $1-\dfrac{k}{N}$ is less than or equal to $\mathrm{e}^{-\frac{k}{N}}$. We multiply these inequalities, and the exponents add up. Since $1+2+\ldots+(n-1)=\dfrac{n(n-1)}{2}$, we get:

      $$q\leqslant\mathrm{e}^{-\frac{n(n-1)}{2N}}$$

   b. If $n(n-1)>2N\ln(2)$, then $\dfrac{n(n-1)}{2N}>\ln(2)$, so $q<\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$. **The probability $1-q$ of a duplicate is then greater than $\dfrac{1}{2}$.** The product $n(n-1)$ increases with ~n~: we look for the first integer that exceeds $2N\ln(2)$.

      **~4~-digit codes.** We have $20\,000\ln(2)\approx13\,862.9$. Now $118\times117=13\,806$ and $119\times118=14\,042$: **the smallest integer is ~119~**.

      **~6~-digit codes.** We have $2\,000\,000\ln(2)\approx1\,386\,294.4$. Now $1\,177\times1\,176=1\,384\,152$ and $1\,178\times1\,177=1\,386\,506$: **the smallest integer is $1\,178$**.

      So a ~6~-digit code chosen at random is not enough to tell $1\,178$ customers apart, even though there are a million codes. One must check that the code has not already been used, or take much longer codes.
