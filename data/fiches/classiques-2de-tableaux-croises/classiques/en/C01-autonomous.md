On the night of 14 to 15 April 1912, the liner Titanic sank. According to the inquiry reports, $2\,201$ people were on board. Sources differ by a few units.

We cross two variables: the **category** (first class, second class, third class, crew) and the **outcome** (survived, died). The data are real, except in question 4. Throughout the exercise, round percentages to ~0.1~ %.

1. Copy and complete the two-way table of counts. We also know that ~62.5~ % of the people in first class survived (value rounded to ~0.1~ %).

   | | Survived | Died | Total |
   | --- | --- | --- | --- |
   | First class | | | $325$ |
   | Second class | $118$ | | $285$ |
   | Third class | | $528$ | $706$ |
   | Crew | | | |
   | Total | $711$ | | $2\,201$ |

2. Each of these two sentences contains a mistake. Explain it by working out the useful frequencies for the four categories, then correct the sentence.
   a. "~28.6~ % of the people in first class survived."
   b. "The crew is the category with the most survivors, so it is the one with the best survival."
3. We add a third variable, the sex. Here are the counts for the women, children included.

   | Women | Survived | Total |
   | --- | --- | --- |
   | First class | $141$ | $145$ |
   | Second class | $93$ | $106$ |
   | Third class | $90$ | $196$ |
   | Crew | $20$ | $23$ |

   a. Work out the frequency of survivors among all the women, then among all the men. Then do these two calculations in each category. Is the sex variable enough to explain the differences between the categories?
   b. Compare third class and the crew: in total, then among the women, then among the men. What is surprising? Explain it with a calculation.
4. Counting with a program. Here is a small **invented** file of ~12~ people, written in two lists. In the program, `classe` means class, `survie` means survival, `oui` means yes and `non` means no.

   ```python
   classe = [1, 3, 3, 2, 1, 3,
             2, 3, 1, 2, 3, 3]
   survie = ["oui", "non", "non", "non",
             "oui", "oui", "oui", "non",
             "non", "non", "non", "oui"]
   ```

   `classe[i]` is the value at index `i` in the list `classe`, and indices are counted from ~0~, so up to ~11~. So `classe[1]` is ~3~ and `survie[1]` is `"non"`: the person at index ~1~ was travelling in third class and did not survive.

   a. Write a function `effectif(c, s)` that returns the number of people in class `c` whose survival is `s` (`effectif` means count). Use it to write a function `frequence(c)` that returns the frequency of survivors among the people in class `c`.
   b. Give the two-way table of this file and the three frequencies. How many people are in first class **or** survivors?
