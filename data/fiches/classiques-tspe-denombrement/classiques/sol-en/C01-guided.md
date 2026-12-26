We first count the cases where all the birthdays are different: this is much simpler than counting the coincidences.

1.
   a. An outcome is an **~n~-tuple** of elements of the set of ~365~ days: order matters and repetitions are allowed. There are ~365~ choices for each person. By the multiplication principle, there are **$365^n$ outcomes**. They are equally likely according to the model.
   b. We count the ~n~-tuples of **distinct** elements. There are ~365~ choices for the first person, ~364~ for the second, and so on up to person ~n~, for whom ~n-1~ days are already taken: there remain $365-(n-1)=365-n+1$ choices. So there are **$365\times364\times\ldots\times(365-n+1)$ outcomes** with all birthdays different.
   c. The complement of "at least two people have the same birthday" is "all the birthdays are different". The outcomes are equally likely, so its probability is the quotient of the two previous numbers. We deduce:

      $$p(n)=1-\dfrac{365\times364\times\ldots\times(365-n+1)}{365^n}$$

2.
   a. There are only ~365~ days. With ~366~ people or more, the birthdays cannot all be different. The event is certain: **$p(n)=1$**.
   b. The number $1-p(n)$ is the probability that the ~n~ birthdays are all different. For $2\leqslant n\leqslant364$, going from ~n~ to ~n+1~ adds the factor ~365-n~ to the numerator and the factor ~365~ to the denominator:

      $$1-p(n+1)=(1-p(n))\times\dfrac{365-n}{365}$$

      The formula is still true for ~n=1~, because $1-p(1)=1$ and $1-p(2)=\dfrac{365\times364}{365^2}=\dfrac{364}{365}$. It is true for ~n=365~, because both sides are zero.

      For ~n~ from ~1~ to ~365~, the number $1-p(n)$ is strictly positive and we multiply it by a number strictly less than ~1~: we get a strictly smaller number. So $1-p(n+1)<1-p(n)$, that is, **$p(n+1)>p(n)$**.
   c. We apply the relation of question 2) b), before increasing ~n~:

      ```python
      def seuil(s):
          n = 1
          q = 1
          while 1 - q <= s:
              q = q * (365 - n) / 365
              n = n + 1
          return n
      ```

      The program returns `23`, `41` and `57`. Since the probabilities increase, these are indeed the thresholds.
   d. **It only takes ~23~ people.** Indeed, $p(22)\approx0.476$ and $p(23)\approx0.507$. Most people guess a much larger number. With ~30~ people, we already have $p(30)\approx0.706$; with ~57~ people, $p(57)\approx0.990$.

3.
   a. A given person has a birthday different from yours with probability $\dfrac{364}{365}$. The birthdays are independent, so the ~22~ people all have a birthday different from yours with probability $\left(\dfrac{364}{365}\right)^{22}$. The required probability is:

      $$1-\left(\dfrac{364}{365}\right)^{22}\approx0.059$$

      **There are about ~6~ chances in ~100~**: this is much less than $p(23)$.
   b. With ~m~ other people, we want $1-\left(\dfrac{364}{365}\right)^m>\dfrac{1}{2}$. The function $\ln$ is strictly increasing and $\ln\left(\dfrac{364}{365}\right)$ is negative:

      $$\begin{align*} \left(\dfrac{364}{365}\right)^m<\dfrac{1}{2} &\iff m\ln\left(\dfrac{364}{365}\right)<-\ln(2) \\ &\iff m>\dfrac{\ln(2)}{\ln\left(\frac{365}{364}\right)} \end{align*}$$

      This quotient is about ~252.7~. **At least ~253~ other people are needed.**
   c. A pair is a combination of ~2~ people out of ~23~:

      $$\dbinom{23}{2}=\dfrac{23\times22}{2}=253$$

      **There are ~253~ pairs.** We naturally think of "someone has the same birthday as **me**", which makes only ~22~ comparisons. But the question is about **all** the pairs: ~253~ comparisons, as many as in question 3) b). These comparisons are not all independent: this is an explanation, not a proof.

4.
   a. The function $x\mapsto\mathrm{e}^{-x}$ is twice differentiable, and its second derivative $x\mapsto\mathrm{e}^{-x}$ is positive: it is convex. So its curve lies above all its tangents. At ~0~, it equals ~1~ and its derivative $x\mapsto-\mathrm{e}^{-x}$ equals ~-1~: the tangent has equation ~y=1-x~. **So $\mathrm{e}^{-x}\geqslant1-x$ for every real number ~x~.**
   b. We divide each of the ~n~ factors of the numerator by ~365~:

      $$1-p(n)=1\times\left(1-\dfrac{1}{365}\right)\times\ldots\times\left(1-\dfrac{n-1}{365}\right)$$

      All these factors are positive, because $n\leqslant365$. From question 4) a), each factor $1-\dfrac{k}{365}$ is less than or equal to $\mathrm{e}^{-\frac{k}{365}}$. When we multiply these inequalities between positive numbers, the exponents add up:

      $$1-p(n)\leqslant\mathrm{e}^{-\frac{1+2+\ldots+(n-1)}{365}}$$

      Now $1+2+\ldots+(n-1)=\dfrac{n(n-1)}{2}$, which gives **the required inequality**.
   c. For ~n=23~, $\dfrac{n(n-1)}{2}=253$. We calculate $\dfrac{253}{365}=0.6931506\ldots$, so $\dfrac{253}{365}>0.69315>\ln(2)$. The exponential function is strictly increasing:

      $$1-p(23)\leqslant\mathrm{e}^{-\frac{253}{365}}<\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$$

      **So $p(23)>\dfrac{1}{2}$**, by a narrow margin.

5.
   a. We replace the ~365~ days with the ~N~ codes: the reasoning of questions 1) and 4) does not change. The probability ~q~ that the ~n~ codes are all different satisfies:

      $$q\leqslant\mathrm{e}^{-\frac{n(n-1)}{2N}}$$

      If $n(n-1)>2N\ln(2)$, then $\dfrac{n(n-1)}{2N}>\ln(2)$, so $q<\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$. **The probability that at least two customers have the same code is $1-q$, greater than $\dfrac{1}{2}$.**
   b. We have $2N\ln(2)=20\,000\ln(2)\approx13\,862.9$. The product $n(n-1)$ increases with ~n~. Now $118\times117=13\,806$ and $119\times118=14\,042$. **The smallest integer is ~119~.**
   c. Here $N=10^6$ and $2N\ln(2)\approx1\,386\,294.4$. Now $1\,177\times1\,176=1\,384\,152$ and $1\,178\times1\,177=1\,386\,506$. **The smallest integer is $1\,178$.** From $1\,178$ customers, a duplicate is more likely than not, even though there are a million codes. **A ~6~-digit code chosen at random is not enough**: one must check that it has not already been used, or take much longer codes.
