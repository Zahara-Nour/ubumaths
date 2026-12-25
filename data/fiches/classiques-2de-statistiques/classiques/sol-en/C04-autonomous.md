The idea: nobody's score changes, but one person changes group. If this person is below the mean of the group they leave and above the mean of the group they join, both means go up.

1. We first work out the means before the move:

   $$\begin{align*} \dfrac{12+14+16+18}{4} &= \dfrac{60}{4} = 15 \\ \dfrac{4+6+8+10}{4} &= \dfrac{28}{4} = 7 \end{align*}$$

   Then the means after the move:

   $$\begin{align*} \dfrac{14+16+18}{3} &= \dfrac{48}{3} = 16 \\ \dfrac{4+6+8+10+12}{5} &= \dfrac{40}{5} = 8 \end{align*}$$

   The medians are ~(14+16)/2=15~ and ~(6+8)/2=7~ before, then ~16~ and ~8~ after. The sum of the eight scores is always ~60+28=88~: the mean of the club is ~88/8=11~, before and after.

   | | Before | After |
   | --- | --- | --- |
   | Mean of group A | $15$ | $16$ |
   | Mean of group B | $7$ | $8$ |
   | Median of group A | $15$ | $16$ |
   | Median of group B | $7$ | $8$ |
   | Mean of the club | $11$ | $11$ |

   **Both means and both medians increase by ~1~, although no score has changed and the mean of the club is the same.** There is no contradiction: after the move, the groups have ~3~ and ~5~ members. The mean of the club is a mean weighted by these sizes:

   $$\dfrac{3\times16+5\times8}{8}=\dfrac{88}{8}=11$$

2.
   a. For ~x=14~, the means are ~46/3~, about ~15.33~, and ~42/5=8.4~: they both go up. For ~x=16~, the mean of group A is ~44/3~, about ~14.67~: it goes down.

      General case: the sum of the points of group A is ~4*15=60~. After the move, its mean is $\dfrac{60-x}{3}$.

      $$\begin{align*} \dfrac{60-x}{3} &> 15 \\ 60-x &> 45 \\ 15 &> x \end{align*}$$

      The sum of the points of group B is ~28~. After the arrival, its mean is $\dfrac{28+x}{5}$.

      $$\begin{align*} \dfrac{28+x}{5} &> 7 \\ 28+x &> 35 \\ x &> 7 \end{align*}$$

      **Both means go up if and only if ~7<x<15~.** The person who moves is below the mean of their old group and above the mean of the new one.

   b. The increases of the two means are:

      $$\begin{align*} \dfrac{60-x}{3}-15 &= \dfrac{60-x-45}{3} = \dfrac{15-x}{3} \\ \dfrac{28+x}{5}-7 &= \dfrac{28+x-35}{5} = \dfrac{x-7}{5} \end{align*}$$

      We look for when they are equal. We multiply both sides by ~15~:

      $$\begin{align*} \dfrac{15-x}{3} &= \dfrac{x-7}{5} \\ 5(15-x) &= 3(x-7) \\ 75-5x &= 3x-21 \\ 96 &= 8x \\ x &= 12 \end{align*}$$

      **This is the case for ~x=12~.** Both means then increase by ~(15-12)/3=1~: this is the move of question 1).

3. Let ~y~ be the number of points of the person who moves from group B to group A. Group A then has ~5~ members and group B has ~3~. For the mean of group A to go up, we need:

   $$\begin{align*} \dfrac{60+y}{5} &> 15 \\ 60+y &> 75 \\ y &> 15 \end{align*}$$

   For the mean of group B to go up, we need:

   $$\begin{align*} \dfrac{28-y}{3} &> 7 \\ 28-y &> 21 \\ 7 &> y \end{align*}$$

   A number cannot be both greater than ~15~ and less than ~7~. **No, this person cannot make both means go up.**

4. At stage ~1~, the sum of the survival times was $100\times10=1\,000$ years. The ~20~ patients who change stage account for ~20*5=100~ years. At stage ~2~, the sum was ~80*2=160~ years.

   $$\begin{align*} \dfrac{1\,000-100}{80} &= 11.25 \\ \dfrac{160+100}{100} &= 2.6 \end{align*}$$

   **The mean survival time goes from ~10~ to ~11.25~ years at stage ~1~, and from ~2~ to ~2.6~ years at stage ~2~.**

   But the sum of the survival times of the ~180~ patients is the same before and after:

   $$\begin{align*} 1\,000+160 &= 1\,160 \\ 900+260 &= 1\,160 \end{align*}$$

   Now $\dfrac{1\,160}{180}\approx6.44$. The mean survival time of all the patients is about ~6.44~ years, before and after. **No, no patient lives longer: the test has only changed the classification.** So when the means of two groups go up, we should ask whether the groups contain the same people.
