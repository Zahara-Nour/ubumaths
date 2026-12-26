The idea: a frequency depends on the population in which it is worked out. "Among the people in first class" and "among the survivors" give two different numbers.

1. We work out ~62.5~ % of ~325~: ~0.625*325=203.125~. The number of first-class survivors is a whole number. We check the neighbouring whole numbers:

   $$\begin{align*} \dfrac{202}{325} &\approx 0.622 \\ \dfrac{203}{325} &\approx 0.625 \\ \dfrac{204}{325} &\approx 0.628 \end{align*}$$

   Only ~203~ works. The rest is found by subtraction, for example ~325-203=122~ deaths in first class and ~706-528=178~ survivors in third class. For the crew:

   $$\begin{align*} 711-203-118-178 &= 212 \\ 2\,201-325-285-706 &= 885 \\ 885-212 &= 673 \end{align*}$$

   | | Survived | Died | Total |
   | --- | --- | --- | --- |
   | First class | $203$ | $122$ | $325$ |
   | Second class | $118$ | $167$ | $285$ |
   | Third class | $178$ | $528$ | $706$ |
   | Crew | $212$ | $673$ | $885$ |
   | Total | $711$ | $1\,490$ | $2\,201$ |

2. We work out the frequencies in both directions: dividing by the total of the category, then by the number of survivors.

   | | Survivors among the category | Proportion among the survivors |
   | --- | --- | --- |
   | First class | ~62.5~ % | ~28.6~ % |
   | Second class | ~41.4~ % | ~16.6~ % |
   | Third class | ~25.2~ % | ~25.0~ % |
   | Crew | ~24.0~ % | ~29.8~ % |

   a. $\dfrac{203}{711}\approx0.286$: the number ~28.6~ % is worked out among the **survivors**. Among the people in first class, the frequency of survivors is $\dfrac{203}{325}\approx0.625$. **Correct sentence: "~28.6~ % of the survivors were in first class", or "~62.5~ % of the people in first class survived".**
   b. ~212~ is indeed the greatest number of survivors. But $\dfrac{212}{885}\approx0.240$: among the crew, the frequency of survivors is the **smallest** of the four. It is even less than the marginal frequency, $\dfrac{711}{2\,201}\approx0.323$. The crew is the largest category: $\dfrac{885}{2\,201}\approx0.402$, that is about ~40.2~ % of the people on board. **Correct sentence: "The crew has the most survivors, but it is the category where the frequency of survivors is the smallest."**

3.
   a. We add: ~141+93+90+20=344~ women survived, out of ~145+106+196+23=470~. That leaves ~711-344=367~ male survivors, out of $2\,201-470=1\,731$. Now $\dfrac{344}{470}\approx0.732$ and $\dfrac{367}{1\,731}\approx0.212$. **The frequency of survivors is about ~73.2~ % among the women and ~21.2~ % among the men.**

      For each category, we find the counts for the men by subtraction. For example, in first class: ~203-141=62~ survivors, out of ~325-145=180~.

      | Men | Survived | Total |
      | --- | --- | --- |
      | First class | $62$ | $180$ |
      | Second class | $25$ | $179$ |
      | Third class | $88$ | $510$ |
      | Crew | $192$ | $862$ |

      We deduce the frequencies.

      | Frequency of survivors | among the women | among the men |
      | --- | --- | --- |
      | First class | ~97.2~ % | ~34.4~ % |
      | Second class | ~87.7~ % | ~14.0~ % |
      | Third class | ~45.9~ % | ~17.3~ % |
      | Crew | ~87.0~ % | ~22.3~ % |

      Among the women as among the men, first class is still ahead. **For the same sex, there are still differences between the categories: the sex variable does not explain everything.** The table itself does not say why.

   b. In total, the frequency of survivors is slightly greater in third class (~25.2~ %) than in the crew (~24.0~ %). Yet the crew is ahead among the women (~87.0~ % compared with ~45.9~ %), and also among the men (~22.3~ % compared with ~17.3~ %). **The order is reversed when women and men are separated.**

      We work out the proportion of women in each category: $\dfrac{196}{706}\approx0.278$ in third class and $\dfrac{23}{885}\approx0.026$ in the crew. **Women are about ~27.8~ % of third class, but only ~2.6~ % of the crew.** Now they survived much more often than men. So they raise the overall frequency of third class, and hardly that of the crew.

4. Here is the complete program.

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

   a. The person at index `i` counts if their class is `c` **and** their survival is `s`. For the frequency, the population is class `c`: it has `oui + non` people.
   b. We call `effectif` for each class, with `"oui"` (yes) then with `"non"` (no).

      | | yes | no | Total |
      | --- | --- | --- | --- |
      | class 1 | $2$ | $1$ | $3$ |
      | class 2 | $1$ | $2$ | $3$ |
      | class 3 | $2$ | $4$ | $6$ |
      | Total | $5$ | $7$ | $12$ |

      **The frequency of survivors is $\dfrac{2}{3}$ among the people in class 1, and $\dfrac{1}{3}$ among those in class 2 as among those in class 3.**

      There are ~3~ people in class 1 and ~5~ survivors, but ~2~ people are in both groups. **So there are ~3+5-2=6~ people in first class or survivors.** This is what `effectif(1, "oui")` counts if `and` is replaced by `or`.
