The idea: with compound interest, we multiply by the same number every year. Over four centuries, the effect is gigantic.

1.
   a. We replace ~x~ with ~1~, then with ~10~:

      $$\begin{align*} f(1) &= 24\times1.06=25.44 \\ f(10) &= 24\times1.06^{10}\approx42.98 \end{align*}$$

      **The capital is ~25.44~ dollars after one year, and about ~42.98~ dollars after ten years.** Nothing spectacular so far.

   b. $f(100)=24\times1.06^{100}\approx8\,143$. **After one century, the capital is about $8\,143$ dollars.**
   c. Each year, we add $0.06\times24=1.44$ dollars. In ~400~ years:

      $$24+400\times1.44=600$$

      **With simple interest, the capital would be only ~600~ dollars in 2026.**

2.
   a. We use the property $a^{x+y}=a^x\times a^y$:

      $$\begin{align*} f(x+100) &= 24\times1.06^{x+100} \\ &= 24\times1.06^x\times1.06^{100} \\ &= 1.06^{100}\times f(x) \end{align*}$$

      Now $1.06^{100}\approx339.3$. **Every century, the capital is multiplied by about ~339~.** This is true for any century: the multiplier is the same over equal lengths of time, because the growth is exponential.

   b. The calculator gives:

      $$f(400)=24\times1.06^{400}\approx3.18\times10^{11}$$

      One billion is $10^9$. **In 2026, the capital would be about ~318~ billion dollars.**

   c. Since ~1.06>1~, the function ~f~ is increasing. We look for two consecutive whole numbers on either side of the change:

      $$\begin{align*} f(182) &\approx 968\,007 \\ f(183) &\approx 1\,026\,088 \end{align*}$$

      **The capital is more than one million dollars after ~183~ years.** Now $1626+183=1809$. **This is in 1809.**

3.
   a. $1.06^{12}\approx2.01$. **Every ~12~ years, the capital roughly doubles.** The graph shows it: with each step of ~12~ years, the height is roughly twice as large.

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

   b. We divide: $400\div12\approx33.3$. **The capital doubles about ~33~ times in ~400~ years.**
   c. We break down $2^{33}$:

      $$\begin{align*} 2^{33} &= 2^{30}\times2^3 \\ &= \left(2^{10}\right)^3\times8 \end{align*}$$

      Now $2^{10}\approx1\,000$ and $1\,000^3=10^9$. **So $2^{33}$ is about $8\times10^9$, that is ~8~ billion.**

      We start with ~24~ dollars, and ~24*8=192~. **The capital in 2026 is about ~200~ billion dollars.** The calculated value was ~318~ billion. Both numbers are in the hundreds of billions: **the order of magnitude is right**. The estimate is too low because we rounded down several times.

4.
   a. Only the multiplier changes:

      $$\begin{align*} 24\times1.05^{400} &\approx 7.18\times10^9 \\ 24\times1.07^{400} &\approx 1.36\times10^{13} \end{align*}$$

      **At ~5~ %, the capital is about ~7~ billion dollars. At ~7~ %, it is about $13\,600$ billion.**

   b. The ~24~ dollars at the start are the same. So we divide the multipliers:

      $$\dfrac{1.07^{400}}{1.05^{400}}\approx1\,896$$

      **The capital is multiplied by about $1\,900$.** A small difference in the rate becomes enormous over a very long time.

5.
   a. Let ~a~ be the annual multiplier we want, with ~a>0~. We know that $1\,700$ billion is $1.7\times10^{12}$:

      $$\begin{align*} 24\times a^{400} &= 1.7\times10^{12} \\ a^{400} &= \dfrac{1.7\times10^{12}}{24} \\ a &= \left(\dfrac{1.7\times10^{12}}{24}\right)^{1/400} \end{align*}$$

      The calculator gives $a\approx1.06445$. **The rate would have to be about ~6.4~ % per year.**

   b. At ~6~ %, the investment gives ~318~ billion dollars, less than $1\,700$ billion. **The land is worth more.** At ~7~ %, the investment gives $13\,600$ billion. **Then the investment is worth more.** The result changes at around ~6.4~ %.
   c. Here are some possible reasons (two are enough):

      - no investment has earned a fixed rate for ~400~ years: there have been wars, bankruptcies and crises;
      - prices have risen a lot, and taxes would have had to be paid;
      - the land has also brought in rent, which the calculation leaves out.

      **Above all, the calculation shows the power of compound interest. It does not really tell us who got the better deal.**
