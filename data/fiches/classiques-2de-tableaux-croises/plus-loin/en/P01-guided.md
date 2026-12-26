A new treatment is being tested. Two groups of ~100~ patients are chosen at random. The first group receives the treatment. The second receives a **placebo**: a fake medicine with no active substance. After one month, ~60~ people in the first group and ~50~ people in the second are cured. These data are made up.

Is this difference due to the treatment, or only to chance? To decide, we use a tool proposed by Karl Pearson in 1900: the **$\chi^2$ test**.

1. The results of the trial.
   a. Copy and complete the table.

      | | cured | not cured | total |
      | --- | --- | --- | --- |
      | treatment | | | |
      | placebo | | | |
      | total | | | |

   b. Work out the frequency of cures among the people treated, then among those who received the placebo, then among all ~200~ people.
   c. Does the treatment seem better than the placebo? A fair coin is tossed ~100~ times, then ~100~ times again. Do we necessarily get the same number of heads? What should we remember for the trial?

2. Measuring the difference.

   **The tool: the $\chi^2$ indicator.** It is read “chi-squared”, and “chi” rhymes with “sky”. It is the name of a number, not a square to work out. It measures how far the observed table is from the table we would expect if the two groups behaved in the same way.

   *Example.* We ask ~50~ Year 11 pupils and ~50~ Year 12 pupils whether they play sport in a club. These data are made up. Here is the **observed** table.

   | | sport | no sport | total |
   | --- | --- | --- | --- |
   | Year 11 | $30$ | $20$ | $50$ |
   | Year 12 | $20$ | $30$ | $50$ |
   | total | $50$ | $50$ | $100$ |

   *Step 1: the expected table.* Among all the pupils, the frequency of those who play sport is $\dfrac{50}{100}$, that is ~50~%. If the year group made no difference, we would expect this frequency in each group: $0.5\times50=25$ pupils who play sport, and ~50-25=25~ who do not. The totals do not change. Here is the **expected** table.

   | | sport | no sport | total |
   | --- | --- | --- | --- |
   | Year 11 | $25$ | $25$ | $50$ |
   | Year 12 | $25$ | $25$ | $50$ |
   | total | $50$ | $50$ | $100$ |

   *Step 2: the differences.* In each of the four cells, leaving out the totals, we work out “observed − expected”. We find ~30-25=5~ and ~20-25=-5~ for Year 11, then ~20-25=-5~ and ~30-25=5~ for Year 12.

   *Step 3: the indicator.* In each cell, we square the difference, then divide by the expected number. We add the four results:

   $$\begin{align*} \chi^2 &= \dfrac{5^2}{25}+\dfrac{(-5)^2}{25}+\dfrac{(-5)^2}{25}+\dfrac{5^2}{25} \\ &= 1+1+1+1 \\ &= 4 \end{align*}$$

   *Why divide?* A difference of ~5~ matters a lot if we expected ~10~ people, and very little if we expected ~1000~. Indeed, $\dfrac{5^2}{10}=2.5$ and $\dfrac{5^2}{1000}=0.025$.

   **The larger $\chi^2$ is, the further the observed table is from the expected table.**

   a. Back to the trial. Draw up the expected table if the treatment made no difference.
   b. Work out the four differences “observed − expected”, then their sum. Why do we square the differences before adding them?
   c. Work out $\chi^2$. Round to ~0.01~.
   d. When is the indicator $\chi^2$ equal to ~0~? What can we then say about the frequencies of cures in the two groups?

3. Is it a large difference?

   **A simulation: what does chance do on its own?** Imagine a useless treatment. Each person is then cured with the same probability, whatever their group. For this probability, we take the frequency of cures among the ~200~ people in the trial. We simulate ~10000~ trials of this kind, each with two groups of ~100~ people. The program contains three functions. Their names are in French: “guérisons” means “cures” and “seuil” means “threshold”.

   The function `guerisons(n)` simulates a group of `n` people and returns the number of people cured. Remember that `random()` gives a random number between ~0~ and ~1~: for example, `random() < 0.3` is true with probability ~0.3~.

   The function `khi2(a, b)` returns the value of $\chi^2$ for two groups of ~100~ people, with `a` cures in the first and `b` in the second.

   The function `frequence(seuil)` simulates ~10000~ trials and returns the frequency of those where $\chi^2$ is greater than `seuil`.

   ```python
   from random import random

   def guerisons(n):
       total = 0
       for i in range(n):
           if random() < ......... :
               total = total + 1
       return total

   def khi2(a, b):
       # expected numbers in each group
       g = (a + b) / 2   # people cured
       m = 100 - g       # not cured
       s = (a - g) ** 2 / g
       s = s + (b - g) ** 2 / .........
       s = s + (100 - a - m) ** 2 / m
       s = s + (100 - b - m) ** 2 / .........
       return s

   def frequence(seuil):
       compteur = 0
       for i in range(10000):
           a = guerisons(100)
           b = guerisons(100)
           if khi2(a, b) > seuil:
               compteur = .........
       return compteur / 10000
   ```

   Here are some results obtained with this program, rounded to ~0.1~%. Another run would give slightly different ones.

   | threshold | trials where $\chi^2$ is above it |
   | --- | --- |
   | $1$ | $30.8$% |
   | $2$ | $17.0$% |
   | $3.84$ | $5.5$% |
   | $6.63$ | $0.9$% |

   **The usual rule.** For a table with two rows and two columns (not counting the totals), we compare $\chi^2$ with ~3.84~. If $\chi^2>3.84$, we judge the difference too large to be put down to chance: we say that it is **significant**. If $\chi^2\leqslant3.84$, we draw no conclusion.

   *Why ~3.84~?* When the treatment is useless, $\chi^2$ is above this number about ~5~ times out of ~100~. We then draw a wrong conclusion: this is the risk we accept. We assume that the rule also holds for other group sizes, as long as the groups are not too small.

   a. Complete the four lines with gaps in the program.
   b. When the treatment is useless, is it rare to get a $\chi^2$ at least as large as the one in question 2) c)? Use the table of results.
   c. Apply the usual rule to the trial.
   d. Someone claims: “This trial proves that the treatment is useless.” Are they right?

4. The size of the groups matters.
   a. Another trial has ~1000~ people in each group. There are ~600~ cures with the treatment and ~500~ with the placebo. Compare the frequencies with those of the first trial. Work out $\chi^2$, rounded to ~0.1~, and conclude.
   b. More generally, ~k~ is an integer and $k\geqslant1$. Each group has ~100k~ people. There are ~60k~ cures with the treatment and ~50k~ with the placebo. Write the expected numbers and the differences in terms of ~k~, then express $\chi^2$ in terms of ~k~.
   c. What is the smallest value of ~k~ for which the difference is significant? How many people are there then in each group?
   d. Back to ~100~ people in each group, with ~50~ cures for the placebo. What is the smallest number of cures with the treatment that makes the difference significant in its favour? Use `khi2(a, 50)` or a calculator.

5. Twenty useless treatments. We test ~20~ different treatments, all of them useless. For each one, two new groups are chosen at random and the usual rule is applied.
   a. How many significant differences can we expect to find among these ~20~ trials?
   b. A newspaper reports only one trial, whose difference is significant. Why does it mislead its readers? What can be done to check this result?

6. What the test does not say.
   a. In the trial of question 4) a), can we say that the treatment is very effective, because $\chi^2$ is very large?
   b. In another trial, the groups were not chosen at random: the youngest people all received the treatment. The difference is significant. Can we claim that it is due to the treatment?
