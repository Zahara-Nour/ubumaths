The first cases suggest a false formula. To find the true one, we count the chords and their crossings.

1.
   a. With ~2~ points, one chord divides the disc into two: **$R(2)=2$**. With ~3~ points, we count one triangle and ~3~ regions at the edge: **$R(3)=4$**. With ~4~ points, we count ~4~ triangles around the crossing and ~4~ regions at the edge: **$R(4)=8$**.
   b. We count ~16~ regions: ~5~ at the edge and ~11~ inside the pentagon. **$R(5)=16$.**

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

   c. The values 1, 2, 4, 8, 16 double each time: we conjecture $R(n)=2^{n-1}$. This formula predicts ~32~ regions for ~6~ points. **But we find only ~31~**: ~6~ at the edge and ~25~ inside the hexagon. In the figure, the crossings are marked in orange.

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

      If we place the ~6~ points regularly, three chords pass through the centre, and we count one region fewer: this case is excluded by the statement.

2.
   a. A chord is fixed by its two endpoints, without order: it is a combination of ~2~ points out of ~n~. **There are $\dbinom{n}{2}$ chords.**
   b. Four points on the circle form a quadrilateral. Among the ~6~ chords that join them, the ~4~ sides do not cross inside the disc, and the ~2~ diagonals cross at one point: there is **exactly ~1~ crossing**.

      Conversely, a crossing is the intersection of two chords, and of only two according to the statement. Their ~4~ endpoints are different, because two chords with a common endpoint do not meet anywhere else. So to each crossing corresponds a single group of ~4~ points. **There are $\dbinom{n}{4}$ crossings.**

3.
   a. The ~j~ points divide the new chord into **~j+1~ pieces**. Each piece goes through a region already present and cuts it into two. These ~j+1~ regions are different: the regions are convex, so a straight line cannot enter the same one twice. **So the number of regions increases by ~j+1~.**
   b. At the start, there is ~1~ region. Each chord adds ~1~ region, plus ~1~ for each crossing with a chord already drawn. When all the chords are drawn, we have therefore added ~1~ per chord, that is, $\dbinom{n}{2}$ in total. We have also added ~1~ per crossing: each one is counted only once, when the second of its two chords is drawn. This makes $\dbinom{n}{4}$ in total. **We get:**

      $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

      With the convention, the formula is also true for ~n=1~, ~n=2~ and ~n=3~: if there are fewer than ~4~ points, there is no crossing; if there is only one point, there is no chord.
   c. We calculate:

      $$\begin{align*} R(6) &= 1+15+15=31 \\ R(7) &= 1+21+35=57 \\ R(8) &= 1+28+70=99 \end{align*}$$

      The conjecture predicted ~32~, ~64~ and ~128~. **It is false from ~n=6~ onwards.**

4.
   a. Let $n\geqslant2$. We have $\dbinom{n-1}{0}=1$. By Pascal's rule, which remains true with the convention of question 3) b):

      $$\begin{align*} \dbinom{n}{2} &= \dbinom{n-1}{1}+\dbinom{n-1}{2} \\ \dbinom{n}{4} &= \dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

      We add these three equalities: **we get the sum given**.
   b. The sum of **the whole** of row ~n-1~ of Pascal's triangle is $2^{n-1}$: it is the number of subsets of a set with ~n-1~ elements. If $n\leqslant5$, then $n-1\leqslant4$: the five terms contain the whole row, and the extra terms are zero. **So $R(n)=2^{n-1}$ for ~n~ from ~2~ to ~5~.**

      For ~n=6~, row ~5~ has six terms: 1, 5, 10, 10, 5, 1. **The last one, $\dbinom{5}{5}=1$, is missing**: $R(6)=2^5-1=31$.
   c. We find $R(10)=1+45+210=256$, and $256=2^8$. Row ~9~ has ten terms, $\dbinom{9}{0}$, …, $\dbinom{9}{9}$, with sum $2^9$. By symmetry, $\dbinom{9}{k}=\dbinom{9}{9-k}$: the first five terms have the same sum as the last five. **So $R(10)$ is half of $2^9$, that is, $2^8$.** A power of ~2~ comes back, but it is not that of the conjecture, which predicted $2^9=512$.

5.
   a. For $n\geqslant4$, we replace the binomial coefficients with their expressions:

      $$R(n)=1+\dfrac{n(n-1)}{2}+\dfrac{n(n-1)(n-2)(n-3)}{24}$$

      This equality is still true for ~n~ from ~1~ to ~3~, because the last product is then zero, like $\dbinom{n}{4}$; and, for ~n=1~, so is the first one. We expand:

      $$\begin{align*} &n(n-1)(n-2)(n-3) \\ &= (n^2-n)(n^2-5n+6) \\ &= n^4-6n^3+11n^2-6n \end{align*}$$

      We put everything over ~24~, with $12n(n-1)=12n^2-12n$:

      $$\begin{align*} R(n) &= \dfrac{24+12n^2-12n+n^4-6n^3+11n^2-6n}{24} \\ &= \dfrac{n^4-6n^3+23n^2-18n+24}{24} \end{align*}$$

   b. We factor out $n^4$ in the numerator, and we use $2^{n-1}=\dfrac{2^n}{2}$:

      $$\dfrac{R(n)}{2^{n-1}}=\dfrac{1}{12}\times\dfrac{n^4}{2^n}\times\left(1-\dfrac{6}{n}+\dfrac{23}{n^2}-\dfrac{18}{n^3}+\dfrac{24}{n^4}\right)$$

      The bracket tends to ~1~. Let $x=n\ln(2)$, which tends to $+\infty$ with ~n~. Then $2^n=\mathrm{e}^x$ and $n^4=\dfrac{x^4}{(\ln(2))^4}$, so:

      $$\dfrac{n^4}{2^n}=\dfrac{1}{(\ln(2))^4}\times\dfrac{x^4}{\mathrm{e}^x}$$

      This quotient tends to ~0~. **By product, $\dfrac{R(n)}{2^{n-1}}$ tends to ~0~**: the conjectured formula becomes hugely too large.

      **To remember: five checks are not a proof.** A conjecture can be true for the first cases and false afterwards; only a proof allows us to conclude.
