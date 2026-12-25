The idea: a frequency depends on the population in which it is worked out. "Among the people in first class" and "among the survivors" give two different numbers.

1.
   a. We work out ~62.5~ % of ~325~: ~0.625*325=203.125~. The number of survivors is a whole number close to this result. We try three neighbouring whole numbers:

      $$\begin{align*} \dfrac{202}{325} &\approx 0.622 \\ \dfrac{203}{325} &\approx 0.625 \\ \dfrac{204}{325} &\approx 0.628 \end{align*}$$

      With fewer than ~202~ or more than ~204~ survivors, we get even further from ~62.5~ %. Only ~203~ works. **There are ~203~ survivors in first class.**

   b. The rest is found by subtraction. In first class: ~325-203=122~ died. In second class: ~285-118=167~ died. In third class: ~706-528=178~ survived. For the crew:

      $$\begin{align*} 711-203-118-178 &= 212 \\ 2\,201-325-285-706 &= 885 \\ 885-212 &= 673 \end{align*}$$

      | | Survived | Died | Total |
      | --- | --- | --- | --- |
      | First class | $203$ | $122$ | $325$ |
      | Second class | $118$ | $167$ | $285$ |
      | Third class | $178$ | $528$ | $706$ |
      | Crew | $212$ | $673$ | $885$ |
      | Total | $711$ | $1\,490$ | $2\,201$ |

      We check the column of deaths: $122+167+528+673=1\,490$ and $2\,201-711=1\,490$.

2.
   a. Among all the people on board, the frequency of survivors is $\dfrac{711}{2\,201}\approx0.323$, that is about **~32.3~ %**. Among the people in each category, we divide by the total of the **row**.

      | Population | Frequency of survivors |
      | --- | --- |
      | First class | $\dfrac{203}{325}\approx0.625$ |
      | Second class | $\dfrac{118}{285}\approx0.414$ |
      | Third class | $\dfrac{178}{706}\approx0.252$ |
      | Crew | $\dfrac{212}{885}\approx0.240$ |

      So these frequencies are about **~62.5~ %, ~41.4~ %, ~25.2~ % and ~24.0~ %**.

      ```barres
      titre: Outcome for the people in each category (in %)
      couches: Survived ; Died
      First class = 62.5 % ; 37.5 %
      Second class = 41.4 % ; 58.6 %
      Third class = 25.2 % ; 74.8 %
      Crew = 24 % ; 76 %
      description: One bar for each category, split between the proportion who survived and the proportion who died.
      ```

   b. The number comes from $\dfrac{203}{711}\approx0.286$: it was divided by the number of **survivors**, not by the number of people in first class. **The correct sentence is: "~28.6~ % of the survivors were in first class."** Among the survivors, the proportions of the other categories are:

      $$\begin{align*} \text{second class: } \dfrac{118}{711} &\approx 0.166 \\ \text{third class: } \dfrac{178}{711} &\approx 0.250 \\ \text{crew: } \dfrac{212}{711} &\approx 0.298 \end{align*}$$

      That is about ~16.6~ %, ~25.0~ % and ~29.8~ %.

   c. **True**: ~212~ is the greatest number of survivors. **False**: the crew does not have the best survival. Among the crew, the frequency of survivors is about ~24.0~ %, the smallest of the four. The crew has many survivors because it is the largest category: $\dfrac{885}{2\,201}\approx0.402$, that is about ~40.2~ % of the people on board.

3.
   a. Among the women: $\dfrac{344}{470}\approx0.732$. There were $2\,201-470=1\,731$ men on board, including ~711-344=367~ survivors. Among the men: $\dfrac{367}{1\,731}\approx0.212$. **The frequency of survivors is about ~73.2~ % among the women and ~21.2~ % among the men.**
   b. Among the people on board: $\dfrac{470}{2\,201}\approx0.214$. Among the survivors: $\dfrac{344}{711}\approx0.484$. **Women are about ~21.4~ % of the people on board, but ~48.4~ % of the survivors.**
   c. Among the children: $\dfrac{57}{109}\approx0.523$. There were $2\,201-109=2\,092$ adults, including ~711-57=654~ survivors. Among the adults: $\dfrac{654}{2\,092}\approx0.313$. **The frequency of survivors is about ~52.3~ % among the children and ~31.3~ % among the adults.**
   d. In third class, there were ~109-30=79~ children, including ~57-30=27~ survivors. Now $\dfrac{27}{79}\approx0.342$. **The frequency of survivors is about ~34.2~ % among the third-class children**, compared with ~100~ % among those in first and second class.

      Overall, women and children survived more often: the data point the same way as the sentence. But, according to these reports, all the children who died were in third class. **So the sentence does not describe all the categories equally well.**

4.
   a. We subtract the counts for the women from those in question 1. For example, in first class: ~203-141=62~ survivors and ~325-145=180~ men.

      | Men | Survived | Total |
      | --- | --- | --- |
      | First class | $62$ | $180$ |
      | Second class | $25$ | $179$ |
      | Third class | $88$ | $510$ |
      | Crew | $192$ | $862$ |

   b. We divide each number of survivors by the total of the same row. For example, $\dfrac{141}{145}\approx0.972$ and $\dfrac{62}{180}\approx0.344$.

      | Frequency of survivors | among the women | among the men |
      | --- | --- | --- |
      | First class | ~97.2~ % | ~34.4~ % |
      | Second class | ~87.7~ % | ~14.0~ % |
      | Third class | ~45.9~ % | ~17.3~ % |
      | Crew | ~87.0~ % | ~22.3~ % |

   c. In each category, women survived much more often than men. But, among the women as among the men, first class has the greatest frequency of survivors. **For the same sex, there are still differences between the categories: the sex variable does not explain everything.** The table itself does not say why.

5.
   a. We compare the frequencies of survivors.

      | Population | Third class | Crew |
      | --- | --- | --- |
      | all the people | ~25.2~ % | ~24.0~ % |
      | the women | ~45.9~ % | ~87.0~ % |
      | the men | ~17.3~ % | ~22.3~ % |

      **In total, third class is ahead. But, among the women, the crew is ahead; among the men, too.**

   b. In third class: $\dfrac{196}{706}\approx0.278$. In the crew: $\dfrac{23}{885}\approx0.026$. **Women are about ~27.8~ % of third class, but only ~2.6~ % of the crew.** Now women survived much more often than men. So they raise the overall frequency of third class, and hardly that of the crew. **The two categories are not split between women and men in the same way: comparing only the totals is misleading.**

6. Here is the complete program.

   ```python
   classe = [1, 3, 3, 2, 1, 3,
             2, 3, 1, 2, 3, 3]
   survie = ["oui", "non", "non", "non",
             "oui", "oui", "oui", "non",
             "non", "non", "non", "oui"]

   def effectif(c, s):
       n = 0
       for i in range(12):
           if classe[i] == c and survie[i] == s:
               n = n + 1
       return n

   def frequence(c):
       oui = effectif(c, "oui")
       non = effectif(c, "non")
       return oui / (oui + non)
   ```

   a. The person at index `i` counts if their class is `c` **and** their survival is `s`.
   b. We call `effectif` for each class, with `"oui"` (yes) then with `"non"` (no).

      | | yes | no | Total |
      | --- | --- | --- | --- |
      | class 1 | $2$ | $1$ | $3$ |
      | class 2 | $1$ | $2$ | $3$ |
      | class 3 | $2$ | $4$ | $6$ |
      | Total | $5$ | $7$ | $12$ |

   c. The population is class `c`: it has `oui + non` people. So we return `oui / (oui + non)`. **`frequence(1)` is $\dfrac{2}{3}$, that is about ~0.667~; `frequence(2)` and `frequence(3)` are $\dfrac{1}{3}$, that is about ~0.333~.** Python displays approximate values.
   d. With `or`, we count the people who are in class 1, or survivors, or both. There are ~3~ people in class 1 and ~5~ survivors. But ~2~ people are in both groups: they must be counted only once. **There are ~3+5-2=6~ of them.**
