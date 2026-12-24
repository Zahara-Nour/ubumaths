A lifeguard $M$ is on the sand, ~10~ m from the shoreline. A swimmer in trouble, $N$, is in the water, ~36~ m from the shoreline and ~39~ m further along it. The shoreline is assumed to be straight. The lifeguard runs at ~4.8~ m/s on the sand and swims, with flippers, at ~2~ m/s. At which point $E$ of the shoreline should the lifeguard enter the water to arrive as quickly as possible?

Let $H$ and $K$ be the points of the shoreline closest to $M$ and to $N$, and let ~x~ be the distance $HE$, in metres, with ~0<=x<=39~. The dashed line through $E$ is the perpendicular to the shoreline.

```figure
fenetre: -8 ; 45 ; -41 ; 16
taille: grande
description: Bird's-eye view. Sand at the top, water at the bottom, separated by the shoreline (HK). The path goes from M, on the sand, to E, on the shoreline, then to N, in the water. At E, the perpendicular to the shoreline is dashed; it makes angle i with [EM] and angle r with [EN].
---
W1 = point(-7, 0, visible=faux)
W2 = point(44, 0, visible=faux)
W3 = point(44, -40, visible=faux)
W4 = point(-7, -40, visible=faux)
polygone(W1, W2, W3, W4, couleur="cyan", remplissage="cyan")
H = point(0, 0, visible=faux)
M = point(0, 10, visible=faux)
K = point(39, 0, visible=faux)
N = point(39, -36, visible=faux)
E = point(15, 0, visible=faux)
P = point(15, 13, visible=faux)
Q = point(15, -17, visible=faux)
segment(W1, W2, couleur="noir")
segment(M, H, couleur="noir", trait="tirets")
segment(K, N, couleur="noir", trait="tirets")
segment(P, Q, couleur="noir", trait="tirets")
segment(M, E, couleur="orange")
segment(E, N, couleur="orange")
angle(M, E, P)
angle(Q, E, N)
texte(-2, 11.5, "M", couleur="noir")
texte(-2, -2.5, "H", couleur="noir")
texte(12.6, -2.5, "E", couleur="noir")
texte(41.3, 2.5, "K", couleur="noir")
texte(41.3, -37, "N", couleur="noir")
texte(-4, 5, "10 m", couleur="noir")
texte(35, -15, "36 m", couleur="noir")
texte(6, 2, "x", couleur="noir")
texte(27, 2.5, "39 − x", couleur="noir")
texte(11.8, 7, "i", couleur="noir")
texte(17.8, -9.5, "r", couleur="noir")
texte(27, 12, "Sand", couleur="orange")
texte(3, -30, "Water", couleur="bleu")
```

**A new tool.** To differentiate a square root such as $\sqrt{x^2+100}$, we use the following property, which is proved in question 1). If ~u~ is a differentiable and **strictly positive** function on an interval, then the function $\sqrt{u}$, which maps ~x~ to $\sqrt{u(x)}$, is differentiable on this interval and:

$$\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$$

We work out ~u(x)~, then take the square root of the result: $\sqrt{u}$ is called a **composite function**. In the final year, you learn how to differentiate all composite functions.

**Example.** Let $f(x)=\sqrt{x^2+1}$, for every real number ~x~. Here ~u(x)=x^2+1~, which is strictly positive, and ~u'(x)=2x~. So:

$$f'(x)=\dfrac{2x}{2\sqrt{x^2+1}}=\dfrac{x}{\sqrt{x^2+1}}$$

1. Prove the property. Write down the rate of change of $\sqrt{u}$ between ~x~ and ~x+h~, multiply its numerator and its denominator by $\sqrt{u(x+h)}+\sqrt{u(x)}$, and assume that $\sqrt{u(x+h)}$ gets close to $\sqrt{u(x)}$ as ~h~ gets close to ~0~.
2. Express the journey time ~t(x)~, in seconds, in terms of ~x~. Work out this time, to two decimal places, when the path is a straight line, then when the distance swum is as short as possible.
3. Work out $t'(x)$, then $t'(24)$. Prove that $t'$ is strictly increasing on $[0\,;39]$; you may check that $\dfrac{x}{\sqrt{x^2+100}}=\dfrac{1}{\sqrt{1+\dfrac{100}{x^2}}}$ for ~x>0~. Deduce the best entry point and the minimum journey time.
4. Let ~i~ be the angle between $[EM]$ and the perpendicular to the shoreline, ~r~ the angle between $[EN]$ and this perpendicular, $v_1$ the speed on the sand and $v_2$ the speed in the water. Prove that $t'(x)=0$ is equivalent to $\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$. Light also follows the quickest path (**Fermat's principle**, assumed): it therefore satisfies this equality, called **Snell's law**. When light passes from air into water, $\dfrac{v_1}{v_2}\approx1.33$. Work out ~r~, to the nearest degree, for $i=30^\circ$.
