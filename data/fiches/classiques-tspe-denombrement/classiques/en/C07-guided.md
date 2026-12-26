We place ~n~ points on a circle, with $n\geqslant1$, and draw all the chords that join them two by two. We assume that three chords never pass through the same point inside the disc: if this happens, we move one of the points slightly. Let $R(n)$ be the number of regions into which the disc is then divided. With a single point, there is no chord: $R(1)=1$.

```figure
fenetre: -2.4 ; 7.4 ; -3 ; 2.4
taille: grande
description: Two circles side by side. On the first, 3 points and the 3 chords that join them. On the second, 4 points and the 6 chords that join them.
---
cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
segment(point(0.347, 1.97, visible=faux), point(-1.879, -0.684, visible=faux), couleur="bleu")
segment(point(0.347, 1.97, visible=faux), point(1.532, -1.286, visible=faux), couleur="bleu")
segment(point(-1.879, -0.684, visible=faux), point(1.532, -1.286, visible=faux), couleur="bleu")
A1 = point(0.347, 1.97, etiquette="aucune", couleur="noir")
A2 = point(-1.879, -0.684, etiquette="aucune", couleur="noir")
A3 = point(1.532, -1.286, etiquette="aucune", couleur="noir")
cercle(point(5, 0, visible=faux), rayon=2, couleur="noir")
segment(point(6.286, 1.532, visible=faux), point(3.468, 1.286, visible=faux), couleur="bleu")
segment(point(6.286, 1.532, visible=faux), point(3.362, -1.147, visible=faux), couleur="bleu")
segment(point(6.286, 1.532, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
segment(point(3.468, 1.286, visible=faux), point(3.362, -1.147, visible=faux), couleur="bleu")
segment(point(3.468, 1.286, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
segment(point(3.362, -1.147, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
B1 = point(6.286, 1.532, etiquette="aucune", couleur="noir")
B2 = point(3.468, 1.286, etiquette="aucune", couleur="noir")
B3 = point(3.362, -1.147, etiquette="aucune", couleur="noir")
B4 = point(6.532, -1.286, etiquette="aucune", couleur="noir")
texte(0, -2.5, "n = 3", couleur="noir")
texte(5, -2.5, "n = 4", couleur="noir")
```

1. Observe.
   a. Give $R(2)$, $R(3)$ and $R(4)$.
   b. Draw a large circle, place ~5~ points on it and draw all the chords. Count the regions.
   c. What simple formula can be conjectured for $R(n)$? What does it predict for ~6~ points? Draw the figure carefully, avoiding points that are too regular, and count.
2. Count the chords and the crossings.
   a. Express the number of chords in terms of ~n~, for $n\geqslant2$.
   b. We assume $n\geqslant4$. Among the ~n~ points, we choose ~4~. How many crossings, inside the disc, do the chords joining these ~4~ points have? Deduce the total number of crossings inside the disc.
3. Prove the formula. We start from the disc with no chord, and draw the chords one by one.
   a. A new chord crosses ~j~ chords already drawn, at ~j~ distinct points inside the disc. Into how many pieces do these points divide it? Explain why the number of regions increases by ~j+1~.
   b. We agree that $\dbinom{n}{k}=0$ if ~k>n~. By adding up the increases, show that, for every integer $n\geqslant1$:

      $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

   c. Calculate $R(6)$, $R(7)$ and $R(8)$. What do you think of the conjecture?
4. Where do the powers of ~2~ come from?
   a. Using Pascal's rule, show that, for every integer $n\geqslant2$, $R(n)$ is the sum:

      $$\begin{align*} &\dbinom{n-1}{0}+\dbinom{n-1}{1}+\dbinom{n-1}{2} \\ &+\dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

   b. Deduce that $R(n)=2^{n-1}$ for ~n~ from ~2~ to ~5~. What is missing for ~n=6~?
   c. Calculate $R(10)$. Explain this result with the symmetry of row ~9~ of Pascal's triangle.
5. Very far away.
   a. Show that, for every integer $n\geqslant1$:

      $$R(n)=\dfrac{n^4-6n^3+23n^2-18n+24}{24}$$

   b. We recall that $\dfrac{x^4}{\mathrm{e}^x}$ tends to ~0~ as ~x~ tends to $+\infty$. By writing $2^n=\mathrm{e}^{n\ln(2)}$, show that $\dfrac{R(n)}{2^{n-1}}$ tends to ~0~. What can be learnt from this exercise?
