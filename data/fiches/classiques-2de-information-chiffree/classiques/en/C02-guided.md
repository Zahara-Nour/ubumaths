A first glass contains ~100~ mL of wine. A second glass contains ~100~ mL of water. We take a spoonful of ~10~ mL from the first glass, pour it into the second and stir well. Then we take a spoonful of ~10~ mL of this mixture and pour it into the first glass.

At the end, is there more water in the first glass, or more wine in the second?

Throughout the exercise, we assume that the volumes add up. "Wine" means the liquid in the first glass at the start, and "water" the liquid in the second.

1. With these numbers.
   a. Without any calculation, write down an answer to the question.
   b. After the first spoonful, what is the total volume in the second glass? What proportion of this volume does the wine make up? Give a fraction, then a percentage to one decimal place.
   c. What volumes of wine and water does the second spoonful contain? Give fractions.
   d. Copy and complete the table of the volumes at the end, in mL, with fractions.

      | | Wine | Water | Total |
      | --- | --- | --- | --- |
      | First glass | | | |
      | Second glass | | | |

   e. Answer the question.
2. Is it just luck with the numbers? Each glass now contains ~V~ mL, and the spoon ~c~ mL, with ~0<c<V~.
   a. After the first spoonful, write the proportion of wine in the second glass in terms of ~V~ and ~c~.
   b. Show that, at the end, the second glass contains $\dfrac{cV}{V+c}$ mL of wine.
   c. Write down the volume of water that has moved into the first glass. Conclude.
   d. Check with the numbers of question 1).
3. Without working out any proportion. We keep the glasses of ~V~ mL. At the end, let ~x~ be the volume of water in the first glass, in mL.
   a. What is the total volume in each glass at the end?
   b. Write the volume of wine in the first glass in terms of ~x~.
   c. Where is the missing wine? What is its volume? Conclude.
   d. Did we use the fact that the mixture is well stirred?
   e. One pack contains ~26~ red cards, another ~26~ black cards. We put ~5~ red cards into the black pack and shuffle. Then we take ~5~ cards at random from this pack and put them into the first one. Compare the number of black cards in the first pack and the number of red cards in the second.
4. Different volumes. The first glass contains ~100~ mL of wine, the second ~200~ mL of water. The spoon still holds ~10~ mL.
   a. Work out, at the end, the volume of water in the first glass and the volume of wine in the second. Compare them.
   b. What percentage of the first glass does the water make up? What percentage of the second glass does the wine make up? Round to one decimal place.
   c. What must be made clear when we ask whether there is "more water" or "more wine"?
5. Doing it again. We go back to the two glasses of ~100~ mL and the spoon of ~10~ mL. One **round** is one spoonful there, then one spoonful back. We do several rounds in a row. Before one of them, the first glass contains ~w~ mL of wine and ~100-w~ mL of water. By question 3), the second then contains ~100-w~ mL of wine and ~w~ mL of water.
   a. What volume of wine does the first spoonful take away? What volume of wine is left in the first glass?
   b. Show that the second glass then contains ~100-0.9w~ mL of wine, for a total volume of ~110~ mL.
   c. What fraction of the second glass does the returning spoonful take? What volume of wine does it bring back?
   d. Show that, after this round, the first glass contains $\dfrac{9w+100}{11}$ mL of wine. Check with ~w=100~.
   e. We call **gap** the difference, in mL, between the wine and the water in the first glass. Show that the gap is ~2w-100~ before the round, and $\dfrac{9}{11}(2w-100)$ after it.
   f. What is the rate of change of the gap in each round, to one decimal place? And for two rounds in a row?
6. How far? At the start, the gap is ~100~ mL. We look for the smallest number of rounds for the gap to be less than ~1~ mL. In the program, the variable `ecart` is the gap.
   a. Fill in the dots in the program.

      ```python
      ecart = 100
      n = 0
      while ecart >= ......:
          ecart = ecart * ......
          n = n + ......
      print(n)
      ```

   b. Run the program and conclude.
   c. In this model, can the gap become zero? Can the two glasses have exactly the same contents?
