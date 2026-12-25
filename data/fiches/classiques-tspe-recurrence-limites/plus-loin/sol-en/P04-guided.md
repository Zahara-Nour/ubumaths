We can put the integers and the fractions in a list. For the real numbers in $[0\,;1]$, starting from any list, we build a real number that it has forgotten.

1.
   a. The strictly positive integers are in the even positions: ~1~ has position ~2~, ~2~ has position ~4~, ~3~ has position ~6~. So the integer ~100~ has position **~200~**. Its opposite comes just after: ~-100~ has position **~201~**.

   b. For ~k>=1~, **~x_{2k}=k~**. For ~k>=0~, **~x_{2k+1}=-k~**.

      Let ~m~ be an integer. If ~m>0~, it has position ~2m~. If $m\leqslant0$, we let ~k=-m~, with ~k>=0~: it has position ~2k+1~. So every integer appears in the sequence: we have indeed **numbered the set of integers**.

2.
   a. After the sum ~4~ comes the sum ~5~, with numerators from ~1~ to ~4~:

      $$\dfrac{1}{4},\ \dfrac{2}{3},\ \dfrac{3}{2},\ \dfrac{4}{1}$$

   b. If ~p+q=s~, then ~q=s-p~. The condition ~q>=1~ is equivalent to $p\leqslant s-1$. So the numerator ~p~ takes all the integer values from ~1~ to ~s-1~, and each one gives a single fraction: there are **~s-1~ fractions** with sum ~s~.

   c. Before the fractions with sum ~s~, the list contains those with sum ~2~, ~3~, …, ~s-1~. By question 2) b), the number of these is:

      $$1+2+\ldots+(s-2)=\dfrac{(s-2)(s-1)}{2}$$

      This formula is still correct for ~s=2~: there is then no fraction before. Among the fractions with sum ~s~, arranged in increasing order of the numerator, $\dfrac{p}{q}$ is number ~p~. So its position is:

      $$\dfrac{(s-1)(s-2)}{2}+p$$

   d. For $\dfrac{3}{4}$, ~s=7~ and ~p=3~:

      $$\dfrac{6\times5}{2}+3=18$$

      The fraction $\dfrac{3}{4}$ has position **~18~**.

      For ~s=11~, there are $\dfrac{10\times9}{2}=45$ fractions before those with sum ~11~, and there are ~10~ fractions with sum ~11~: they have positions ~46~ to ~55~. The 50th is the one with numerator ~p=50-45=5~, and its denominator is ~11-5=6~. It is **$\dfrac{5}{6}$**.

   e. A strictly positive rational number can be written $\dfrac{p}{q}$ with ~p~ and ~q~ integers greater than or equal to ~1~. This fraction has a position, given by question 2) c). So every strictly positive rational number appears in the list: **they can be numbered**. Some appear several times, like $\dfrac{1}{1}$ and $\dfrac{2}{2}$, but the definition allows it.

3.
   a. **First step.** The first third of $[0\,;1]$ is $\left[0\,;\dfrac{1}{3}\right]$. It does not contain ~0.5~, so we keep it:

      $$I_1=\left[0\,;\dfrac{1}{3}\right]$$

      **Second step.** The first third of ~I_1~ is $\left[0\,;\dfrac{1}{9}\right]$. Since $\dfrac{1}{9}<0.2$, it does not contain ~0.2~, so we keep it:

      $$I_2=\left[0\,;\dfrac{1}{9}\right]$$

      **Third step.** The first third of ~I_2~ is $\left[0\,;\dfrac{1}{27}\right]$. It contains ~0~, so we keep the last third:

      $$I_3=\left[\dfrac{2}{27}\,;\dfrac{1}{9}\right]$$

      ```figure
      fenetre: -0.8 ; 9.9 ; -0.7 ; 5
      description: Three segments, one below the other. On the first, from 0 to 1, the first third is coloured and x₁ is in the middle. On the second, from 0 to one third, the first third is coloured and x₂ is to the right of this third. On the third, from 0 to one ninth, the last third is coloured and x₃ is at the left-hand end.
      ---
      A0 = point(0, 4, visible=faux)
      B0 = point(9, 4, visible=faux)
      A1 = point(3, 4, visible=faux)
      segment(A0, B0, couleur="gris")
      segment(A0, A1, couleur="bleu", epaisseur=4)
      X1 = point(4.5, 4, couleur="orange", etiquette="aucune")
      texte(4.5, 4.55, "x₁", couleur="orange")
      texte(1.5, 4.55, "I₁", couleur="bleu")
      C0 = point(0, 2, visible=faux)
      D0 = point(3, 2, visible=faux)
      C1 = point(1, 2, visible=faux)
      segment(C0, D0, couleur="gris")
      segment(C0, C1, couleur="bleu", epaisseur=4)
      X2 = point(1.8, 2, couleur="orange", etiquette="aucune")
      texte(1.8, 2.55, "x₂", couleur="orange")
      texte(0.5, 2.55, "I₂", couleur="bleu")
      E0 = point(0, 0, visible=faux)
      F0 = point(1, 0, visible=faux)
      E1 = point(0.6667, 0, visible=faux)
      segment(E0, F0, couleur="gris")
      segment(E1, F0, couleur="bleu", epaisseur=4)
      X3 = point(0, 0, couleur="orange", etiquette="aucune")
      texte(0, 0.55, "x₃", couleur="orange")
      texte(0.9, 0.55, "I₃", couleur="bleu")
      texte(6, 3.4, "step 1: from 0 to 1", couleur="noir")
      texte(5.6, 2, "step 2: from 0 to 1/3", couleur="noir")
      texte(4, 0, "step 3: from 0 to 1/9", couleur="noir")
      ```

   b. Between the first and the last of the three intervals lies the middle one, whose length is not zero. So all the numbers in the first are strictly less than all those in the last: **no number belongs to both**.

      If the first interval does not contain ~x_{n+1}~, we keep it, and ~x_{n+1}~ is not in ~I_{n+1}~. If the first interval contains ~x_{n+1}~, then the last one does not contain it; and the last one is the one we keep. In both cases, **~x_{n+1}~ does not belong to ~I_{n+1}~**.

   c. For every natural number ~n~, let ~P(n)~ be the statement "~I_n~ has length $\dfrac{1}{3^n}$".

      **Base case.** The interval $I_0=[0\,;1]$ has length ~1~, and $\dfrac{1}{3^0}=1$: ~P(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. The interval ~I_{n+1}~ is one of the three equal pieces of ~I_n~. Its length is:

      $$\dfrac{1}{3}\times\dfrac{1}{3^n}=\dfrac{1}{3^{n+1}}$$

      ~P(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: for every natural number ~n~, **~I_n~ has length $\dfrac{1}{3^n}$**.

4.
   a. The interval ~I_{n+1}~ is contained in ~I_n~. So its left-hand endpoint is not to the left of ~a_n~, and its right-hand endpoint is not to the right of ~b_n~:

      $$a_n\leqslant a_{n+1}$$

      $$b_{n+1}\leqslant b_n$$

      The sequence ~(a_n)~ is **increasing** and the sequence ~(b_n)~ is **decreasing**. By question 3) c), $b_n-a_n=\dfrac{1}{3^n}>0$, so $a_n\leqslant b_n$. Finally, ~(b_n)~ is decreasing and ~b_0=1~, so $b_n\leqslant1$.

      The sequence ~(a_n)~ is increasing and bounded above by ~1~: **it converges**.

   b. Let ~m>=n~. Since ~(a_n)~ is increasing, $a_n\leqslant a_m$. By question 4) a), $a_m\leqslant b_m$ and, since ~(b_n)~ is decreasing, $b_m\leqslant b_n$. So:

      $$a_n\leqslant a_m\leqslant b_n$$

      We let ~m~ tend to $+\infty$: ~a_m~ tends to $\ell$, while ~a_n~ and ~b_n~ do not change. Taking limits in these inequalities:

      $$a_n\leqslant\ell\leqslant b_n$$

      **The number $\ell$ belongs to ~I_n~.**

   c. Let ~n>=1~. By question 3) b), with ~n~ replaced by ~n-1~, ~x_n~ does not belong to ~I_n~. But $\ell$ belongs to ~I_n~. So $\ell$ is different from ~x_n~, and this holds for every integer ~n>=1~.

      The number $\ell$ belongs to $I_0=[0\,;1]$: it is a real number in $[0\,;1]$ which is not in the sequence ~(x_n)~. This is a contradiction, because we supposed that this sequence contains them all. **The real numbers in $[0\,;1]$ cannot be numbered.** So the set of all real numbers cannot be numbered either: by keeping only those in $[0\,;1]$ from the list, we would number $[0\,;1]$.

5.
   a. We go through the list from question 2) and keep only the fractions less than or equal to ~1~. Infinitely many remain, in the same order. We then put ~0~ at the front:

      $$0,\ \dfrac{1}{1},\ \dfrac{1}{2},\ \dfrac{1}{3},\ \dfrac{2}{2},\ \dfrac{1}{4},\ \dfrac{2}{3},\ \ldots$$

      Every rational number in $[0\,;1]$ is either ~0~ or a fraction that has been kept: it appears in this new list. **The rational numbers in $[0\,;1]$ can be numbered.**

   b. Let ~(z_n)~ be the sequence obtained in question 5) a), defined for ~n>=1~. We alternate its terms with those of ~(y_n)~:

      $$z_1,\ y_1,\ z_2,\ y_2,\ z_3,\ y_3,\ \ldots$$

      The term in position ~2n-1~ is ~z_n~ and the one in position ~2n~ is ~y_n~. Every real number in $[0\,;1]$ is rational or irrational, so it appears in this list: we would have numbered the real numbers in $[0\,;1]$. This is impossible by question 4) c).

      **The irrational numbers in $[0\,;1]$ cannot be numbered.** The rational numbers fit in a list, the irrational numbers do not: in this sense, there are "far more" irrational numbers than rational ones.
