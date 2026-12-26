We build each hand through successive choices, checking that each hand is obtained only once.

1. Order does not matter and the cards are all different: a hand is a **combination** of ~5~ cards out of ~52~. The number of hands is:

   $$\dbinom{52}{5}=\dfrac{52\times51\times50\times49\times48}{5\times4\times3\times2\times1}=2\,598\,960$$

   We then apply the multiplication principle.

   **Straight flush.** The run starts with the ace, 2, 3, …, 9 or 10: ~10~ runs, then ~4~ suits. There are $10\times4=40$ of them.

   **Four of a kind.** ~13~ ranks, then ~48~ choices for the last card. There are $13\times48=624$ of them.

   **Full house.** We choose the rank of the ~3~ cards, these cards, the rank of the ~2~ others, then these cards:

   $$13\times\dbinom{4}{3}\times12\times\dbinom{4}{2}=13\times4\times12\times6=3\,744$$

   **Flush.** We choose the suit, then ~5~ cards out of the ~13~ of this suit, and we remove the straight flushes:

   $$4\times\dbinom{13}{5}-40=4\times1\,287-40=5\,108$$

   The hands are equally likely: we divide by $2\,598\,960$.

   | Hand | Number | Probability |
   | --- | --- | --- |
   | straight flush | $40$ | $0.000015$ |
   | four of a kind | $624$ | $0.00024$ |
   | full house | $3\,744$ | $0.00144$ |
   | flush | $5\,108$ | $0.00197$ |

   **The order in poker follows the rarity of the hands.** Four of a kind, for example, is ~1~ chance in $4\,165$.

2. The student counts the hand "two kings, two 7s and one ace" **twice**: with the kings as the first pair and the 7s as the second, then the other way round. **The mistake is to give an order to the two pairs**, when they play the same role.

   So we choose the two ranks together, without order. There are $\dbinom{4}{2}=6$ choices of cards for each, then $52-8=44$ choices for the last card:

   $$\dbinom{13}{2}\times6\times6\times44=78\times6\times6\times44=123\,552$$

   **There are $123\,552$ hands with two pairs**, half the number given.

   In a full house, the two ranks play **different roles**: three kings and two 7s is not the same hand as three 7s and two kings. So choosing one, then the other, does not count any hand twice.

3. There are $\dbinom{32}{5}=201\,376$ equally likely hands: it is enough to compare the numbers of hands. The runs start with 7, 8, 9 or 10: there are ~4~ of them, so $4\times4=16$ straight flushes.

   | Hand | Calculation | Number |
   | --- | --- | --- |
   | flush | $4\times\dbinom{8}{5}-16$ | $208$ |
   | four of a kind | $8\times28$ | $224$ |
   | full house | $8\times4\times7\times6$ | $1\,344$ |

   **Yes, the order should be changed.** With ~32~ cards, the flush is rarer than the full house, and even rarer than four of a kind: it should beat both these hands.
