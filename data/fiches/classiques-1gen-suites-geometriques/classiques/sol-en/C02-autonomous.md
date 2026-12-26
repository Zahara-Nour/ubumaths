The idea: the area doubles every day. So the day before, it was half as large. To answer, we go back in time.

1. At the end of the 30th day, the lake is covered. The day before, the area was half as large. **The water lily covers half of the lake at the end of the 29th day.** People often answer "the 15th day", because they imagine that the area grows by the same amount every day. This is not the case here: it doubles.

2.
   a. When we go back one day, the area is divided by ~2~: we go from one term to the next by always multiplying by ~0.5~. **The sequence ~v~ is geometric, with common ratio ~0.5~.** Its first term is ~v(0)=1~. **So $v(k)=0.5^k$.**
   b. The sequence ~v~ is decreasing, because its terms are strictly positive and its common ratio ~0.5~ is less than ~1~. With a calculator, $v(6)\approx0.0156$ and $v(7)\approx0.0078$. So $v(6)>0.01$ and $v(7)<0.01$.

      Seven days before the 30th is the 23rd day: the water lily covers about ~0.8~ % of the lake. The next day, it covers about ~1.6~ %. **It exceeds ~1~ % of the lake for the first time at the end of the 24th day.**

      For ~23~ days, the water lily goes almost unnoticed. One week later, it covers the whole lake!

      ```courbe
      x: 21 ; 31
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = day ; y = lake covered (%)
      w(n) = 100*0.5^(30-n) pour n de 22 à 30   bleu
      taille: moyenne
      description: Nine separate points that go up faster and faster: (22 ; 0.39), (23 ; 0.78), (24 ; 1.56), (25 ; 3.13), (26 ; 6.25), (27 ; 12.5), (28 ; 25), (29 ; 50) and (30 ; 100).
      ```

3.
   a. With two water lilies at the start, the area is twice as large every day as in the riddle. It is like being one day ahead. **The lake is covered at the end of the 29th day.**
   b. At the end of the 30th day, the water lily covers one thousandth of the lake. Its area must still be multiplied by $1\,000$. So we look for a power of ~2~:

      $$\begin{align*} 2^9 &= 512<1\,000 \\ 2^{10} &= 1\,024>1\,000 \end{align*}$$

      Nine more days are not enough, ten days are enough. **The lake becomes fully covered during the 40th day.** A lake $1\,000$ times as large only gives ~10~ more days.

4.
   a. Doubling means multiplying by ~2~. Taking away ~40~ % means keeping ~60~ %, so multiplying by ~0.6~. And $2\times0.6=1.2$. **From one evening to the next, the area is multiplied by ~1.2~: the water lily still gains ~20~ % per day.** It will cover the lake in the end.
   b. Taking away ~60~ % means multiplying by ~0.4~. And $2\times0.4=0.8$. **From one evening to the next, the area is multiplied by ~0.8~: the water lily loses ~20~ % per day.** This time, it shrinks.
   c. We must take away every evening what has grown during the day, that is half: $2\times0.5=1$. **We must pull out ~50~ % of the area every evening.**
