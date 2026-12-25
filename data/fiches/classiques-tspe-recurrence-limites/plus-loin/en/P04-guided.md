Can all the numbers of a set be arranged in a list, even an endless one? In 1874, Georg Cantor proved that this is impossible for the real numbers, using nested intervals as in this exercise.

**Definition.** **Numbering** a set means finding a sequence ~(x_n)~, defined for ~n>=1~, whose terms are elements of this set and in which **each** of its elements appears at least once. For example, the sequence of even numbers, ~0~, ~2~, ~4~, ~6~…, with general term ~x_n=2n-2~, numbers the set of even natural numbers: the even number ~2k~ has position ~k+1~.

1. **The integers.** We arrange the integers in the following order: ~0~, ~1~, ~-1~, ~2~, ~-2~, ~3~, ~-3~… The first term is ~x_1=0~.
   a. What is the position of ~100~? And that of ~-100~?
   b. Express ~x_{2k}~ in terms of ~k~ for ~k>=1~, and ~x_{2k+1}~ in terms of ~k~ for ~k>=0~. Deduce that we have indeed numbered the set of integers.
2. **Fractions.** Consider all the fractions $\dfrac{p}{q}$, where ~p~ and ~q~ are integers greater than or equal to ~1~. We arrange them in increasing order of the sum ~p+q~ and, when the sum is the same, in increasing order of the numerator ~p~. The list starts like this:

   $$\dfrac{1}{1},\ \dfrac{1}{2},\ \dfrac{2}{1},\ \dfrac{1}{3},\ \dfrac{2}{2},\ \dfrac{3}{1},\ \ldots$$

   a. Write down the next four fractions in the list.
   b. Let ~s~ be an integer greater than or equal to ~2~. How many fractions in the list have a sum ~p+q~ equal to ~s~?
   c. Deduce that the fraction $\dfrac{p}{q}$, with sum ~s=p+q~, has position:

      $$\dfrac{(s-1)(s-2)}{2}+p$$

   d. What is the position of $\dfrac{3}{4}$? What is the 50th fraction in the list?
   e. Why can we deduce that the strictly positive rational numbers can be numbered?
3. **A construction for the real numbers.** We want to prove that the real numbers in the interval $[0\,;1]$ cannot be numbered. We use proof by contradiction: suppose that a sequence ~(x_n)~, defined for ~n>=1~, contains them all. We then build intervals ~I_0~, ~I_1~, ~I_2~…, each contained in the previous one. We start from $I_0=[0\,;1]$. To go from ~I_n~ to ~I_{n+1}~, we apply this rule:

   - we cut ~I_n~ into three closed intervals of the same length (two neighbouring intervals share an endpoint);
   - if the first of the three does not contain ~x_{n+1}~, we keep it: it is ~I_{n+1}~;
   - otherwise, we keep the last of the three.

   a. For practice: suppose that the list starts with ~x_1=0.5~, ~x_2=0.2~ and ~x_3=0~. Find ~I_1~, ~I_2~ and ~I_3~.
   b. We return to the general case. Justify that ~x_{n+1}~ cannot belong to both the first and the last of the three intervals. Deduce that ~x_{n+1}~ does not belong to ~I_{n+1}~.
   c. Prove by induction that ~I_n~ has length $\dfrac{1}{3^n}$ for every natural number ~n~.
4. **A forgotten real number.** For every natural number ~n~, we write $I_n=[a_n\,;b_n]$.
   a. Justify that the sequence ~(a_n)~ is increasing, that the sequence ~(b_n)~ is decreasing and that $a_n\leqslant b_n\leqslant1$. Deduce that ~(a_n)~ converges. Let $\ell$ be its limit.
   b. Fix a natural number ~n~. Prove that, for every integer ~m>=n~:

      $$a_n\leqslant a_m\leqslant b_n$$

      Deduce that $\ell$ belongs to ~I_n~.
   c. So the number $\ell$ belongs to all the intervals ~I_n~. Prove that $\ell$ is different from ~x_n~ for every integer ~n>=1~, then conclude.
5. **The irrational numbers.**
   a. Using question 2), explain how to number the rational numbers in the interval $[0\,;1]$.
   b. Suppose that a sequence ~(y_n)~, defined for ~n>=1~, numbers the irrational numbers in $[0\,;1]$. Reach a contradiction. What can we conclude?
