The first cases suggest a false formula. To find the true one, we count the chords and their crossings.

1. We count on the figures: **$R(2)=2$, $R(3)=4$, $R(4)=8$ and $R(5)=16$**.

   ```figure
   fenetre: -2.2 ; 2.2 ; -2.2 ; 2.2
   taille: moyenne
   description: A circle with 5 points on it and the 10 chords that join them. The 5 crossings inside the disc are marked in orange.
   ---
   cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
   segment(point(0.908, 1.782, visible=faux), point(-1.364, 1.463, visible=faux), couleur="bleu")
   segment(point(0.908, 1.782, visible=faux), point(-1.766, -0.939, visible=faux), couleur="bleu")
   segment(point(0.908, 1.782, visible=faux), point(0.45, -1.949, visible=faux), couleur="bleu")
   segment(point(0.908, 1.782, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
   segment(point(-1.364, 1.463, visible=faux), point(-1.766, -0.939, visible=faux), couleur="bleu")
   segment(point(-1.364, 1.463, visible=faux), point(0.45, -1.949, visible=faux), couleur="bleu")
   segment(point(-1.364, 1.463, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
   segment(point(-1.766, -0.939, visible=faux), point(0.45, -1.949, visible=faux), couleur="bleu")
   segment(point(-1.766, -0.939, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
   segment(point(0.45, -1.949, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
   A1 = point(0.908, 1.782, etiquette="aucune", couleur="noir")
   A2 = point(-1.364, 1.463, etiquette="aucune", couleur="noir")
   A3 = point(-1.766, -0.939, etiquette="aucune", couleur="noir")
   A4 = point(0.45, -1.949, etiquette="aucune", couleur="noir")
   A5 = point(1.995, -0.14, etiquette="aucune", couleur="noir")
   C1 = point(-0.676, 0.17, etiquette="aucune", couleur="orange")
   C2 = point(-0.031, 0.827, etiquette="aucune", couleur="orange")
   C3 = point(0.745, 0.457, etiquette="aucune", couleur="orange")
   C4 = point(0.637, -0.428, etiquette="aucune", couleur="orange")
   C5 = point(-0.257, -0.618, etiquette="aucune", couleur="orange")
   ```

   The values 1, 2, 4, 8, 16 double each time: we conjecture $R(n)=2^{n-1}$. This formula predicts ~32~ regions for ~6~ points. **But we find only ~31~**: ~6~ at the edge and ~25~ inside the hexagon. In the figure, the crossings are marked in orange.

   ```figure
   fenetre: -2.2 ; 2.2 ; -2.2 ; 2.2
   taille: grande
   description: A circle with 6 points on it and the 15 chords that join them. The 15 crossings inside the disc are marked in orange.
   ---
   cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
   segment(point(1.992, 0.174, visible=faux), point(1.089, 1.677, visible=faux), couleur="bleu")
   segment(point(1.992, 0.174, visible=faux), point(-1.286, 1.532, visible=faux), couleur="bleu")
   segment(point(1.992, 0.174, visible=faux), point(-2, 0, visible=faux), couleur="bleu")
   segment(point(1.992, 0.174, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
   segment(point(1.992, 0.174, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
   segment(point(1.089, 1.677, visible=faux), point(-1.286, 1.532, visible=faux), couleur="bleu")
   segment(point(1.089, 1.677, visible=faux), point(-2, 0, visible=faux), couleur="bleu")
   segment(point(1.089, 1.677, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
   segment(point(1.089, 1.677, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
   segment(point(-1.286, 1.532, visible=faux), point(-2, 0, visible=faux), couleur="bleu")
   segment(point(-1.286, 1.532, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
   segment(point(-1.286, 1.532, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
   segment(point(-2, 0, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
   segment(point(-2, 0, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
   segment(point(-0.749, -1.854, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
   A1 = point(1.992, 0.174, etiquette="aucune", couleur="noir")
   A2 = point(1.089, 1.677, etiquette="aucune", couleur="noir")
   A3 = point(-1.286, 1.532, etiquette="aucune", couleur="noir")
   A4 = point(-2, 0, etiquette="aucune", couleur="noir")
   A5 = point(-0.749, -1.854, etiquette="aucune", couleur="noir")
   A6 = point(0.97, -1.749, etiquette="aucune", couleur="noir")
   C1 = point(-0.09, 1.037, etiquette="aucune", couleur="orange")
   C2 = point(0.606, 0.749, etiquette="aucune", couleur="orange")
   C3 = point(1.05, 0.564, etiquette="aucune", couleur="orange")
   C4 = point(0.268, 0.099, etiquette="aucune", couleur="orange")
   C5 = point(1.035, 0.133, etiquette="aucune", couleur="orange")
   C6 = point(1.011, -0.552, etiquette="aucune", couleur="orange")
   C7 = point(-1.049, 0.042, etiquette="aucune", couleur="orange")
   C8 = point(-0.284, 0.075, etiquette="aucune", couleur="orange")
   C9 = point(0.438, -0.976, etiquette="aucune", couleur="orange")
   C10 = point(0.092, -1.232, etiquette="aucune", couleur="orange")
   C11 = point(-1.119, 0.479, etiquette="aucune", couleur="orange")
   C12 = point(-0.713, 0.699, etiquette="aucune", couleur="orange")
   C13 = point(0.023, -0.371, etiquette="aucune", couleur="orange")
   C14 = point(-0.304, -0.999, etiquette="aucune", couleur="orange")
   C15 = point(-0.944, -0.622, etiquette="aucune", couleur="orange")
   ```

   **The conjecture is false.** If we place the ~6~ points regularly, three chords pass through the centre, and we even count one region fewer: this case is excluded by the statement.

2. **Number of chords.** A chord is fixed by its two endpoints, without order: it is a combination of ~2~ points out of ~n~. There are $\dbinom{n}{2}$ chords, and none if ~n=1~.

   **Number of crossings inside the disc.** Four points on the circle form a quadrilateral: its sides do not cross inside the disc, and its two diagonals cross at one point. So they give exactly one crossing. Conversely, a crossing is the intersection of two chords, and of only two according to the statement. Their ~4~ endpoints are different, because two chords with a common endpoint do not meet anywhere else. So there are as many crossings as groups of ~4~ points: $\dbinom{n}{4}$, and none if there are fewer than ~4~ points.

   **Number of regions.** We start from the disc with no chord: ~1~ region. We draw the chords one by one. Suppose that a new chord crosses ~j~ chords already drawn, at ~j~ distinct points. These points divide it into ~j+1~ pieces, and each piece cuts a region already present into two. These ~j+1~ regions are different: the regions are convex, so a straight line cannot enter the same one twice. The number of regions increases by ~j+1~.

   So each chord adds ~1~ region, plus ~1~ for each crossing with a chord already drawn. Each crossing is counted only once, when the second of its two chords is drawn. **At the end:**

   $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

   In particular, $R(6)=1+15+15=31$.

3.
   a. Let $n\geqslant2$. We have $\dbinom{n-1}{0}=1$. By Pascal's rule, which remains true with the convention:

      $$\begin{align*} \dbinom{n}{2} &= \dbinom{n-1}{1}+\dbinom{n-1}{2} \\ \dbinom{n}{4} &= \dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

      By adding, we find that $R(n)$ is the sum:

      $$\begin{align*} &\dbinom{n-1}{0}+\dbinom{n-1}{1}+\dbinom{n-1}{2} \\ &+\dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

      The sum of **the whole** of row ~n-1~ is $2^{n-1}$, the number of subsets of a set with ~n-1~ elements. If $n\leqslant5$, then $n-1\leqslant4$: the five terms contain the whole row, and the extra terms are zero. **So the conjecture is true up to ~n=5~** (for ~n=1~, $R(1)=1=2^0$).

      For ~n=6~, row ~5~ has six terms. **The last one, $\dbinom{5}{5}=1$, is missing**: $R(6)=2^5-1=31$.
   b. We find $R(10)=1+45+210=256$, and $256=2^8$. Row ~9~ has ten terms, with sum $2^9$. By symmetry, $\dbinom{9}{k}=\dbinom{9}{9-k}$: the first five terms have the same sum as the last five. **So $R(10)$ is half of $2^9$, that is, $2^8$.** A power of ~2~ comes back, but the conjecture predicted $2^9=512$.

      **To remember: five checks are not a proof.** A conjecture can be true for the first cases and false afterwards; only a proof allows us to conclude.
