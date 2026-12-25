Before calculators, engineers multiplied by sliding two rules against each other. For ~x>0~, we define $\log(x)=\dfrac{\ln(x)}{\ln(10)}$: this is the **common logarithm**, or logarithm to base 10, of ~x~. For every real number ~y~, we define $10^y=\mathrm{e}^{y\ln(10)}$.

On a rule ~25~ cm long, each number ~x~ in $[1\,;10]$ is engraved at distance $p(x)=25\log(x)$ from the mark ~1~, in centimetres. A **slide rule** is made of two rules graduated in this way: one is fixed; the other, the sliding rule, moves along it. In the figure, the ~1~ of the sliding rule is opposite the ~2~ of the fixed rule.

```figure
fenetre: -0.7 ; 13.71 ; -1.9 ; 2.1
taille: grande
description: Two rules touching along an edge, each graduated from 1 to 10 with marks that get closer and closer together. The 1 of the sliding rule, on top, is opposite the 2 of the fixed rule, below.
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
segment(point(2.46, 0.08, visible=faux), point(13.56, 0.08, visible=faux), couleur="rouge")
segment(point(2.46, 1.18, visible=faux), point(13.56, 1.18, visible=faux), couleur="rouge")
segment(point(2.46, 0.08, visible=faux), point(2.46, 1.18, visible=faux), couleur="rouge")
segment(point(13.56, 0.08, visible=faux), point(13.56, 1.18, visible=faux), couleur="rouge")
segment(point(3.01, 0.08, visible=faux), point(3.01, 0.53, visible=faux), couleur="rouge")
texte(3.01, 0.83, "1", couleur="rouge")
segment(point(6.021, 0.08, visible=faux), point(6.021, 0.53, visible=faux), couleur="rouge")
texte(6.021, 0.83, "2", couleur="rouge")
segment(point(7.782, 0.08, visible=faux), point(7.782, 0.53, visible=faux), couleur="rouge")
texte(7.782, 0.83, "3", couleur="rouge")
segment(point(9.031, 0.08, visible=faux), point(9.031, 0.53, visible=faux), couleur="rouge")
texte(9.031, 0.83, "4", couleur="rouge")
segment(point(10, 0.08, visible=faux), point(10, 0.53, visible=faux), couleur="rouge")
texte(10, 0.83, "5", couleur="rouge")
segment(point(10.792, 0.08, visible=faux), point(10.792, 0.53, visible=faux), couleur="rouge")
texte(10.792, 0.83, "6", couleur="rouge")
segment(point(11.461, 0.08, visible=faux), point(11.461, 0.53, visible=faux), couleur="rouge")
texte(11.461, 0.83, "7", couleur="rouge")
segment(point(12.041, 0.08, visible=faux), point(12.041, 0.53, visible=faux), couleur="rouge")
texte(12.041, 0.83, "8", couleur="rouge")
segment(point(12.553, 0.08, visible=faux), point(12.553, 0.53, visible=faux), couleur="rouge")
texte(12.553, 0.83, "9", couleur="rouge")
segment(point(13.01, 0.08, visible=faux), point(13.01, 0.53, visible=faux), couleur="rouge")
texte(13.19, 0.83, "10", couleur="rouge")
texte(5, -1.6, "fixed rule", couleur="bleu")
texte(8.01, 1.7, "sliding rule", couleur="rouge")
```

1. Engraving the rule.
   a. Show that $\log(ab)=\log(a)+\log(b)$ for ~a>0~ and ~b>0~. Deduce that ~p(ab)=p(a)+p(b)~ when ~a~, ~b~ and ~ab~ are in $[1\,;10]$.
   b. Calculate ~p(1)~ and ~p(10)~. Without calculating any other logarithm, use $p(2)\approx7.526$ and $p(3)\approx11.928$ to find ~p(4)~, ~p(5)~, ~p(6)~, ~p(8)~ and ~p(9)~, to the nearest hundredth. What is missing to engrave all the integers from ~1~ to ~10~?
   c. Calculate $p'(x)$. Why do the marks get closer together as we move along the rule?
2. Multiplying. Let ~a~ and ~b~ be two numbers in $[1\,;10]$.
   a. The ~1~ of the sliding rule is placed opposite the ~a~ of the fixed rule. Show that, if $ab\leqslant10$, the product ~ab~ is read on the fixed rule, opposite the ~b~ of the sliding rule. How do we calculate $3\times2$?
   b. What happens for $4\times5$? The ~10~ of the sliding rule is then placed opposite the ~4~ of the fixed rule. What number is read opposite the ~5~ of the sliding rule? Conclude.
3. Dividing and finding a square root.
   a. The ~5~ of the sliding rule is placed opposite the ~8~ of the fixed rule. What number of the fixed rule is opposite the ~1~ of the sliding rule?
   b. Below the fixed rule, we engrave a second scale, with the same length and the same origin, which carries the numbers from ~1~ to ~100~: on it, the number ~x~ is at distance $12.5\log(x)$ from the mark ~1~. Show that, opposite a number ~x~ of the first scale, we read ~x^2~ on the second.
   c. How do we read $\sqrt{50}$?
4. Accuracy. We want to read the number ~x~, but we are ~0.1~ mm too far to the right.
   a. Show that we read the number $x\times10^{0.0004}$.
   b. Deduce the relative error, as a percentage. Does it depend on the position along the rule?
   c. What is the reading error near ~2~? Near ~9~?
