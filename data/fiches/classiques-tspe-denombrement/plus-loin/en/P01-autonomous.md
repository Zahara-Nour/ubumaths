An ice-cream seller offers ~5~ flavours. A tub contains ~3~ scoops. The same flavour may be taken several times, and the order of the scoops does not matter. A student counts the tubs: "There are $5^3$ ways to choose three scoops in order. The order does not matter, so I divide by $3!$." We will correct this mistake and count, more generally, **combinations with repetition**.

**The tool: stars and bars.** Walk past the containers in order, from flavour ~1~ to flavour ~5~. Write the letter S (a star) for each scoop taken, and the letter B (a bar) each time you move on to the next container. *Example.* The word SSBBSBB contains ~3~ stars and ~4~ bars: two scoops of flavour ~1~, none of flavour ~2~, one of flavour ~3~, none of flavours ~4~ and ~5~.

1. **Counting the tubs.** Show that the student's result is impossible, and explain the mistake. Using stars and bars, find the number of tubs. Then prove that, for all integers $n\geqslant1$ and $k\geqslant1$, the number of ways to choose ~k~ objects from ~n~ kinds, with repetition and without order, is:

   $$\dbinom{n+k-1}{k}$$

2. **Sharing sweets.** In how many ways can ~10~ identical sweets be shared out among ~4~ children? What if each child must receive at least one?
3. **Rolling three dice.** We roll three identical fair dice and write down the three numbers obtained, without taking the order into account. How many possible results are there? A student deduces the probability of getting one ~1~, one ~2~ and one ~3~ by dividing ~1~ by this number. Explain the mistake and calculate the correct probability. Compare it with the probability of getting three ~1~s.
