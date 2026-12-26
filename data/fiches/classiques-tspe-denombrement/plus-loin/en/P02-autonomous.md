To count the elements of a union of sets, we must avoid counting the same element several times. This is the purpose of the **inclusion–exclusion principle**.

**The tool.** The number of elements of a finite set ~A~ is written $|A|$. For two sets, a common element is counted twice in the sum $|A|+|B|$, so:

$$|A\cup B|=|A|+|B|-|A\cap B|$$

For example, if $A=\{1\,;2\,;3\,;4\}$ and $B=\{3\,;4\,;5\}$, then $|A\cup B|=4+3-2=5$.

**The general case.** For ~n~ finite sets $A_1$, $A_2$, …, $A_n$, the number of elements of the union is obtained as follows: add the numbers of elements of the sets; subtract those of all the intersections of two sets; add those of all the intersections of three sets; and so on, with alternating signs, up to the intersection of the ~n~ sets.

1. **Three sets.** Write the formula for three sets ~A~, ~B~ and ~C~, and prove it from the formula for two sets. We accept that $(A\cup B)\cap C$ is the union of $A\cap C$ and $B\cap C$. How many integers from ~1~ to $1\,000$ are not multiples of ~2~, nor of ~3~, nor of ~5~? We accept that the common multiples of ~2~ and ~3~ are the multiples of ~6~, and similarly with ~10~, ~15~ and ~30~.
2. **The general proof.** Let ~S~ be a set with ~r~ elements, with $r\geqslant1$, and let ~s~ be a fixed element of ~S~. With each subset of ~S~, associate the subset obtained by removing ~s~ if it is present, and adding it otherwise. Deduce that ~S~ has as many subsets with an even number of elements as subsets with an odd number of elements. Then prove the inclusion–exclusion principle: take an element ~x~ of the union, let ~r~ be the number of sets that contain it, and show that ~x~ is counted exactly once.
3. **Presents for everyone.** We give out ~5~ presents, all different, to ~3~ children. How many distributions give at least one present to each child? You may introduce, for each child, the set of distributions in which that child receives nothing. Same question with ~6~ different presents and ~4~ children.
4. **Seeing all six faces.** We roll a fair six-sided die ~10~ times. Calculate the probability that each of the six faces comes up at least once. With a program or a calculator, find the smallest number of rolls for which this probability exceeds $\dfrac{1}{2}$.
