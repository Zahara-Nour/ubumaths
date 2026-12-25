Counting the tubs directly is difficult, because the repetitions get in the way. The idea is to encode each tub as a word using two different letters: counting these words comes down to choosing positions.

1.
   a. A triple of flavours is a ~3~-tuple of elements of a set with ~5~ elements. By the multiplication principle, there are **$5^3=125$** of them.

   b. The student's result is $\dfrac{125}{3!}=\dfrac{125}{6}\approx20.83$. **A number of tubs is an integer**, so this result is wrong.

   c. For flavours ~1~, ~2~ and ~3~, we count the permutations of three distinct flavours: **$3!=6$ triples**. For two scoops of flavour ~1~ and one of flavour ~2~, we only choose the position of flavour ~2~: **~3~ triples**. For three scoops of flavour ~1~: **only ~1~ triple**.

      Dividing by ~6~ would be right if every tub came from ~6~ triples. **This is not the case for the tubs where a flavour is repeated.**

2.
   a. The word BSBSBBS begins with a bar: no scoop of flavour ~1~. We then read one scoop of flavour ~2~, one of flavour ~3~, none of flavour ~4~, one of flavour ~5~. This is the tub **"flavours ~2~, ~3~ and ~5~"**.

      For three scoops of flavour ~4~, we go past three containers, take three scoops, then move on to the last container: **BBBSSSB**.

   b. A tub is known as soon as we know the number of scoops of each flavour. These five numbers give exactly one word: we write as many S as there are scoops of flavour ~1~, a bar, then do the same for the following flavours. This word contains ~3~ letters S and ~4~ letters B.

      Conversely, in such a word, the ~4~ bars mark out ~5~ zones, one for each flavour. The number of S in each zone gives the tub. The correspondence therefore works in both directions: there are as many tubs as words.

      Such a word has ~7~ letters. It is determined by the positions of its ~3~ letters S, that is by a combination of ~3~ positions chosen from ~7~:

      $$\dbinom{7}{3}=\dfrac{7\times6\times5}{3\times2\times1}=35$$

      **We can order ~35~ different tubs.**

   c. We separate three disjoint cases. By the addition principle, we add the three numbers: **$10+20+5=35$**. We do obtain the same result.
      - Three different flavours: a combination of ~3~ flavours chosen from ~5~, that is $\dbinom{5}{3}=10$ tubs.
      - Exactly two flavours: we choose the one that is taken twice (~5~ choices), then the other one (~4~ choices), that is ~20~ tubs.
      - Only one flavour: ~5~ tubs.

3.
   a. We write one letter S per object, so ~k~ letters S. To separate ~n~ kinds, we need ~n-1~ bars. The word therefore has ~n+k-1~ letters.

      As in question 2) b), the choices correspond exactly to these words, and each word is determined by the positions of its ~k~ letters S among the ~n+k-1~ positions. **The number of choices is $\dbinom{n+k-1}{k}$.**

   b. A domino is a choice of ~k=2~ numbers from ~n=7~ (the numbers from ~0~ to ~6~), with repetition allowed, without order. The number of dominoes is:

      $$\dbinom{8}{2}=\dfrac{8\times7}{2}=28$$

      **The set contains ~28~ dominoes.**

   c. The sweets are identical: a way of sharing them is known as soon as we know how many each child receives. These four numbers are non-negative integers whose sum is ~10~. Conversely, each solution $(x_1\,;x_2\,;x_3\,;x_4)$ describes a way of sharing. So there are as many ways of sharing as solutions.

      Each sweet "chooses" a child: we make ~k=10~ choices from ~n=4~ children, with repetition and without order. The number of ways is:

      $$\dbinom{13}{10}=\dbinom{13}{3}=\dfrac{13\times12\times11}{6}=286$$

      **There are ~286~ ways to share out the sweets.**

   d. We first give one sweet to each child: there is only one way to do this, since the sweets are identical. There remain ~6~ sweets to be shared out freely among ~4~ children. With ~n=4~ and ~k=6~:

      $$\dbinom{9}{6}=\dbinom{9}{3}=\dfrac{9\times8\times7}{6}=84$$

      **There are ~84~ ways in which each child receives at least one sweet.**

4.
   a. A result is a choice of ~k=3~ numbers from ~n=6~, with repetition allowed, without order. The number of results is:

      $$\dbinom{8}{3}=\dfrac{8\times7\times6}{6}=56$$

   b. With three colours, the sample space is the set of triples of numbers from ~1~ to ~6~: there are **$6^3=216$ of them, all equally likely**, because the dice are fair and independent. We count the favourable triples.
      - Three ~1~s: only one triple, so a probability of **$\dfrac{1}{216}$**.
      - Two ~1~s and one ~2~: the ~2~ can be on any one of the three dice, so **$\dfrac{3}{216}=\dfrac{1}{72}$**.
      - One ~1~, one ~2~ and one ~3~: $3!=6$ triples, so **$\dfrac{6}{216}=\dfrac{1}{36}$**.

   c. There are indeed ~56~ results, but **they are not equally likely**: we have just seen that "~1~, ~2~, ~3~" is six times as likely as "~1~, ~1~, ~1~". We may divide by the number of results only if they all have the same probability. Combinations with repetition count results; they do not give probabilities directly.

5.
   a. We add ~0~, ~1~ and ~2~:
      - $(1\,;1\,;3)$ gives **$(1\,;2\,;5)$**;
      - $(2\,;4\,;4)$ gives **$(2\,;5\,;6)$**;
      - $(5\,;5\,;5)$ gives **$(5\,;6\,;7)$**.

   b. For ~i~ from ~1~ to ~k-1~:

      $$\begin{align*} b_{i+1}-b_i &= (a_{i+1}+i)-(a_i+i-1) \\ &= a_{i+1}-a_i+1 \end{align*}$$

      Since $a_{i+1}\geqslant a_i$, this difference is greater than or equal to ~1~: **the numbers $b_i$ are in strictly increasing order**.

      The smallest is $b_1=a_1\geqslant1$. The largest is $b_k=a_k+k-1\leqslant n+k-1$. **So they all lie between ~1~ and ~n+k-1~.**

   c. If such a list exists, it satisfies $a_i=b_i-i+1$ for every ~i~: so there is at most one. Let us check that this formula works.

      The $b_i$ are integers and $b_{i+1}>b_i$, so $b_{i+1}\geqslant b_i+1$. Then:

      $$a_{i+1}-a_i=b_{i+1}-b_i-1\geqslant0$$

      So the $a_i$ are in increasing order. Moreover, $a_1=b_1\geqslant1$ and $a_k=b_k-k+1\leqslant n$: all the $a_i$ lie between ~1~ and ~n~.

      So there are as many choices of ~k~ objects as strictly increasing lists of ~k~ integers lying between ~1~ and ~n+k-1~. Making such a list amounts to choosing ~k~ distinct integers from ~n+k-1~, without order, since there is only one way to arrange them. **We obtain $\dbinom{n+k-1}{k}$ again.**

6.
   a. The second number is at least equal to the first, and the third at least equal to the second.

      ```python
      total = 0
      for p1 in range(1, 6):
          for p2 in range(p1, 6):
              for p3 in range(p2, 6):
                  total = total + 1
      print(total)
      ```

      The program displays **~35~**: this is the number of tubs found in question 2).

   b. A die gives a number from ~1~ to ~6~: we replace the three `6` by `7`, because `range(1, 7)` stops at ~6~. The program then displays **~56~**.
