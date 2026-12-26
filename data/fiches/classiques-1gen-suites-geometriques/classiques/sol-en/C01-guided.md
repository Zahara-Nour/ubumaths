The idea: with each fold, the thickness doubles. At first, this does not seem much. But repeated doubling very quickly gives huge numbers.

1.
   a. With each fold, the thickness is multiplied by ~2~. **We find ~u(1)=0.2~, ~u(2)=0.4~ and ~u(3)=0.8~.**
   b. We go from one term to the next by always multiplying by ~2~. **The sequence ~u~ is geometric, with common ratio ~2~.** Its terms are strictly positive and its common ratio is greater than ~1~: **it is increasing**.
   c. The first term is ~u(0)=0.1~. After ~n~ folds, we have multiplied by ~2~ a total of ~n~ times. **So $u(n)=0.1\times2^n$.**

2.
   a. $2^{10}=1\,024$. **Ten folds multiply the thickness by about $1\,000$.**
   b. We start from ~0.1~ mm and multiply by $1\,000$ every ten folds.

      - After ~10~ folds: about ~100~ mm, that is **~10~ cm**.
      - After ~20~ folds: about $100\,000$ mm, that is **~100~ m**.
      - After ~30~ folds: about $100\,000\,000$ mm, that is **~100~ km**.

   c. $u(20)=0.1\times2^{20}=104\,857.6$. The thickness is $104\,857.6$ mm, **or about ~105~ m**. The order of magnitude, ~100~ m, was right.

3. The sequence ~u~ is increasing. So we only need to find two consecutive terms, one on each side of the height we want.
   a. With a calculator, $u(21)\approx209\,715$ and $u(22)\approx419\,430$. So $u(21)<330\,000$ and $u(22)>330\,000$. The thickness is about ~210~ m after ~21~ folds and ~419~ m after ~22~ folds. **It takes ~22~ folds to exceed the Eiffel Tower.**
   b. $8\,849$ m is equal to $8\,849\,000$ mm. With a calculator, $u(26)\approx6\,710\,886$ and $u(27)\approx13\,421\,773$. So $u(26)<8\,849\,000$ and $u(27)>8\,849\,000$. The thickness is about $6\,711$ m after ~26~ folds and $13\,422$ m after ~27~ folds. **It takes ~27~ folds to exceed Mount Everest.**
   c. With a calculator, $u(41)\approx2.199\times10^{11}$ and $u(42)\approx4.398\times10^{11}$. So $u(41)<3.844\times10^{11}$ and $u(42)>3.844\times10^{11}$. The thickness is about $219\,902$ km after ~41~ folds and $439\,805$ km after ~42~ folds. **It takes ~42~ folds to go beyond the Moon.**

      After ~41~ folds, we are only a little more than halfway there. The last fold does all the rest!

4.
   a. With each fold, the area is divided by ~2~: we go from one term to the next by always multiplying by ~0.5~. **The sequence ~v~ is geometric, with common ratio ~0.5~.** Its terms are strictly positive and its common ratio is less than ~1~: **it is decreasing**. Its first term is ~v(0)=623.7~. **So $v(n)=623.7\times0.5^n$.**
   b. After ~7~ folds:

      $$\begin{align*} v(7) &= 623.7\times0.5^7\approx4.9 \\ u(7) &= 0.1\times2^7=12.8 \end{align*}$$

      **The area is about ~4.9~ cm² and the thickness is ~12.8~ mm.**

      After ~10~ folds:

      $$\begin{align*} v(10) &= 623.7\times0.5^{10}\approx0.6 \\ u(10) &= 0.1\times2^{10}=102.4 \end{align*}$$

      **The area is about ~0.6~ cm² and the thickness is ~102.4~ mm, or about ~10.2~ cm.**

   c. After ~10~ folds, the sheet would be smaller than a square with sides of ~1~ cm, and ~10~ cm high. **There is nothing left to fold: the sheet is far too small and far too thick.** The calculation is still correct, but it describes an imaginary sheet.

      In 2002, the American Britney Gallivan, then a high school student, managed ~12~ folds with a very long strip of paper. With paper ~0.1~ mm thick, this would give $u(12)=0.1\times2^{12}=409.6$ mm, or a thickness of about ~41~ cm.
