When the equation $ax^2+bx+c=0$ has two real solutions, their sum is $-\dfrac{b}{a}$ and their product is $\dfrac{c}{a}$: the coefficients tell us about the roots without working them out. This exercise extends this idea to cubics. From now on, ~a~, ~b~ and ~c~ are no longer coefficients: they are **the roots we are looking for**.

**Tool 1: comparing coefficients (assumed)**

If two polynomials are equal for every real number ~x~, then they have the same coefficients. For example, if $px^2+qx+r=3x^2-5$ for every real number ~x~, we write $3x^2-5=3x^2+0x-5$ and deduce that ~p=3~, ~q=0~ and ~r=-5~.

**Tool 2: factorising with three roots (assumed)**

A **root** of a polynomial is a number for which it is equal to zero. If a polynomial of the form $x^3+mx^2+nx+r$ has three distinct real roots ~a~, ~b~ and ~c~, then, for every real number ~x~:

$$x^3+mx^2+nx+r=(x-a)(x-b)(x-c)$$

For example, ~x^3-4x~ is zero for ~-2~, ~0~ and ~2~, so $x^3-4x=(x+2)\times x\times(x-2)$.

1. The link between coefficients and roots. Let ~a~, ~b~ and ~c~ be three real numbers.
   a. Expand $(x-a)(x-b)$, then prove that, for every real number ~x~:

      $$\begin{align*} &(x-a)(x-b)(x-c) \\ &= x^3-(a+b+c)x^2+(ab+bc+ca)x-abc \end{align*}$$

   b. Suppose that $x^3+mx^2+nx+r$ has three distinct roots ~a~, ~b~ and ~c~. Express $a+b+c$, $ab+bc+ca$ and $abc$ in terms of ~m~, ~n~ and ~r~.
   c. By writing $(a+b+c)^2=(a+b+c)(a+b+c)$, prove that:

      $$(a+b+c)^2=a^2+b^2+c^2+2(ab+bc+ca)$$

2. Finding three numbers. We are looking for three real numbers ~a~, ~b~ and ~c~ such that:

   $$\begin{align*} a+b+c &= 4 \\ ab+bc+ca &= 1 \\ abc &= -6 \end{align*}$$

   a. Prove that these three numbers are solutions of the equation ~x^3-4x^2+x+6=0~.
   b. Check that ~-1~ is a solution of this equation, then that $x^3-4x^2+x+6=(x+1)(x^2-5x+6)$ for every real number ~x~.
   c. Find the three numbers, then check the three conditions.
3. A cuboid. A cuboid has dimensions ~a~, ~b~ and ~c~, in centimetres. The total length of its ~12~ edges is $48\,\text{cm}$, its total surface area is $94\,\text{cm}^2$ and its volume is $60\,\text{cm}^3$. The figure is not to scale.

   ```figure
   fenetre: -0.5 ; 6.1 ; -0.5 ; 3.5
   description: A cuboid in perspective with dimensions a, b and c, and a space diagonal labelled d, dashed in orange.
   ---
   A = point(0, 0, visible=faux)
   B = point(4, 0, visible=faux)
   C = point(4, 2.6, visible=faux)
   D = point(0, 2.6, visible=faux)
   E = point(1.6, 0.6, visible=faux)
   F = point(5.6, 0.6, visible=faux)
   G = point(5.6, 3.2, visible=faux)
   H = point(1.6, 3.2, visible=faux)
   segment(A, B, couleur="bleu")
   segment(B, C, couleur="bleu")
   segment(C, D, couleur="bleu")
   segment(D, A, couleur="bleu")
   segment(B, F, couleur="bleu")
   segment(F, G, couleur="bleu")
   segment(G, C, couleur="bleu")
   segment(G, H, couleur="bleu")
   segment(H, D, couleur="bleu")
   segment(A, E, couleur="gris", trait="pointillé")
   segment(E, F, couleur="gris", trait="pointillé")
   segment(E, H, couleur="gris", trait="pointillé")
   segment(A, G, couleur="orange", trait="tirets")
   texte(2, -0.25, "a", couleur="bleu")
   texte(4.95, 0.1, "b", couleur="bleu")
   texte(5.85, 1.9, "c", couleur="bleu")
   texte(2.4, 1.7, "d", couleur="orange")
   ```

   a. Prove that $a+b+c=12$, $ab+bc+ca=47$ and $abc=60$.
   b. The length ~d~ of a space diagonal of the cuboid satisfies $d^2=a^2+b^2+c^2$ (Pythagoras' theorem used twice). Work out ~d~ without finding the dimensions, using question 1) c).
   c. Which cubic equation do the dimensions satisfy? Check that ~3~ is a solution, then find two real numbers ~p~ and ~q~ such that, for every real number ~x~:

      $$x^3-12x^2+47x-60=(x-3)(x^2+px+q)$$

      Expand the right-hand side and compare the coefficients.
   d. Find the dimensions of the cuboid. Use them to find the value of ~d~ again.
4. Roots we do not know how to work out. Let ~f(x)=x^3-3x+1~.
   a. Work out ~f(-2)~, ~f(-1)~, ~f(1)~ and ~f(2)~. We assume that the graph of ~f~ can be drawn without lifting the pencil: if ~f~ changes sign between two numbers, the graph crosses the ~x~-axis between these two numbers. Deduce that the equation ~f(x)=0~ has at least three distinct real solutions ~a~, ~b~ and ~c~, with ~a<b<c~.
   b. Using tool 2, explain why there are no others. Give $a+b+c$, $ab+bc+ca$ and $abc$ without working out ~a~, ~b~ and ~c~.
   c. Deduce the exact value of $a^2+b^2+c^2$.
   d. Explain why ~0~ is not a solution, then work out $\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}$ by writing the fractions over a common denominator.
   e. Explain why $a^3=3a-1$. Deduce the exact value of $a^3+b^3+c^3$.
   f. A calculator gives $a\approx-1.879$, $b\approx0.347$ and $c\approx1.532$. Check the results of questions c), d) and e).
