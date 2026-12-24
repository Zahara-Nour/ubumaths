For every integer ~n>=1~, we add up the reciprocals of the first ~n~ positive integers:

$$H_n=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

The numbers being added become as small as we like. Does that mean that the sum stays below some fixed number?

1. First terms.
   a. Work out ~H_1~, ~H_2~, ~H_3~ and ~H_4~ as fractions in their simplest form.
   b. Express ~H_{n+1}-H_n~ in terms of ~n~ and deduce whether the sequence ~(H_n)~ is increasing or decreasing.
2. A sum that exceeds every number.
   a. How many terms are there in the sum ~H_{2n}-H_n~? By comparing each of them with the smallest one, prove that, for every integer ~n>=1~:

      $$H_{2n}-H_n\geqslant\dfrac{1}{2}$$

   b. By applying this inequality to ~n=1~, then ~n=2~, ~n=4~, ~n=8~…, prove step by step that, for every natural number ~k~:

      $$H_{2^k}\geqslant1+\dfrac{k}{2}$$

   c. Deduce an integer ~n~ for which we can be sure that ~H_n>=10~. Explain why ~H_n~ eventually exceeds any number.
3. The Python function `seuil(A)` (*seuil* means threshold) must return the smallest integer ~n~ such that ~H_n>A~. Fill in the dotted gaps, then run `seuil(5)` and `seuil(10)`.

   ```python
   def seuil(A):
       n = 1
       h = 1
       while ............ :
           n = n + 1
           h = ............
       return n
   ```

4. Identical books of length ~1~ are stacked at the edge of a table, with only one book per layer. The **overhang** is the distance between the edge of the table and the far end of the top book.

   ```figure
   fenetre: -1.7 ; 1.4 ; -0.75 ; 1.15
   description: Three books stacked at the edge of a table, each sticking out beyond the one below; a line marks the overhang, from the edge of the table to the far end of the top book.
   ---
   T1 = point(-1.6, 0, visible=faux)
   T2 = point(0, 0, visible=faux)
   T3 = point(0, -0.65, visible=faux)
   T4 = point(-1.6, -0.65, visible=faux)
   polygone(T1, T2, T3, T4, couleur="gris", remplissage="gris")
   A1 = point(-0.8333, 0, visible=faux)
   A2 = point(0.1667, 0, visible=faux)
   A3 = point(0.1667, 0.2, visible=faux)
   A4 = point(-0.8333, 0.2, visible=faux)
   polygone(A1, A2, A3, A4, couleur="bleu", remplissage="bleu")
   B1 = point(-0.5833, 0.2, visible=faux)
   B2 = point(0.4167, 0.2, visible=faux)
   B3 = point(0.4167, 0.4, visible=faux)
   B4 = point(-0.5833, 0.4, visible=faux)
   polygone(B1, B2, B3, B4, couleur="bleu", remplissage="bleu")
   C1 = point(-0.0833, 0.4, visible=faux)
   C2 = point(0.9167, 0.4, visible=faux)
   C3 = point(0.9167, 0.6, visible=faux)
   C4 = point(-0.0833, 0.6, visible=faux)
   polygone(C1, C2, C3, C4, couleur="bleu", remplissage="bleu")
   D1 = point(0.9167, -0.4, visible=faux)
   D2 = point(0, -0.3, visible=faux)
   D3 = point(0.9167, -0.3, visible=faux)
   segment(D1, C2, couleur="orange", trait="tirets")
   segment(D2, D3, couleur="orange")
   texte(0.46, -0.5, "overhang", couleur="orange")
   texte(-0.8, -0.35, "table", couleur="noir")
   texte(0.4167, 0.78, "length 1", couleur="bleu")
   ```

   We **assume** that the greatest possible overhang with ~n~ books, without the stack falling, is equal to ~H_n/2~. What is the minimum number of books needed for the overhang to exceed the length of one book? And to exceed five book lengths?
