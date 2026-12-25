Each choice is encoded as a word made of stars and bars. Counting these words comes down to choosing the positions of the stars.

1. **The mistake.** The student's calculation gives $\dfrac{125}{6}\approx20.83$, which is not an integer: this is impossible. Dividing by $3!=6$ would be right if every tub came from ~6~ triples. This is true for three different flavours. But a tub with two scoops of one flavour and one of another comes from only ~3~ triples (we choose the position of the single scoop), and a tub with only one flavour comes from only one triple.

   **The ~35~ tubs.** A tub is known as soon as we know the number of scoops of each flavour. So it gives exactly one word, with ~3~ letters S and ~4~ letters B, because ~4~ bars are needed to separate ~5~ flavours. Conversely, in such a word, the bars mark out ~5~ zones, and the number of S in each zone gives the tub. So there are as many tubs as words.

   A word of ~7~ letters is determined by the positions of its ~3~ letters S, that is by a combination of ~3~ positions chosen from ~7~:

   $$\dbinom{7}{3}=\dfrac{7\times6\times5}{6}=35$$

   **There are ~35~ tubs.** Check: $\dbinom{5}{3}=10$ tubs with three flavours, $5\times4=20$ with two flavours and ~5~ with only one flavour, which does make ~35~ in total.

   **The general case.** To choose ~k~ objects from ~n~ kinds, we write one star per object, so ~k~ letters S, and one bar between two neighbouring kinds, so ~n-1~ letters B. For the same reason, the choices correspond exactly to the words of ~n+k-1~ letters that contain ~k~ letters S. We choose the ~k~ positions of the S among the ~n+k-1~ positions. **There are $\dbinom{n+k-1}{k}$ choices.**

2. The sweets are identical: a way of sharing them is known as soon as we know how many each child receives. Each sweet "chooses" a child, with repetition and without order: ~n=4~ and ~k=10~.

   $$\dbinom{13}{10}=\dbinom{13}{3}=\dfrac{13\times12\times11}{6}=286$$

   **There are ~286~ ways to share them out.**

   If each child must receive at least one sweet, we first give one to each of them, which can be done in only one way. There remain ~6~ sweets to be shared out freely: ~n=4~ and ~k=6~.

   $$\dbinom{9}{6}=\dbinom{9}{3}=\dfrac{9\times8\times7}{6}=84$$

   **There are then ~84~ ways.**

3. A result is a choice of ~k=3~ numbers from ~n=6~, with repetition and without order. The number of results is:

   $$\dbinom{8}{3}=\dfrac{8\times7\times6}{6}=56$$

   **There are ~56~ possible results, but they are not equally likely**: so the student is not allowed to divide ~1~ by ~56~.

   To get equally likely outcomes, imagine that the dice have three different colours. The sample space is the set of the $6^3=216$ triples of numbers from ~1~ to ~6~, which are equally likely because the dice are fair and independent. Getting one ~1~, one ~2~ and one ~3~ corresponds to the $3!=6$ permutations of these three numbers:

   $$\dfrac{6}{216}=\dfrac{1}{36}$$

   **The probability is $\dfrac{1}{36}$.** Getting three ~1~s corresponds to only one triple, so to the probability $\dfrac{1}{216}$: **it is six times less likely**.
