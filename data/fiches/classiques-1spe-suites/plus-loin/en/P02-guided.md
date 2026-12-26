**Heron's method**, named after Heron of Alexandria, gives approximations of $\sqrt{2}$ using simple fractions. We start with a rectangle of area ~2~ and replace it, step after step, by a rectangle of the same area that looks more like a square. A square of area ~2~ has side $\sqrt{2}$.

Source: Heron of Alexandria, Metrica, Book I.

```figure
fenetre: -0.4 ; 2.3 ; -0.35 ; 1.65
description: A rectangle with sides 2 and 1 and, dashed, a square with side root 2, of the same area.
---
A = point(0, 0, visible=faux)
B = point(2, 0, visible=faux)
C = point(2, 1, visible=faux)
D = point(0, 1, visible=faux)
E = point(1.4142, 0, visible=faux)
F = point(1.4142, 1.4142, visible=faux)
G = point(0, 1.4142, visible=faux)
polygone(A, B, C, D, couleur="bleu", remplissage="bleu")
polygone(A, E, F, G, couleur="orange", trait="tirets")
texte(1.75, -0.17, "2", couleur="bleu")
texte(2.12, 0.5, "1", couleur="bleu")
texte(0.71, 1.53, "√2", couleur="orange")
texte(-0.2, 1.2, "√2", couleur="orange")
```

The sequence ~(u_n)~ is defined by ~u_0=2~ and, for every natural number ~n~:

$$u_{n+1}=\dfrac{1}{2}\left(u_n+\dfrac{2}{u_n}\right)$$

All the terms of the sequence are strictly positive.

1. The first rectangles.
   a. A rectangle of area ~2~ has one side of length ~u_n~. Express the length of the other side, then interpret ~u_{n+1}~.
   b. Work out ~u_1~, ~u_2~ and ~u_3~ as fractions in their simplest form.
2. Behaviour of the sequence.
   a. Prove that, for every natural number ~n~:

      $$u_{n+1}-\sqrt{2}=\dfrac{(u_n-\sqrt{2})^2}{2u_n}$$

   b. Deduce that $u_n>\sqrt{2}$ for every natural number ~n~.
   c. Prove that the sequence ~(u_n)~ is decreasing.
3. The following theorem is proved in the final year and is **assumed** here: if a sequence is decreasing and all its terms stay greater than some fixed number (it is said to be **bounded below**), then it **converges**, meaning that its terms get as close as we like to a certain number, called its limit. So the sequence ~(u_n)~ converges. Let $e_n=u_n-\sqrt{2}$ be the gap between ~u_n~ and $\sqrt{2}$.
   a. Prove that $0<e_{n+1}<\dfrac{e_n^2}{2}$. Explain why $e_n<1$, and then why $e_{n+1}<\dfrac{e_n}{2}$. What is the limit of the sequence ~(u_n)~?
   b. Suppose that $e_n<10^{-p}$, where ~p~ is a natural number. What can be said about $e_{n+1}$? Interpret this result in terms of correct decimal places, then illustrate it by working out $e_1$, $e_2$ and $e_3$ with a calculator.
4. The Python function `heron(n)` must return an approximation of ~u_n~. Fill in the dotted gaps, then compare `heron(4)` with $\sqrt{2}\approx1.414213562373$.

   ```python
   def heron(n):
       u = 2
       for k in range(......):
           u = ............
       return u
   ```
