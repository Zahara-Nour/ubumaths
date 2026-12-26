On the night of 14 to 15 April 1912, the liner Titanic sank. According to the inquiry reports, $2\,201$ people were on board. Sources differ by a few units.

We cross two variables: the **category** (first class, second class, third class, crew) and the **outcome** (survived, died). The data are real, except in question 6. Throughout the exercise, round percentages to ~0.1~ %.

1. The two-way table of counts is incomplete.

   | | Survived | Died | Total |
   | --- | --- | --- | --- |
   | First class | | | $325$ |
   | Second class | $118$ | | $285$ |
   | Third class | | $528$ | $706$ |
   | Crew | | | |
   | Total | $711$ | | $2\,201$ |

   a. We also know that ~62.5~ % of the people in first class survived (value rounded to ~0.1~ %). Find the number of first-class survivors. Check that only one whole number works.
   b. Copy and complete the table.
2. In which direction should the table be read?
   a. Work out the marginal frequency of survivors, that is their frequency among all the people on board. Then work out the frequency of survivors among the people in each category.
   b. Someone writes: "~28.6~ % of the people in first class survived." What calculation does this number come from? Correct the sentence, then work out the same proportion for the other three categories.
   c. Someone else writes: "The crew is the category with the most survivors, so it is the one with the best survival." What is true, and what is false?
3. "Women and children first": do the data point that way? Here, "women" means all the female people and "men" all the male people, children included.
   a. There were ~470~ women on board, and ~344~ survived. Work out the frequency of survivors among the women, then among the men.
   b. Work out the proportion of women among the people on board, then among the survivors.
   c. There were ~109~ children, girls and boys, and ~57~ survived. Compare the frequency of survivors among the children and among the adults.
   d. According to these reports, the ~30~ children in first and second class all survived. All the other children were travelling in third class. Work out the frequency of survivors among the third-class children. What do you think of the sentence quoted at the start?
4. Crossing three variables: the category, the sex and the outcome. Here are the counts for the women.

   | Women | Survived | Total |
   | --- | --- | --- |
   | First class | $141$ | $145$ |
   | Second class | $93$ | $106$ |
   | Third class | $90$ | $196$ |
   | Crew | $20$ | $23$ |

   a. Using question 1, make the same table for the men.
   b. For each category, work out the frequency of survivors among the women, then among the men.
   c. Is the sex variable enough to explain the differences between the categories?
5. A surprise.
   a. Compare third class and the crew. Which has the greater frequency of survivors: among all the people in the category? among the women? among the men?
   b. Work out the proportion of women in third class, then in the crew. Explain the surprise.
6. Counting with a program. Here is a small **invented** file of ~12~ people, written in two lists. In the program, `classe` means class, `survie` means survival, `oui` means yes, `non` means no and `effectif` means count.

   ```python
   classe = [1, 3, 3, 2, 1, 3,
             2, 3, 1, 2, 3, 3]
   survie = ["oui", "non", "non", "non",
             "oui", "oui", "oui", "non",
             "non", "non", "non", "oui"]

   def effectif(c, s):
       n = 0
       for i in range(12):
           if classe[i] == ...... and ......:
               n = n + 1
       return n

   def frequence(c):
       oui = effectif(c, "oui")
       non = effectif(c, "non")
       return ......
   ```

   `classe[i]` is the value at index `i` in the list `classe`, and indices are counted from ~0~. So `classe[0]` is ~1~, `classe[1]` is ~3~ and `survie[1]` is `"non"`: the person at index ~1~ was travelling in third class and did not survive.

   a. The function `effectif(c, s)` must count the people in class `c` whose survival is `s`. Fill in its dots.
   b. Give the two-way table of this file, with its totals.
   c. The function `frequence(c)` must return the frequency of survivors among the people in class `c`. Complete the last line. What are the values of `frequence(1)`, `frequence(2)` and `frequence(3)`?
   d. We replace `and` by `or`. Which people does `effectif(1, "oui")` then count? How many are there?
