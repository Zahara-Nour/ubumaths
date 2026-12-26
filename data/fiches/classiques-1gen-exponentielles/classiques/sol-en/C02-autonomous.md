The idea: with simple interest, we add the same amount every year. With compound interest, we multiply by the same number every year. Over four centuries, the difference is gigantic.

1.
   a. From 1626 to 2026, there are ~400~ years. Each year, we add $0.06\times24=1.44$ dollars:

      $$24+400\times1.44=600$$

      **With simple interest, the capital is ~600~ dollars in 2026.**

   b. An increase of ~6~ % multiplies the capital by ~1.06~. The multiplier is the same every year: the growth is exponential. So $f(x)=24\times1.06^x$, and:

      $$f(400)=24\times1.06^{400}\approx3.18\times10^{11}$$

      One billion is $10^9$. **With compound interest, the capital is about ~318~ billion dollars in 2026.**

2. $1.06^{12}\approx2.01$: **in ~12~ years, the capital roughly doubles.**

   ```courbe
   x: 0 ; 65
   y: 0 ; 850
   grille: 12 ; 100
   axes: x = time (years) ; y = capital (dollars)
   f(x) = 24*1.06^x sur [0 ; 60]   bleu
   points: A(12 ; f(12)), B(24 ; f(24)), C(36 ; f(36)), D(48 ; f(48))
   taille: moyenne
   description: The curve of f over 60 years, rising faster and faster. The points A, B, C and D, with x-coordinates 12, 24, 36 and 48, have heights of about 48, 97, 196 and 393. Each height is roughly double the previous one.
   ```

   Since $400\div12\approx33.3$, the capital doubles about ~33~ times in ~400~ years. We break it down:

   $$\begin{align*} 2^{33} &= 2^{30}\times2^3 \\ &= \left(2^{10}\right)^3\times8 \end{align*}$$

   Now $2^{10}\approx1\,000$ and $1\,000^3=10^9$. So $2^{33}$ is about $8\times10^9$, that is ~8~ billion. We start with ~24~ dollars, and ~24*8=192~. **We find about ~200~ billion dollars.** Like ~318~ billion, this number is in the hundreds of billions: the order of magnitude is right.

3. Only the multiplier changes:

   $$\begin{align*} 24\times1.05^{400} &\approx 7.18\times10^9 \\ 24\times1.07^{400} &\approx 1.36\times10^{13} \end{align*}$$

   **At ~5~ %, the capital is about ~7~ billion dollars. At ~7~ %, it is about $13\,600$ billion.** We divide the multipliers:

   $$\dfrac{1.07^{400}}{1.05^{400}}\approx1\,896$$

   **The capital is multiplied by about $1\,900$.** A small difference in the rate becomes enormous over a very long time.

4.
   a. Let ~a~ be the annual multiplier we want, with ~a>0~. We know that $1\,700$ billion is $1.7\times10^{12}$:

      $$\begin{align*} 24\times a^{400} &= 1.7\times10^{12} \\ a^{400} &= \dfrac{1.7\times10^{12}}{24} \\ a &= \left(\dfrac{1.7\times10^{12}}{24}\right)^{1/400} \end{align*}$$

      The calculator gives $a\approx1.06445$. **The rate is about ~6.4~ % per year.**

   b. **If the investment earns more than about ~6.4~ % per year, it is worth more than the land in 2026.** This is the case at ~7~ %. **If it earns less, the land is worth more.** This is the case at ~5~ % and at ~6~ %.

      Here are some possible limits (two are enough):

      - no investment has earned a fixed rate for ~400~ years: there have been wars, bankruptcies and crises;
      - prices have risen a lot, and taxes would have had to be paid;
      - the land has also brought in rent, which the calculation leaves out.
