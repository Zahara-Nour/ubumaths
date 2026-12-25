At a ticket office, admission costs €~5~. A queue of ~2n~ customers is waiting, with $n\geqslant1$: ~n~ customers have a single banknote, worth €~5~, and the ~n~ others have a single banknote, worth €~10~. The till is empty at the start. Each customer who pays with €~10~ must receive a €~5~ note. We write one letter per customer: U ("up") for a €~5~ note, D ("down") for a €~10~ note. We draw the path that starts at height ~0~, goes up by ~1~ for each U and down by ~1~ for each D: the height is the number of €~5~ notes in the till. The queue **goes through** if the height is never negative; otherwise, it is **stuck**. Let $c(n)$ be the number of queues that go through. For example, $c(2)=2$: UUDD and UDUD go through, but UDDU is stuck at the third customer.

**The tool: reflection.** Draw the whole path of a stuck queue. Since it changes by ~1~ at each step, it passes through height $-1$. Keep the beginning of the path up to its **first** visit to $-1$; in all the rest, swap the U and the D. The rest of the path is thus replaced by its mirror image in the line at height $-1$. On the figure, the queue UDDUUUDD (in blue) becomes UDDDDDUU (end in dotted orange).

```figure
fenetre: -1 ; 8.5 ; -4.5 ; 2.5
grille: oui
description: A blue path starts at height 0, goes up once, goes down twice and touches height -1, then goes up three times and down twice; it ends at height 0. In dotted orange, after the first visit to -1, the rest of the path is replaced by its mirror image, which ends at height -2.
---
segment(point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(0, -1, visible=faux), point(8, -1, visible=faux), couleur="gris", epaisseur=2)
segment(point(0, 0, visible=faux), point(1, 1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(1, 1, visible=faux), point(2, 0, visible=faux), couleur="bleu", epaisseur=3)
segment(point(2, 0, visible=faux), point(3, -1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(3, -1, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=3)
segment(point(4, 0, visible=faux), point(5, 1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(5, 1, visible=faux), point(6, 2, visible=faux), couleur="bleu", epaisseur=3)
segment(point(6, 2, visible=faux), point(7, 1, visible=faux), couleur="bleu", epaisseur=3)
segment(point(7, 1, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=3)
segment(point(3, -1, visible=faux), point(4, -2, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(4, -2, visible=faux), point(5, -3, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(5, -3, visible=faux), point(6, -4, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(6, -4, visible=faux), point(7, -3, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
segment(point(7, -3, visible=faux), point(8, -2, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
texte(-0.5, 0, "0", couleur="noir")
texte(-0.5, -1, "-1", couleur="noir")
```

1. **Counting the queues.** Write all the queues that go through for ~n=3~. Show that the path obtained from a stuck queue ends at height $-2$, and that every path of ~2n~ steps that ends at $-2$ comes from exactly one stuck queue. Deduce that:

   $$\begin{align*} c(n) &= \dbinom{2n}{n}-\dbinom{2n}{n+1} \\ &= \dfrac{1}{n+1}\dbinom{2n}{n} \end{align*}$$

2. **A probability.** The customers line up at random: all the orders of U and D are equally likely. Calculate the probability that the queue goes through, then its value for ~20~ customers. What happens to it for a longer and longer queue?
3. **A relation.** Let $c(0)=1$: an empty queue goes through. By cutting a queue of ~2n+2~ customers at its first return to height ~0~ after the start, show that, for every non-negative integer ~n~:

   $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

4. **Cutting up a polygon.** We cut a convex polygon into triangles by drawing diagonals that do not cross inside the polygon. The vertices are numbered. Let $t(m)$ be the number of ways to cut up a polygon with ~m~ sides. Thus $t(3)=1$ and $t(4)=2$; we agree that $t(2)=1$, because there is nothing to cut in a line segment. By studying the triangle that contains a fixed side, find a relation similar to that of question 3). Deduce that $t(n+2)=c(n)$ for every non-negative integer ~n~, then the number of ways to cut up a hexagon.
