On these rules, distances are logarithms. Putting two distances end to end means adding logarithms, so multiplying the numbers.

1.
   a. We use $\ln(ab)=\ln(a)+\ln(b)$:

      $$\log(ab)=\dfrac{\ln(a)+\ln(b)}{\ln(10)}=\log(a)+\log(b)$$

      We multiply by ~25~: **~p(ab)=p(a)+p(b)~**.
   b. Since $\log(1)=0$ and $\log(10)=1$, **~p(1)=0~ and ~p(10)=25~**. Next, we write each number as a product:

      $$\begin{align*} p(4) &= 2p(2)\approx15.05 \\ p(5) &= p(10)-p(2)\approx17.47 \\ p(6) &= p(2)+p(3)\approx19.45 \\ p(8) &= 3p(2)\approx22.58 \\ p(9) &= 2p(3)\approx23.86 \end{align*}$$

      The second line comes from ~10=2*5~, so ~p(10)=p(2)+p(5)~. **Only ~p(7)~ is missing**; it must be calculated separately: $p(7)=25\log(7)\approx21.13$.
   c. We have $p(x)=\dfrac{25}{\ln(10)}\ln(x)$, so **$p'(x)=\dfrac{25}{x\ln(10)}$**. This derivative is strictly positive and strictly decreasing on $[1\,;10]$: the function ~p~ increases, but more and more slowly.

      We can also see it on the gap between two neighbouring integers:

      $$p(n+1)-p(n)=25\log\left(1+\dfrac{1}{n}\right)$$

      When ~n~ increases, $1+\dfrac{1}{n}$ decreases, so its logarithm does too. **The marks get closer and closer together.**

2.
   a. The ~1~ of the sliding rule is at distance ~p(a)~ from the ~1~ of the fixed rule. The ~b~ of the sliding rule is at distance ~p(b)~ from its ~1~. So it is at distance ~p(a)+p(b)=p(ab)~ from the ~1~ of the fixed rule. If $ab\leqslant10$, this is the position of the number ~ab~: **we read ~ab~ opposite ~b~**.

      **For $3\times2$**, we place the sliding ~1~ opposite the fixed ~3~; opposite the sliding ~2~, we read ~6~.
   b. $4\times5=20$ exceeds ~10~: the ~5~ of the sliding rule is **beyond the end of the fixed rule**, and nothing can be read.

      When the sliding ~10~ is opposite the fixed ~4~, the sliding ~1~ is at distance ~p(4)-25~ from the fixed ~1~ (a negative distance: it sticks out on the left). So the sliding ~5~ is at distance:

      $$\begin{align*} p(4)-25+p(5) &= 25\left(\log(4\times5)-\log(10)\right) \\ &= 25\log\left(\dfrac{4\times5}{10}\right)=p(2) \end{align*}$$

      **We read ~2~.** This is the product divided by ~10~: we multiply by ~10~ and find $4\times5=20$. It is up to the user to place the decimal point.

      ```figure
      fenetre: -4.68 ; 10.7 ; -1.9 ; 2.1
      taille: grande
      description: The 10 of the sliding rule is opposite the 4 of the fixed rule. The 5 of the sliding rule is opposite the 2 of the fixed rule.
      ---
      segment(point(-0.55, 0, visible=faux), point(10.55, 0, visible=faux), couleur="bleu")
      segment(point(-0.55, -1.1, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
      segment(point(-0.55, 0, visible=faux), point(-0.55, -1.1, visible=faux), couleur="bleu")
      segment(point(10.55, 0, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
      segment(point(0, 0, visible=faux), point(0, -0.45, visible=faux), couleur="bleu")
      texte(0, -0.75, "1", couleur="bleu")
      segment(point(3.01, 0, visible=faux), point(3.01, -0.45, visible=faux), couleur="bleu")
      texte(3.01, -0.75, "2", couleur="bleu")
      segment(point(4.771, 0, visible=faux), point(4.771, -0.45, visible=faux), couleur="bleu")
      texte(4.771, -0.75, "3", couleur="bleu")
      segment(point(6.021, 0, visible=faux), point(6.021, -0.45, visible=faux), couleur="bleu")
      texte(6.021, -0.75, "4", couleur="bleu")
      segment(point(6.99, 0, visible=faux), point(6.99, -0.45, visible=faux), couleur="bleu")
      texte(6.99, -0.75, "5", couleur="bleu")
      segment(point(7.782, 0, visible=faux), point(7.782, -0.45, visible=faux), couleur="bleu")
      texte(7.782, -0.75, "6", couleur="bleu")
      segment(point(8.451, 0, visible=faux), point(8.451, -0.45, visible=faux), couleur="bleu")
      texte(8.451, -0.75, "7", couleur="bleu")
      segment(point(9.031, 0, visible=faux), point(9.031, -0.45, visible=faux), couleur="bleu")
      texte(9.031, -0.75, "8", couleur="bleu")
      segment(point(9.542, 0, visible=faux), point(9.542, -0.45, visible=faux), couleur="bleu")
      texte(9.542, -0.75, "9", couleur="bleu")
      segment(point(10, 0, visible=faux), point(10, -0.45, visible=faux), couleur="bleu")
      texte(10.18, -0.75, "10", couleur="bleu")
      segment(point(-4.529, 0.08, visible=faux), point(6.571, 0.08, visible=faux), couleur="rouge")
      segment(point(-4.529, 1.18, visible=faux), point(6.571, 1.18, visible=faux), couleur="rouge")
      segment(point(-4.529, 0.08, visible=faux), point(-4.529, 1.18, visible=faux), couleur="rouge")
      segment(point(6.571, 0.08, visible=faux), point(6.571, 1.18, visible=faux), couleur="rouge")
      segment(point(-3.979, 0.08, visible=faux), point(-3.979, 0.53, visible=faux), couleur="rouge")
      texte(-3.979, 0.83, "1", couleur="rouge")
      segment(point(-0.969, 0.08, visible=faux), point(-0.969, 0.53, visible=faux), couleur="rouge")
      texte(-0.969, 0.83, "2", couleur="rouge")
      segment(point(0.792, 0.08, visible=faux), point(0.792, 0.53, visible=faux), couleur="rouge")
      texte(0.792, 0.83, "3", couleur="rouge")
      segment(point(2.041, 0.08, visible=faux), point(2.041, 0.53, visible=faux), couleur="rouge")
      texte(2.041, 0.83, "4", couleur="rouge")
      segment(point(3.01, 0.08, visible=faux), point(3.01, 0.53, visible=faux), couleur="rouge")
      texte(3.01, 0.83, "5", couleur="rouge")
      segment(point(3.802, 0.08, visible=faux), point(3.802, 0.53, visible=faux), couleur="rouge")
      texte(3.802, 0.83, "6", couleur="rouge")
      segment(point(4.472, 0.08, visible=faux), point(4.472, 0.53, visible=faux), couleur="rouge")
      texte(4.472, 0.83, "7", couleur="rouge")
      segment(point(5.051, 0.08, visible=faux), point(5.051, 0.53, visible=faux), couleur="rouge")
      texte(5.051, 0.83, "8", couleur="rouge")
      segment(point(5.563, 0.08, visible=faux), point(5.563, 0.53, visible=faux), couleur="rouge")
      texte(5.563, 0.83, "9", couleur="rouge")
      segment(point(6.021, 0.08, visible=faux), point(6.021, 0.53, visible=faux), couleur="rouge")
      texte(6.201, 0.83, "10", couleur="rouge")
      segment(point(3.01, -0.45, visible=faux), point(3.01, 0.53, visible=faux), couleur="orange", epaisseur=4)
      segment(point(6.021, -0.45, visible=faux), point(6.021, 0.53, visible=faux), couleur="orange", epaisseur=4)
      texte(5, -1.6, "fixed rule", couleur="bleu")
      texte(1.021, 1.7, "sliding rule", couleur="rouge")
      ```

3.
   a. Let ~x~ be the required number. From question 2) a), the sliding ~5~ is opposite ~5x~, so ~5x=8~. **We read ~1.6~, which is the quotient $\dfrac{8}{5}$.** To divide, we subtract distances.
   b. Let ~x~ be in $[1\,;10]$. Then ~x^2~ is in $[1\,;100]$. On the second scale, it is at distance $12.5\log(x^2)=12.5\times2\log(x)=25\log(x)$. This is ~p(x)~: **~x^2~ is indeed opposite ~x~**.
   c. We look for the number ~x~ whose square is ~50~. **We find ~50~ on the second scale and read, opposite it, the number of the first**: about ~7.07~.

4.
   a. $0.1$ mm is equal to ~0.01~ cm. So we read the number ~y~ engraved at distance ~p(x)+0.01~:

      $$\begin{align*} 25\log(y) &= 25\log(x)+0.01 \\ \log(y)-\log(x) &= 0.0004 \\ \ln\left(\dfrac{y}{x}\right) &= 0.0004\ln(10) \end{align*}$$

      We take the exponential: $\dfrac{y}{x}=\mathrm{e}^{0.0004\ln(10)}=10^{0.0004}$. **We read $y=x\times10^{0.0004}$.**
   b. The relative error is:

      $$\dfrac{y-x}{x}=10^{0.0004}-1\approx0.00092$$

      **It is about ~0.09~%, and it is the same everywhere on the rule**, since it does not depend on ~x~.
   c. Near ~2~, the error is $2\times0.00092\approx0.0018$. Near ~9~, it is $9\times0.00092\approx0.0083$. **The error is greater near ~9~, but in the same proportion as the number read.**
