To count the elements of a union of sets, we add up their numbers of elements. But an element that belongs to several sets is then counted several times. The **inclusion–exclusion principle** corrects these repetitions.

**Notation.** The number of elements of a finite set ~A~ is written $|A|$. For example, if $A=\{1\,;2\,;3\,;4\}$ and $B=\{3\,;4\,;5\}$, then $|A|=4$, $|B|=3$, $|A\cap B|=2$ and $|A\cup B|=5$.

```figure
fenetre: -3 ; 3 ; -2.9 ; 2.5
description: Three discs A, B and C, which overlap in pairs and have a common part in the centre.
---
cercle(point(-1, 0.6, visible=faux), rayon=1.7, couleur="bleu", epaisseur=2)
cercle(point(1, 0.6, visible=faux), rayon=1.7, couleur="orange", epaisseur=2)
cercle(point(0, -1, visible=faux), rayon=1.7, couleur="noir", epaisseur=2)
texte(-1.8, 1, "A", couleur="bleu")
texte(1.8, 1, "B", couleur="orange")
texte(0, -2, "C", couleur="noir")
```

1. **Two sets, then three.** Let ~A~, ~B~ and ~C~ be three finite sets.
   a. Explain why $|A\cup B|=|A|+|B|-|A\cap B|$.
   b. We accept that $(A\cup B)\cap C$ is the union of $A\cap C$ and $B\cap C$ (this can be seen on the figure). By applying the previous formula twice, show that:

      $$\begin{align*} |A\cup B\cup C| &= |A|+|B|+|C| \\ &-|A\cap B|-|A\cap C|-|B\cap C| \\ &+|A\cap B\cap C| \end{align*}$$

   c. Among the integers from ~1~ to $1\,000$, let ~A~ be the set of multiples of ~2~, ~B~ the set of multiples of ~3~ and ~C~ the set of multiples of ~5~. We accept that the integers that are multiples of both ~2~ and ~3~ are the multiples of ~6~, and similarly with ~10~, ~15~ and ~30~. How many integers from ~1~ to $1\,000$ are multiples of ~2~, of ~3~ or of ~5~? How many are not multiples of any of these three numbers?
2. **The general case.** Now consider ~n~ finite sets $A_1$, $A_2$, …, $A_n$. The **inclusion–exclusion principle** says that the number of elements of their union is obtained as follows: add the numbers of elements of the sets; subtract those of all the intersections of two sets; add those of all the intersections of three sets; and so on, with alternating signs, up to the intersection of the ~n~ sets.

   To prove it, take an element ~x~ of the union and find how many times it is counted. Let ~r~ be the number of sets that contain ~x~, with $r\geqslant1$.

   a. Suppose that ~r=3~. How many times is ~x~ counted in the single sets? In the intersections of two sets? Of three sets? Of four sets or more? What is the overall count?
   b. In the general case, explain why the overall count is the following number, where the sign of the last term is $+$ if ~r~ is odd and $-$ if ~r~ is even:

      $$\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$$

   c. Let ~S~ be a set with ~r~ elements. Fix an element ~s~ of ~S~. With each subset ~T~ of ~S~, associate the subset obtained by changing the presence of ~s~: remove ~s~ if it is in ~T~, add it otherwise. For example, if $S=\{s\,;t\}$, the subset $\{t\}$ is associated with $\{s\,;t\}$, and the empty set with $\{s\}$. Show that ~S~ has as many subsets with an even number of elements as subsets with an odd number of elements.
   d. Deduce that ~x~ is counted exactly once, then conclude.
3. **Presents for everyone.** We give out ~5~ presents, all different, to ~3~ children, numbered from ~1~ to ~3~. We want to count the distributions in which each child receives at least one present.
   a. How many distributions are there altogether, if a child may receive nothing?
   b. Let $A_i$ be the set of distributions in which child number ~i~ receives nothing. Calculate $|A_1|$, $|A_1\cap A_2|$ and $|A_1\cap A_2\cap A_3|$.
   c. Using the inclusion–exclusion principle, calculate the number of distributions in which at least one child receives nothing. Conclude.
   d. Do the same with ~6~ different presents and ~4~ children.
4. **Seeing all six faces.** We roll a fair six-sided die ~10~ times. We want the probability that each of the six faces comes up at least once.
   a. Describe the sample space and give the number of outcomes.
   b. Choose ~k~ faces, with $1\leqslant k\leqslant6$. How many outcomes contain none of these ~k~ faces?
   c. Deduce that the number of outcomes in which all six faces appear is:

      $$\begin{align*} &6^{10}-6\times5^{10}+15\times4^{10} \\ &-20\times3^{10}+15\times2^{10}-6 \end{align*}$$

      Calculate the required probability. Give an approximate value to within ~0.001~.
5. **How many rolls?** We now roll the die ~m~ times. We want the smallest integer ~m~ for which there is more than one chance in two of seeing all six faces.
   a. In Python, `comb(6, k)` returns $\dbinom{6}{k}$. Complete the program.

      ```python
      from math import comb

      def proba(m):
          total = 0
          for k in range(0, 7):
              signe = (-1) ** k
              nombre = ............
              total = total + signe * nombre
          return total / 6 ** m

      m = 6
      while proba(m) <= 0.5:
          m = ......
      print(m, proba(m))
      ```

   b. Run the program and conclude.
