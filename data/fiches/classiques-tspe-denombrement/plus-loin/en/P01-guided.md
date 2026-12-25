An ice-cream seller offers ~5~ flavours, numbered from ~1~ to ~5~. A tub contains ~3~ scoops. The same flavour may be taken several times, and the order of the scoops in the tub does not matter. How many different tubs can be ordered?

A k-tuple takes the order into account; a combination does not allow repetition. Neither of them fits here. These choices are called **combinations with repetition**, and we will learn how to count them.

1. **A false trail.**
   a. First, write down the scoops in the order in which they are served. How many triples of flavours are there, with repetition allowed?
   b. A student writes: "The order does not matter, so I divide by $3!$." Calculate this result. Why must it be wrong?
   c. How many triples give the tub "flavours ~1~, ~2~ and ~3~"? The tub "two scoops of flavour ~1~ and one of flavour ~2~"? The tub "three scoops of flavour ~1~"? Explain the student's mistake.
2. **A new tool: stars and bars.**

   Walk past the containers in order, from flavour ~1~ to flavour ~5~. Write the letter S (a star) for each scoop taken, and the letter B (a bar) each time you move on to the next container. There are ~5~ containers, so ~4~ bars are written.

   *Example.* The word SSBBSBB reads as follows: two scoops of flavour ~1~, then a bar; none of flavour ~2~, then a bar; one of flavour ~3~, then a bar; none of flavour ~4~, then a bar; none of flavour ~5~.

   a. Which tub corresponds to the word BSBSBBS? Which word corresponds to the tub "three scoops of flavour ~4~"?
   b. Explain why each tub corresponds to exactly one word made of ~3~ letters S and ~4~ letters B. Deduce that there are $\dbinom{7}{3}$ tubs, and calculate this number.
   c. Check this result: count separately the tubs that have three different flavours, exactly two flavours, only one flavour.
3. **The general case.** Let ~n~ and ~k~ be two integers, $n\geqslant1$ and $k\geqslant1$. We choose ~k~ objects from ~n~ kinds. Repetition is allowed and the order does not matter.
   a. How many letters S and how many letters B are there in the word associated with a choice? Deduce that the number of choices is:

      $$\dbinom{n+k-1}{k}$$

   b. A domino carries two numbers from ~0~ to ~6~, equal or not. In a set, each possible domino appears exactly once. How many dominoes are there?
   c. We share out ~10~ identical sweets among ~4~ children. Let $x_1$, $x_2$, $x_3$, $x_4$ be the numbers of sweets received by each of them. Explain why the number of ways to share them out is the number of solutions, in non-negative integers, of the equation:

      $$x_1+x_2+x_3+x_4=10$$

      Calculate this number.
   d. Same question if each child must receive at least one sweet. You may start by giving one sweet to each child.
4. **Be careful with probabilities.** We roll three identical fair dice. We write down the three numbers obtained, without taking the order into account.
   a. Show that there are ~56~ possible results.
   b. To calculate a probability, imagine that the dice have three different colours. How many equally likely triples are there then? Deduce the probability of getting three ~1~s, then that of getting two ~1~s and one ~2~, then that of getting one ~1~, one ~2~ and one ~3~.
   c. A student claims: "There are ~56~ results, so each one has probability $\dfrac{1}{56}$." What would you answer?
5. **A second proof.** We describe a choice of ~k~ objects by the list of the numbers of their kinds, in increasing order: $a_1\leqslant a_2\leqslant\ldots\leqslant a_k$, where each $a_i$ is an integer from ~1~ to ~n~. For example, the tub SSBBSBB is described by the list $(1\,;1\,;3)$.

   We increase the first number by ~0~, the second by ~1~, the third by ~2~, and so on: for every ~i~ from ~1~ to ~k~, let $b_i=a_i+i-1$.

   a. With ~n=5~ and ~k=3~, calculate the list $(b_1\,;b_2\,;b_3)$ obtained from $(1\,;1\,;3)$, from $(2\,;4\,;4)$ and from $(5\,;5\,;5)$.
   b. Show that the numbers $b_1$, $b_2$, …, $b_k$ are in strictly increasing order and lie between ~1~ and ~n+k-1~.
   c. Conversely, take integers $b_1<b_2<\ldots<b_k$ lying between ~1~ and ~n+k-1~. Show that they come from exactly one list $a_1\leqslant a_2\leqslant\ldots\leqslant a_k$. In this way, obtain the formula of question 3) a) again.
6. **Checking with a program.**
   a. The following program runs through the increasing lists of three flavours. Fill in the dots, then run the program.

      ```python
      total = 0
      for p1 in range(1, 6):
          for p2 in range(......, 6):
              for p3 in range(......, 6):
                  total = total + 1
      print(total)
      ```

   b. How should it be modified to obtain the number of results for the three dice?
