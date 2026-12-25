At a ticket office, admission costs €~5~. A queue of ~2n~ customers is waiting, with $n\geqslant1$: ~n~ customers have a single banknote, worth €~5~, and the ~n~ others have a single banknote, worth €~10~. The till is empty at the start. Each customer who pays with €~10~ must receive a €~5~ note. In how many orders can the queue go through without the cashier getting stuck?

**The code.** We write one letter per customer, in the order of the queue: U ("up") if the customer pays with a €~5~ note, D ("down") if the customer pays with a €~10~ note. So a queue is a word made of ~n~ letters U and ~n~ letters D.

We draw the corresponding path: it starts at height ~0~, goes up by ~1~ for each U and down by ~1~ for each D. The height is the number of €~5~ notes in the till. We say that the queue **goes through** if the height is never negative; otherwise, it is **stuck**. Let $c(n)$ be the number of queues of ~2n~ customers that go through: these are the **Catalan numbers**.

1. **Short queues.**
   a. Calculate the successive heights for the queues UUDD and UDDU. Which one goes through?
   b. List the queues that go through for ~n=1~, ~n=2~, then ~n=3~. Deduce $c(1)$, $c(2)$ and $c(3)$.
   c. Explain why there are $\dbinom{2n}{n}$ queues of ~2n~ customers altogether, stuck or not.
2. **A new tool: reflection.** We now draw the whole path, even for a stuck queue. This path goes below height ~0~: since it changes by ~1~ at each step, it passes through height $-1$. Mark its **first** visit to $-1$. Keep the beginning of the path up to this visit; in all the rest, replace each U by a D and each D by a U. The rest of the path is thus replaced by its mirror image in the line at height $-1$. The new path is called the **reflected path**.

   On the figure, the queue is UDDUUUDD (in blue). The end of the reflected path is in dotted orange.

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

   a. After how many customers does the blue path reach $-1$ for the first time? Write the word of the reflected path. At what height does it end?
   b. Show that the reflected path of a stuck queue always ends at height $-2$. Deduce that it contains ~n-1~ letters U and ~n+1~ letters D.
   c. Conversely, take a path of ~2n~ steps, made of ~n-1~ letters U and ~n+1~ letters D. Explain why it passes through height $-1$, then why it is the reflected path of exactly one stuck queue.
   d. Deduce the number of stuck queues, then that:

      $$c(n)=\dbinom{2n}{n}-\dbinom{2n}{n+1}$$

3. **A formula and a probability.**
   a. Show that $\dbinom{2n}{n+1}=\dfrac{n}{n+1}\dbinom{2n}{n}$. Deduce that:

      $$c(n)=\dfrac{1}{n+1}\dbinom{2n}{n}$$

   b. Check this formula for ~n=3~, then calculate $c(4)$, $c(5)$ and $c(6)$.
   c. The customers line up at random: all the orders of U and D are equally likely. What is the probability that the queue goes through? Calculate it for ~20~ customers. What happens to it as ~n~ tends to $+\infty$?
4. **A relation between the Catalan numbers.** Let $c(0)=1$: an empty queue goes through. Take a queue of ~2n+2~ customers that goes through, with $n\geqslant0$, and cut it at the **first return** to height ~0~ after the start.
   a. Explain why this queue is written U, then X, then D, then Y, where X and Y are two queues that go through, possibly empty, and where the D is the first return to ~0~.
   b. Suppose that X has ~2k~ customers. How many does Y have? Deduce that:

      $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

   c. Obtain $c(4)$ again with this relation.
5. **The same numbers elsewhere.**
   a. An expression made of brackets is correct if each opened bracket is closed later on, like `(())()`. The expression `())(` is not correct. Explain why there are $c(n)$ correct expressions with ~n~ pairs of brackets. Write them all for ~n=3~.
   b. We cut a convex polygon into triangles by drawing diagonals that do not cross inside the polygon. The vertices are numbered. Let $t(m)$ be the number of ways to cut up a polygon with ~m~ sides, so $t(3)=1$. We agree that $t(2)=1$: there is nothing to cut in a line segment. By drawing, find $t(4)$ and $t(5)$.
   c. Let ~n~ be a non-negative integer. Fix one side of a polygon with ~n+3~ sides. When the polygon is cut up, this side belongs to only one triangle. This triangle leaves ~k~ vertices on one side and ~n-k~ on the other. Show that:

      $$\begin{align*} t(n+3) &= t(2)\times t(n+2) \\ &+t(3)\times t(n+1) \\ &+\ldots+t(n+2)\times t(2) \end{align*}$$

      Deduce that $t(n+2)=c(n)$ for every non-negative integer ~n~. In how many ways can a hexagon be cut up?
6. **A program.** The function `catalan(m)` returns the list of the numbers $c(0)$, $c(1)$, …, $c(m)$, calculated with the relation of question 4). Fill in the dots, then run `catalan(10)`.

   ```python
   def catalan(m):
       c = [1]
       for n in range(m):
           somme = 0
           for k in range(n + 1):
               somme = somme + ......
           c.append(somme)
       return c

   print(catalan(10))
   ```
