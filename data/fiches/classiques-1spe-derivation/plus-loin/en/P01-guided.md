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

**A new tool.** The journey time contains square roots such as $\sqrt{x^2+100}$. To differentiate them, we use the following property, which is proved in question 1).

If ~u~ is a differentiable and **strictly positive** function on an interval, then the function $\sqrt{u}$, which maps ~x~ to $\sqrt{u(x)}$, is differentiable on this interval and:

$$\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$$

We work out ~u(x)~, then take the square root of the result: $\sqrt{u}$ is called a **composite function**. In the final year, you learn how to differentiate all composite functions; this property is a special case.

1. The tool.
   a. Let ~x~ and ~x+h~ be two numbers in the interval, with $h\neq0$. By multiplying the numerator and the denominator by $\sqrt{u(x+h)}+\sqrt{u(x)}$, prove that:

      $$\begin{align*} &\dfrac{\sqrt{u(x+h)}-\sqrt{u(x)}}{h} \\ &=\dfrac{u(x+h)-u(x)}{h}\times\dfrac{1}{\sqrt{u(x+h)}+\sqrt{u(x)}} \end{align*}$$

   b. We assume that, as ~h~ gets close to ~0~, $\sqrt{u(x+h)}$ gets close to $\sqrt{u(x)}$. Which numbers do the two factors of the product above get close to? Deduce the property.
   c. Practice: let ~f~ be the function defined on $\mathbb{R}$ by $f(x)=\sqrt{x^2+1}$. What is the function ~u~ here? Check that it is strictly positive, then work out ~f'(x)~.
2. The journey time.
   a. Express the distances $ME$ and $EN$ in terms of ~x~.
   b. Explain why the journey time, in seconds, is:

      $$t(x)=\dfrac{\sqrt{x^2+100}}{4.8}+\dfrac{\sqrt{(39-x)^2+1296}}{2}$$

   c. Work out the journey time, to two decimal places, if the lifeguard swims as little as possible (~x=39~).
   d. When $E$ lies on the line segment $[MN]$, triangles $MHE$ and $NKE$ are similar. Deduce that $x=\dfrac{390}{46}$, then work out the journey time along the straight line, to two decimal places.
3. The quickest path.
   a. Expand ~(39-x)^2+1296~, then differentiate this expression and factorise the result by ~-2~. Hence prove that, for every ~x~ in $[0\,;39]$:

      $$t'(x)=\dfrac{x}{4.8\sqrt{x^2+100}}-\dfrac{39-x}{2\sqrt{(39-x)^2+1296}}$$

   b. Check that, for ~x>0~, $\dfrac{x}{\sqrt{x^2+100}}=\dfrac{1}{\sqrt{1+\dfrac{100}{x^2}}}$. As ~x~ increases, how does $\dfrac{100}{x^2}$ vary? Deduce that this quotient increases with ~x~ on $[0\,;39]$.
   c. Explain in the same way why $\dfrac{39-x}{\sqrt{(39-x)^2+1296}}$ decreases as ~x~ increases. Deduce that the function $t'$ is strictly increasing on $[0\,;39]$.
   d. Work out $t'(24)$. Deduce the sign of $t'(x)$, the variation table of ~t~, the best entry point and the minimum journey time.
4. A law of physics. Let ~i~ be the angle between $[EM]$ and the perpendicular to the shoreline, and ~r~ the angle between $[EN]$ and this perpendicular.
   a. In the right-angled triangles $MHE$ and $NKE$, express $\sin i$ and $\sin r$ in terms of ~x~.
   b. Let $v_1=4.8$ and $v_2=2$ be the two speeds. Prove that $t'(x)=0$ is equivalent to $\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$. Check this equality for ~x=24~.
   c. Light behaves like the lifeguard: to go from one point to another, it follows the quickest path (**Fermat's principle**, assumed). It therefore satisfies the same equality, called **Snell's law**. When light passes from air into water, $\dfrac{v_1}{v_2}\approx1.33$. Work out ~r~, to the nearest degree, for $i=30^\circ$.
