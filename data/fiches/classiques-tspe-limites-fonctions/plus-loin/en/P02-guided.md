Saying that ~f(x)~ "gets close" to one number as ~x~ "gets close" to another remains vague: how close? A precise definition was settled in the 19th century. It can be understood as a challenge between two players.

**The challenge.** Take the function ~p~ defined by ~p(x)=2x+1~. We claim that ~p(x)~ has limit ~3~ as ~x~ tends to ~1~.

- The first player does not believe it. They choose a **margin**, a strictly positive number, for example ~0.1~. They require ~p(x)~ to be less than ~0.1~ away from ~3~.
- The second player **then** replies with a **distance**, also strictly positive. They win if the requirement is met for all the values of ~x~ that are less than this distance away from ~1~.

The gap between ~p(x)~ and ~3~ is:

$$|p(x)-3|=|2x-2|=2|x-1|$$

This is twice the distance from ~x~ to ~1~. So the second player replies ~0.05~, half of the margin. If the first player chooses the margin ~0.001~, the second replies ~0.0005~. Whatever the margin, there is a winning reply: half of that margin. This is what "having limit ~3~" means.

**The symbols.** The margin is written $\epsilon$ ("epsilon") and the distance $\delta$ ("delta"). The inequality $|x-a|<\delta$ reads "the distance from ~x~ to ~a~ is less than $\delta$", that is, $a-\delta<x<a+\delta$.

**Definition.** Let ~f~ be a function whose domain contains numbers other than ~a~ that are as close to ~a~ as we like. The function ~f~ **has limit** $\ell$ **at** ~a~ if, for every $\epsilon>0$, there is a $\delta>0$ such that, for every ~x~ in the domain other than ~a~:

$$\text{if }|x-a|<\delta\text{, then }|f(x)-\ell|<\epsilon$$

The order matters: $\delta$ is chosen **after** $\epsilon$, and depends on $\epsilon$. However, the same $\delta$ must work for all the values of ~x~.

In the figure, the horizontal band contains the points whose ~y~-coordinate is less than $\epsilon$ away from $\ell$. The vertical band contains those whose ~x~-coordinate is less than $\delta$ away from ~a~. The second player has won: inside the vertical band, the whole curve lies in the horizontal band.

```figure
fenetre: -1.3 ; 4.6 ; -0.75 ; 4.3
taille: grande
description: An increasing curve, a horizontal band centred on ℓ, from ℓ − ε to ℓ + ε, and a vertical band centred on a, from a − δ to a + δ. Inside the vertical band, the curve stays within the horizontal band.
---
B1 = point(0, 1.2, visible=faux)
B2 = point(4.2, 1.2, visible=faux)
B3 = point(4.2, 2.8, visible=faux)
B4 = point(0, 2.8, visible=faux)
polygone(B1, B2, B3, B4, couleur="orange", remplissage="orange", opacite_fond=0.25)
V1 = point(1.4, 0, visible=faux)
V2 = point(2.6, 0, visible=faux)
V3 = point(2.6, 4, visible=faux)
V4 = point(1.4, 4, visible=faux)
polygone(V1, V2, V3, V4, couleur="cyan", remplissage="cyan", opacite_fond=0.25)
O1 = point(-0.2, 0, visible=faux)
O2 = point(4.5, 0, visible=faux)
O3 = point(0, -0.2, visible=faux)
O4 = point(0, 4.2, visible=faux)
segment(O1, O2, couleur="noir")
segment(O3, O4, couleur="noir")
L1 = point(0, 2, visible=faux)
L2 = point(2, 2, visible=faux)
L3 = point(2, 0, visible=faux)
segment(L1, L2, couleur="noir", trait="tirets")
segment(L2, L3, couleur="noir", trait="tirets")
C1 = point(-1, 6, visible=faux)
C2 = point(0, 1.1010, visible=faux)
C3 = point(3.3, 3.4490, visible=faux)
arc(C2, C1, C3, couleur="bleu")
texte(-0.65, 2, "ℓ", couleur="noir")
texte(-0.65, 2.8, "ℓ + ε", couleur="noir")
texte(-0.65, 1.2, "ℓ − ε", couleur="noir")
texte(2, -0.37, "a", couleur="noir")
texte(1.2, -0.4, "a − δ", couleur="noir")
texte(2.8, -0.4, "a + δ", couleur="noir")
```

**A model proof.** Let us prove that ~p~ has limit ~3~ at ~1~. Let $\epsilon>0$. Set $\delta=\dfrac{\epsilon}{2}$, which is strictly positive. If $|x-1|<\delta$, then $|p(x)-3|=2|x-1|<2\delta=\epsilon$. The definition is satisfied.

**Reminders.** For all real numbers ~r~ and ~t~, we have $|rt|=|r|\times|t|$ and $|r+t|\leqslant|r|+|t|$. This last inequality is called the **triangle inequality**.

1. **A linear function.** Let ~u(x)=3x-1~. We want to prove that ~u~ has limit ~5~ at ~2~.
   a. Express ~|u(x)-5|~ in terms of ~|x-2|~.
   b. The first player chooses $\epsilon=0.01$. Prove that the reply $\delta=0.003$ wins. Does the reply $\delta=0.005$ win? You may try ~x=2.004~.
   c. Let $\epsilon>0$ be any margin. Find a $\delta$ that works and write out the proof.
2. **The square function.** We want to prove that ~x^2~ has limit ~9~ as ~x~ tends to ~3~.
   a. Prove that, for every real number ~x~:

      $$|x^2-9|=|x-3|\times|x+3|$$

   b. The factor ~|x+3|~ changes with ~x~. Prove that, if ~|x-3|<1~, then ~|x+3|<7~.
   c. Let $\epsilon>0$. Choose for $\delta$ the smaller of the two numbers ~1~ and $\dfrac{\epsilon}{7}$, so that $\delta\leqslant1$ and $\delta\leqslant\dfrac{\epsilon}{7}$. Prove that, if $|x-3|<\delta$, then $|x^2-9|<\epsilon$. Conclude.
   d. A square plate is cut out, and its area must be less than ~0.07~ dm² away from ~9~ dm². What side length should be aimed for, and what precision on this length guarantees the result? Give it in millimetres.
3. **The square root function at ~0~.** Here, the domain contains only numbers $x\geqslant0$.
   a. The first player chooses $\epsilon=0.1$. For which values of ~x~ is $\sqrt{x}<0.1$? Deduce a winning reply.
   b. Prove, using the definition, that $\sqrt{x}$ has limit ~0~ as ~x~ tends to ~0~.
4. **A function with no limit.** Let ~s(x)=0~ if ~x<0~, and ~s(x)=1~ if $x\geqslant0$. Suppose that ~s~ has a limit $\ell$ at ~0~ and look for a contradiction. The first player chooses $\epsilon=\dfrac{1}{2}$; let $\delta>0$ be the reply given by the definition.
   a. Using the numbers $-\dfrac{\delta}{2}$ and $\dfrac{\delta}{2}$, prove that $|\ell|<\dfrac{1}{2}$ and $|1-\ell|<\dfrac{1}{2}$.
   b. By writing $1=\ell+(1-\ell)$, find a contradiction. Conclude.
5. **Only one possible limit.** Suppose that a function ~f~ has two different limits $\ell$ and $\ell'$ at ~a~, with $\ell<\ell'$. Choose $\epsilon=\dfrac{\ell'-\ell}{2}$.
   a. The definition gives a number $\delta_1$ for the limit $\ell$ and a number $\delta_2$ for the limit $\ell'$. Explain why there is an ~x~ in the domain, other than ~a~, such that $|f(x)-\ell|<\epsilon$ and $|f(x)-\ell'|<\epsilon$.
   b. Prove that $\ell'-\ell<2\epsilon$. Conclude.
6. **The limit of a sum.** Let ~f~ and ~g~ be two functions with the same domain, with limits $\ell$ and $m$ respectively at ~a~.
   a. Prove that, for every ~x~ in the domain:

      $$|(f(x)+g(x))-(\ell+m)|\leqslant|f(x)-\ell|+|g(x)-m|$$

   b. Let $\epsilon>0$. By applying the definition to each function with the margin $\dfrac{\epsilon}{2}$, prove that ~f+g~ has limit $\ell+m$ at ~a~.
7. **At $+\infty$.** Nothing is "less than $\delta$ away" from $+\infty$: the second player replies with a number $A$ to be exceeded. A function ~f~ has limit $\ell$ at $+\infty$ if, for every $\epsilon>0$, there is a number $A$ such that, for every ~x~ in the domain:

   $$\text{if }x>A\text{, then }|f(x)-\ell|<\epsilon$$

   For example, $\dfrac{1}{x}$ has limit ~0~: to the margin $\epsilon=0.01$, reply $A=100$; to any margin $\epsilon$, reply $A=\dfrac{1}{\epsilon}$. Now let $v(x)=\dfrac{2x+1}{x+3}$ for ~x>-3~.
   a. Prove that, for every ~x>-3~:

      $$v(x)-2=-\dfrac{5}{x+3}$$

   b. Deduce that $|v(x)-2|<\dfrac{5}{x}$ for every ~x>0~.
   c. Prove, using the definition, that ~v~ has limit ~2~ at $+\infty$. Which reply $A$ do we get for $\epsilon=0.001$?
