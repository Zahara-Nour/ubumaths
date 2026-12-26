The idea: with each fold, the thickness doubles. At first, this does not seem much. But repeated doubling very quickly gives huge numbers.

1. We go from one term to the next by always multiplying by ~2~. **The sequence ~u~ is geometric, with common ratio ~2~.** Its first term is ~u(0)=0.1~. **So $u(n)=0.1\times2^n$.**

2. $2^{10}=1\,024$: ten folds multiply the thickness by about $1\,000$.

   After ~10~ folds, the thickness is about ~100~ mm, **that is ~10~ cm**. After ~20~ folds, it is another $1\,000$ times greater: about $100\,000$ mm, **that is ~100~ m**.

3. The sequence ~u~ is increasing, because its terms are strictly positive and its common ratio ~2~ is greater than ~1~. So we only need to find two consecutive terms, one on each side of the length we want.
   a. $8\,849$ m is equal to $8\,849\,000$ mm. With a calculator, $u(26)\approx6\,710\,886$ and $u(27)\approx13\,421\,773$. So $u(26)<8\,849\,000$ and $u(27)>8\,849\,000$. **It takes ~27~ folds to exceed Mount Everest.** The thickness then goes from about $6\,711$ m to $13\,422$ m.
   b. $384\,400$ km is equal to $384\,400\times10^6=3.844\times10^{11}$ mm. With a calculator, $u(41)\approx2.199\times10^{11}$ and $u(42)\approx4.398\times10^{11}$. So $u(41)<3.844\times10^{11}$ and $u(42)>3.844\times10^{11}$. **It takes ~42~ folds to go beyond the Moon.**

      After ~41~ folds, the thickness is about $219\,902$ km: we are only a little more than halfway there. The last fold does all the rest!

4.
   a. The area of the A4 sheet is $21\times29.7=623.7$ cm²: ~v(0)=623.7~. With each fold, the area is divided by ~2~: we go from one term to the next by always multiplying by ~0.5~. The sequence ~v~ is geometric, with common ratio ~0.5~. **So $v(n)=623.7\times0.5^n$.**
   b. After ~10~ folds:

      $$\begin{align*} v(10) &= 623.7\times0.5^{10}\approx0.6 \\ u(10) &= 0.1\times2^{10}=102.4 \end{align*}$$

      **The area would be about ~0.6~ cm² and the thickness ~102.4~ mm, or about ~10.2~ cm.** The sheet would be smaller than a square with sides of ~1~ cm, and ~10~ cm high. **So a real sheet cannot be folded as many times as you like: it becomes too small and too thick.**

      In 2002, the American Britney Gallivan, then a high school student, managed ~12~ folds with a very long strip of paper. With paper ~0.1~ mm thick, this would give $u(12)=0.1\times2^{12}=409.6$ mm, or a thickness of about ~41~ cm.
