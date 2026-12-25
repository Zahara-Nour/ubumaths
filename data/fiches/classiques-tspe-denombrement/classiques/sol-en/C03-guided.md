We build each hand through successive choices, checking that each hand is obtained only once.

1.
   a. Order does not matter and the cards are all different: a hand is a **combination** of ~5~ cards out of ~52~.

      $$\dbinom{52}{5}=\dfrac{52\times51\times50\times49\times48}{5\times4\times3\times2\times1}=2\,598\,960$$

   b. We choose the rank of the ~4~ cards (~13~ choices, then the ~4~ cards are fixed), then the last card among the ~48~ others. By the multiplication principle, there are **$13\times48=624$ hands with four of a kind**. The hands are equally likely, so the probability of four of a kind is:

      $$\dfrac{624}{2\,598\,960}=\dfrac{1}{4\,165}\approx0.00024$$

      **This is ~1~ chance in $4\,165$.**

2.
   a. We choose the rank of the ~3~ cards (~13~ choices), ~3~ cards out of the ~4~ of this rank, the rank of the ~2~ others (~12~ choices), then ~2~ cards out of ~4~:

      $$13\times\dbinom{4}{3}\times12\times\dbinom{4}{2}=13\times4\times12\times6=3\,744$$

      **There are $3\,744$ full houses.**
   b. We choose the rank of the ~3~ cards, then these cards. The two other ranks form a combination of ~2~ ranks out of the ~12~ remaining. For each of them, there are ~4~ possible cards:

      $$\begin{align*} 13\times\dbinom{4}{3}\times\dbinom{12}{2}\times4^2 &= 13\times4\times66\times16 \\ &= 54\,912 \end{align*}$$

      **There are $54\,912$ hands with three of a kind.**

3.
   a. It is counted **twice**: once with the kings as the "first pair" and the 7s as the "second pair", and once the other way round. **The mistake is to give an order to the two pairs**, when they play the same role.
   b. We choose the two ranks together, without order. There are $\dbinom{4}{2}=6$ choices of cards for each, then the last card is chosen among the $52-8=44$ cards of the other ranks:

      $$\dbinom{13}{2}\times6\times6\times44=78\times6\times6\times44=123\,552$$

      **There are $123\,552$ hands with two pairs**, half the number given by the student.
   c. In a full house, the two ranks play **different roles**: three kings and two 7s is not the same hand as three 7s and two kings. So choosing one first, then the other, does not count any hand twice.

4.
   a. The run starts with the ace, 2, 3, …, 9 or 10: there are ~10~ runs of ranks. We choose the run, then the suit: **there are $10\times4=40$ straight flushes**.
   b. **Flushes.** We choose the suit, then ~5~ cards out of the ~13~ of this suit, and we remove the straight flushes:

      $$4\times\dbinom{13}{5}-40=4\times1\,287-40=5\,108$$

      **There are $5\,108$ flushes.**

      **Straights.** We choose the run, then one card out of ~4~ for each of the ~5~ ranks, and we remove the straight flushes:

      $$10\times4^5-40=10\,240-40=10\,200$$

      **There are $10\,200$ straights.**

5.
   a. We choose the rank of the pair, its ~2~ cards, then ~3~ ranks out of the ~12~ others and one card for each:

      $$\begin{align*} 13\times\dbinom{4}{2}\times\dbinom{12}{3}\times4^3 &= 13\times6\times220\times64 \\ &= 1\,098\,240 \end{align*}$$

      **There are $1\,098\,240$ hands with one pair.**
   b. We choose ~5~ ranks out of ~13~, leaving out the ~10~ runs: $\dbinom{13}{5}-10=1\,277$ choices. For each of the ~5~ ranks, we choose one of the ~4~ suits: $4^5$ ways, of which ~4~ give cards all of the same suit. We remove them:

      $$1\,277\times(4^5-4)=1\,277\times1\,020=1\,302\,540$$

      We add the nine numbers:

      $$\begin{align*} &40+624+3\,744+5\,108+10\,200=19\,716 \\ &19\,716+54\,912+123\,552=198\,180 \\ &198\,180+1\,098\,240=1\,296\,420 \\ &1\,296\,420+1\,302\,540=2\,598\,960 \end{align*}$$

      **This is indeed the total number of hands.**
   c. We divide each number by $2\,598\,960$:

      | Hand | Number | Probability |
      | --- | --- | --- |
      | straight flush | $40$ | $0.000015$ |
      | four of a kind | $624$ | $0.00024$ |
      | full house | $3\,744$ | $0.00144$ |
      | flush | $5\,108$ | $0.00197$ |
      | straight | $10\,200$ | $0.0039$ |
      | three of a kind | $54\,912$ | $0.0211$ |
      | two pairs | $123\,552$ | $0.0475$ |
      | one pair | $1\,098\,240$ | $0.4226$ |
      | nothing | $1\,302\,540$ | $0.5012$ |

      **The rarer a hand is, the stronger it is.** We also notice that, about half the time, we have nothing.

6.
   a. There are $\dbinom{32}{5}=201\,376$ hands. The runs start with 7, 8, 9 or 10: there are ~4~ of them. We do the same calculations again with ~8~ ranks.

      | Hand | Calculation | Number |
      | --- | --- | --- |
      | straight flush | $4\times4$ | $16$ |
      | four of a kind | $8\times28$ | $224$ |
      | full house | $8\times4\times7\times6$ | $1\,344$ |
      | flush | $4\times\dbinom{8}{5}-16$ | $208$ |

   b. **Yes.** With ~32~ cards, the flush is rarer than the full house, and even rarer than four of a kind. To follow rarity, it should move ahead of these two hands, just after the straight flush.
