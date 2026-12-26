A property that depends on an integer ~n~ cannot be checked one value at a time: there are infinitely many values. **Proof by induction** proves it for all of them at once, in two steps.

- **Base case**: check that the property is true for the first value.
- **Inductive step**: assume that it is true for some value ~n~ (this is the **induction hypothesis**) and prove that it is then true for ~n+1~.

The conclusion is that the property is true for every value from the first one onwards. Think of a line of dominoes: if the first one falls, and if each falling domino knocks over the next one, then they all fall.

```figure
fenetre: -0.6 ; 6.6 ; -0.2 ; 2
description: A line of seven dominoes; the first three are leaning, each resting on the next one, and the others are still standing.
---
P1 = point(-0.115, 0.222, visible=faux)
P2 = point(0.000, 0.000, visible=faux)
P3 = point(1.509, 0.783, visible=faux)
P4 = point(1.394, 1.005, visible=faux)
polygone(P1, P2, P3, P4, couleur="orange", remplissage="orange")
P5 = point(0.835, 0.187, visible=faux)
P6 = point(1.000, 0.000, visible=faux)
P7 = point(2.274, 1.125, visible=faux)
P8 = point(2.109, 1.312, visible=faux)
polygone(P5, P6, P7, P8, couleur="orange", remplissage="orange")
P9 = point(1.776, 0.110, visible=faux)
P10 = point(2.000, 0.000, visible=faux)
P11 = point(2.750, 1.526, visible=faux)
P12 = point(2.526, 1.636, visible=faux)
polygone(P9, P10, P11, P12, couleur="orange", remplissage="orange")
P13 = point(2.750, 0.000, visible=faux)
P14 = point(3.000, 0.000, visible=faux)
P15 = point(3.000, 1.700, visible=faux)
P16 = point(2.750, 1.700, visible=faux)
polygone(P13, P14, P15, P16, couleur="bleu", remplissage="bleu")
P17 = point(3.750, 0.000, visible=faux)
P18 = point(4.000, 0.000, visible=faux)
P19 = point(4.000, 1.700, visible=faux)
P20 = point(3.750, 1.700, visible=faux)
polygone(P17, P18, P19, P20, couleur="bleu", remplissage="bleu")
P21 = point(4.750, 0.000, visible=faux)
P22 = point(5.000, 0.000, visible=faux)
P23 = point(5.000, 1.700, visible=faux)
P24 = point(4.750, 1.700, visible=faux)
polygone(P21, P22, P23, P24, couleur="bleu", remplissage="bleu")
P25 = point(5.750, 0.000, visible=faux)
P26 = point(6.000, 0.000, visible=faux)
P27 = point(6.000, 1.700, visible=faux)
P28 = point(5.750, 1.700, visible=faux)
polygone(P25, P26, P27, P28, couleur="bleu", remplissage="bleu")
S1 = point(-0.5, 0, visible=faux)
S2 = point(6.5, 0, visible=faux)
segment(S1, S2, couleur="noir")
```

1. For every integer ~n>=1~, let $S_n=1+3+5+\ldots+(2n-1)$ be the sum of the first ~n~ odd numbers.
   a. Work out ~S_1~, ~S_2~, ~S_3~ and ~S_4~. What formula can you conjecture for ~S_n~?
   b. Express ~S_{n+1}~ in terms of ~S_n~ and ~n~, then prove the conjecture by induction.
2. Consider the sequence ~(u_n)~ defined by ~u_0=1~ and, for every natural number ~n~, ~u_{n+1}=2u_n-n+1~.
   a. Work out ~u_1~, ~u_2~, ~u_3~ and ~u_4~, then compare each term with ~2^n~. What formula can you conjecture?
   b. Prove this formula by induction.
3. Let ~x~ be a strictly positive real number. Prove by induction that, for every natural number ~n~, ~(1+x)^n>=1+nx~ (**Bernoulli's inequality**). For the inductive step, multiply both sides of the induction hypothesis by ~1+x~.
4. A trap. For every natural number ~n~, let $Q(n)$ be the property “~10^n+1~ is divisible by ~9~”.
   a. Check that ~10^{n+1}+1=10(10^n+1)-9~. Deduce that if $Q(n)$ is true, then $Q(n+1)$ is true.
   b. Prove that $Q(n)$ is nevertheless not true for any natural number ~n~. Which step of the proof by induction is impossible here?
