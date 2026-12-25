When the letters are all different, an anagram is a permutation. When a letter is repeated, several permutations give the same word: we have to divide.

1.
   a. The ~9~ painted letters are distinct: they form $9!=362\,880$ words, which are the permutations of these letters. Let us start from an anagram without colours, and paint it: there are $3!$ ways of distributing the colours over the As and $2!$ ways of distributing them over the Ms. So each anagram is obtained from $3!\times2!=12$ painted words. The number of anagrams is:

      $$\dfrac{9!}{3!\times2!}=\dfrac{362\,880}{12}=30\,240$$

   b. The places of the As form a combination of ~3~ places out of ~9~, those of the Ms a combination of ~2~ places out of the ~6~ remaining. The ~4~ letters N, G, R, E are arranged in the ~4~ last places in $4!$ ways. By the multiplication principle:

      $$\dbinom{9}{3}\times\dbinom{6}{2}\times4!=84\times15\times24=30\,240$$

      **Both methods give $30\,240$ anagrams.**

2. We first write the ~6~ other letters, M, M, N, G, R, E. The M is repeated twice, so there are $\dfrac{6!}{2!}=360$ ways of doing it.

   These ~6~ letters leave ~7~ slots: before the first one, between two letters, after the last one. No two As are next to each other when each slot receives at most one A. So we choose ~3~ slots out of ~7~: $\dbinom{7}{3}=35$ choices, whatever the arrangement of the other letters. By the multiplication principle, there are $360\times35=12\,600$ anagrams of this type.

   The $30\,240$ anagrams are equally likely, so the required probability is:

   $$\dfrac{12\,600}{30\,240}=\dfrac{5}{12}\approx0.417$$

3.
   a. We paint the repeated letters in different colours: the ~n~ letters are then distinct, and there are $n!$ painted words. To paint a given anagram, we distribute the colours of the first letter ($a!$ ways), then those of the second ($b!$ ways), and so on. By the multiplication principle, each anagram is obtained from $a!\times b!\times c!\times\ldots$ painted words. **So the number of anagrams is:**

      $$\dfrac{n!}{a!\times b!\times c!\times\ldots}$$

      The word MISSISSIPPI has ~11~ letters: four Is, four Ss, two Ps and one M.

      $$\dfrac{11!}{4!\times4!\times2!\times1!}=\dfrac{39\,916\,800}{1\,152}=34\,650$$

      **It has $34\,650$ anagrams.**
   b. The formula gives $\dfrac{n!}{k!\,(n-k)!}=\dbinom{n}{k}$: **we find the number of combinations again**. Indeed, an anagram is fixed as soon as we know the places of the ~k~ letters D. This is a combination of ~k~ places out of ~n~.
