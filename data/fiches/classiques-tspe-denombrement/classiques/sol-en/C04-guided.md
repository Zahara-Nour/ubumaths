When the letters are all different, an anagram is a permutation. When a letter is repeated, several permutations give the same word: we have to divide.

1.
   a. The ~5~ letters of MATHS are all different: an anagram is a permutation of these ~5~ letters. **There are $5!=120$ of them.**
   b. In alphabetical order, the letters are A, H, M, S, T. If the first letter is fixed, the ~4~ others remain to be arranged: $4!=24$ words. **So there are $2\times24=48$ words that start with A or with H.** They all come before MATHS.

      Next come the words that start with MA. The third letter is H, S or T. There are $2!=2$ words in MAH and ~2~ words in MAS, all before MATHS. Then come the words in MAT: MATHS, then MATSH. The position of MATHS is $48+2+2+1$, that is, ~53~. **MATHS is word number ~53~.**

2.
   a. The ~9~ painted letters are distinct: there are $9!=362\,880$ painted words. Let us start from an anagram without colours, and paint it. There are $3!=6$ ways of distributing the three colours over the As and $2!=2$ ways of distributing the two colours over the Ms. So each anagram is obtained from $3!\times2!=12$ painted words. If ~x~ is the number of anagrams, we have $9!=3!\times2!\times x$:

      $$x=\dfrac{9!}{3!\times2!}=\dfrac{362\,880}{12}=30\,240$$

      **There are $30\,240$ anagrams.**
   b. The places of the As form a combination of ~3~ places out of ~9~: $\dbinom{9}{3}=84$ choices. Those of the Ms form a combination of ~2~ places out of the ~6~ remaining: $\dbinom{6}{2}=15$ choices. The ~4~ letters N, G, R, E are arranged in the ~4~ last places in $4!=24$ ways. By the multiplication principle, there are **$84\times15\times24=30\,240$ anagrams**. We find the same result.

3.
   a. One A is at the beginning, another at the end. In the middle, ~7~ letters remain to be arranged: A, M, M, N, G, R, E, where only M is repeated, twice. **There are $\dfrac{7!}{2!}=2\,520$ anagrams.**
   b. We glue the three As into a single block. We then arrange ~7~ objects: the block, M, M, N, G, R, E. **Again there are $\dfrac{7!}{2!}=2\,520$ anagrams.**
   c. We glue the two Ms into a block. We arrange ~8~ objects: the block, A, A, A, N, G, R, E, where A is repeated three times. **There are $\dfrac{8!}{3!}=6\,720$ anagrams.**

4.
   a. The ~6~ other letters are M, M, N, G, R, E: **there are $\dfrac{6!}{2!}=360$ ways of arranging them**.
   b. No two As are next to each other when each slot receives at most one A. So we choose ~3~ slots out of ~7~: this is a combination, and there are $\dbinom{7}{3}=35$ choices, whatever the arrangement of the other letters. By the multiplication principle, **there are $360\times35=12\,600$ anagrams**.
   c. The $30\,240$ anagrams are equally likely. The probability is:

      $$\dfrac{12\,600}{30\,240}=\dfrac{5}{12}\approx0.417$$

5.
   a. We paint the repeated letters in different colours: there are $n!$ painted words. Each anagram is obtained from $a!\times b!\times c!\times\ldots$ painted words, because the colours of each letter are distributed separately (multiplication principle). **So the number of anagrams is the quotient of $n!$ by this product.**

      The word MISSISSIPPI has ~11~ letters: four Is, four Ss, two Ps and one M.

      $$\dfrac{11!}{4!\times4!\times2!\times1!}=\dfrac{39\,916\,800}{1\,152}=34\,650$$

      **It has $34\,650$ anagrams.**
   b. From the formula, there are $\dfrac{n!}{k!\,(n-k)!}=\dbinom{n}{k}$ of them. **Direct explanation:** an anagram is fixed as soon as we know the places of the ~k~ letters D. This is a combination of ~k~ places out of ~n~.

6.
   a. It goes through the **$9!=362\,880$ arrangements** of the ~9~ letters. It keeps only one copy of each word: **it prints `30240`**, as in question 2).
   b. MISSISSIPPI has ~11~ letters: the program would go through $11!=39\,916\,800$ arrangements to keep only $34\,650$ words. Each word would be found $1\,152$ times. **The calculation would be very long for nothing**: the formula gives the result straight away.
