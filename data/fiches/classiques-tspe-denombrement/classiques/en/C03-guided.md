In poker, four of a kind beats a full house, which beats a flush. Where does this order come from? We are going to find it again by counting the hands.

A pack of ~52~ cards contains ~13~ **ranks** (2, 3, 4, 5, 6, 7, 8, 9, 10, jack, queen, king, ace), each in ~4~ **suits** (spades, hearts, diamonds, clubs). A **hand** is made up of ~5~ cards, regardless of order. We assume that all hands are equally likely. Each hand is given one name, and only one:

| Name of the hand | Contents |
| --- | --- |
| straight flush | ~5~ cards of the same suit, with consecutive ranks |
| four of a kind | ~4~ cards of the same rank and one other card |
| full house | ~3~ cards of one rank and ~2~ cards of another rank |
| flush | ~5~ cards of the same suit, not a straight flush |
| straight | ~5~ cards with consecutive ranks, not a straight flush |
| three of a kind | ~3~ cards of the same rank, the ~2~ others of two different other ranks |
| two pairs | ~2~ cards of one rank, ~2~ of another rank, ~1~ of a third rank |
| one pair | ~2~ cards of the same rank, the ~3~ others of three different other ranks |
| nothing | all the rest |

In runs of ranks, the ace comes before the 2 or after the king: the lowest run is ace-2-3-4-5, the highest is 10-jack-queen-king-ace.

1. First hands.
   a. Is a hand a ~5~-tuple, a permutation or a combination? Show that there are $2\,598\,960$ hands.
   b. How many hands with four of a kind are there? Calculate the probability of getting four of a kind and write it in the form "~1~ chance in …".
2. Three cards of the same rank.
   a. To form a full house, we choose the rank of the ~3~ cards, then these cards, then the rank of the ~2~ others, then these cards. How many full houses are there?
   b. How many hands with three of a kind are there?
3. A mistake to find. To count the hands with two pairs, a student writes: "~13~ ranks and ~6~ choices of cards for the first pair, ~12~ ranks and ~6~ choices of cards for the second pair, then ~44~ choices for the last card. So there are $13\times6\times12\times6\times44=247\,104$ hands with two pairs."
   a. How many times does the student count the hand made up of two kings, two 7s and one ace? What is the mistake?
   b. Give the exact number of hands with two pairs.
   c. In question 2) a), the same kind of calculation is correct. Why?
4. Straights and flushes.
   a. How many straight flushes are there?
   b. Deduce the number of flushes, then the number of straights.
5. Summary.
   a. How many hands with one pair are there?
   b. To have "nothing", you need ~5~ different ranks that are not consecutive, and cards that are not all of the same suit. Show that there are $1\,302\,540$ hands of this type, then check the total number of hands.
   c. Draw up the table of the nine probabilities. What do you notice about the order of the hands?
6. We now play with ~32~ cards: we keep only the ~8~ ranks from 7 to ace. The lowest run is 7-8-9-10-jack.
   a. Calculate the number of hands, then the numbers of straight flushes, hands with four of a kind, full houses and flushes.
   b. Should the order of the hands be changed?
