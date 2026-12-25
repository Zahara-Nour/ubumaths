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

1. Show that $\log(ab)=\log(a)+\log(b)$ for ~a>0~ and ~b>0~. Explain how these two rules make it possible to multiply two numbers ~a~ and ~b~ in $[1\,;10]$ when $ab\leqslant10$.
2. To calculate $4\times5$, the ~10~ of the sliding rule is placed opposite the ~4~ of the fixed rule. Why not place the ~1~ there? What number is read opposite the ~5~ of the sliding rule? How do we deduce the product?
3. Below the fixed rule, we want to engrave a second scale from which squares can be read: opposite each number ~x~ in $[1\,;10]$, we must read ~x^2~. At what distance from the mark ~1~ must a number ~y~ of this scale be engraved? How do we then read $\sqrt{50}$?
4. When reading a number ~x~, we are ~0.1~ mm too far to the right. Show that the relative error is the same everywhere on the rule, and give it as a percentage. What is the error near ~2~? Near ~9~?
