According to Pythagoras' theorem, the diagonal of a square with side ~1~ has length $\sqrt{2}$. The calculator displays $1.414213562$. Is this number equal to a fraction?

```figure
fenetre: -0.5 ; 1.4 ; -0.35 ; 1.2
taille: petite
description: A square with side 1 and one of its diagonals.
---
P = point(0, 0, visible=faux)
Q = point(1, 0, visible=faux)
R = point(1, 1, visible=faux)
S = point(0, 1, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(P, R, couleur="orange", epaisseur=2)
angle(P, Q, R, marque="carre", couleur="bleu")
texte(0.5, -0.17, "1")
texte(1.14, 0.5, "1")
```

A number is **rational** if it can be written $\dfrac{p}{q}$, where ~p~ and ~q~ are two integers and $q\neq0$. Otherwise, it is **irrational**. The sum and the difference of two rational numbers are rational numbers.

In a **proof by contradiction**, we suppose the opposite of what we want to prove, then we reach a contradiction.

1. Even squares and odd squares. Let ~n~ be a natural number.
   a. Suppose that ~n~ is odd: ~n=2k+1~, where ~k~ is an integer. Show that ~n^2~ is odd.
   b. Deduce, by contradiction, that if ~n^2~ is even, then ~n~ is even.
2. The proof. Suppose that $\sqrt{2}$ is rational: $\sqrt{2}=\dfrac{p}{q}$, where ~p~ and ~q~ are strictly positive integers and the fraction is in its lowest terms.
   a. Show that ~p^2=2q^2~. Deduce that ~p~ is even.
   b. We write ~p=2k~, where ~k~ is an integer. Show that ~q~ is even.
   c. Why is this a contradiction? Conclude.
3. Other irrational numbers.
   a. Prove by contradiction that $1+\sqrt{2}$ is irrational.
   b. Let ~r~ be a rational number. Prove that $r+\sqrt{2}$ is irrational.
   c. Lea claims: "The sum of two irrational numbers is always an irrational number." Using the numbers $3-\sqrt{2}$ and $\sqrt{2}$, show that she is wrong.
4. The number $\sqrt{3}$. A natural number which is not a multiple of ~3~ can be written ~3k+1~ or ~3k+2~, where ~k~ is an integer.
   a. Show that the square of such a number is not a multiple of ~3~.
   b. Deduce that if ~n^2~ is a multiple of ~3~, then ~n~ is a multiple of ~3~.
   c. Prove that $\sqrt{3}$ is irrational, following the steps of question 2).
5. And yet $\sqrt{4}$ is rational, because $\sqrt{4}=2$. We try the same method, starting from $\sqrt{4}=\dfrac{p}{q}$. At which step does the proof fail? Justify with a counterexample.
