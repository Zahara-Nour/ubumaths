Chaque triangle ajoute ~1~ au carré de l'hypoténuse : on obtient ainsi l'une après l'autre toutes les racines carrées des entiers.

1. On a $OA_1=1=\sqrt{1}$. On suppose que l'égalité $OA_n=\sqrt{n}$ est vraie pour un certain entier ~n~. Le triangle $OA_nA_{n+1}$ est rectangle en $A_n$, avec $A_nA_{n+1}=1$. D'après le théorème de Pythagore :

   $$\begin{align*} OA_{n+1}^2 &= OA_n^2+A_nA_{n+1}^2 \\ &= n+1 \end{align*}$$

   Une longueur est positive, donc $OA_{n+1}=\sqrt{n+1}$ : l'égalité est encore vraie pour l'entier suivant. Elle est vraie pour ~1~, donc pour ~2~, donc pour ~3~, et ainsi de suite. De proche en proche, on atteint tous les entiers : **$OA_n=\sqrt{n}$ pour tout entier $n\geqslant1$**.

2. Dans le triangle $OA_nA_{n+1}$ rectangle en $A_n$, la tangente de l'angle de sommet ~O~ est $\dfrac{A_nA_{n+1}}{OA_n}=\dfrac{1}{\sqrt{n}}$. On ajoute les angles tant que leur somme ne dépasse pas ~360~ degrés :

   ```python
   from math import atan, degrees
   from math import sqrt

   def angle(n):
       return degrees(atan(1 / sqrt(n)))

   n = 0
   total = 0
   while total + angle(n + 1) <= 360:
       n = n + 1
       total = total + angle(n)
   print(n, total)
   ```

   Le programme affiche ~16~ et environ ~351.2~. Avec un triangle de plus, la somme serait environ ~364.8~, ce qui dépasse ~360~. **On peut tracer ~16~ triangles.** Le dernier est $OA_{16}A_{17}$, donc le dernier segment tracé à partir de ~O~ mesure **$OA_{17}=\sqrt{17}$**. C'est justement la racine carrée à laquelle Théodore s'est arrêté : une coïncidence amusante !

   ```figure
   fenetre: -4.6 ; 4.9 ; -4.4 ; 3.8
   taille: moyenne
   description: La spirale complète, formée de seize triangles, du point A₁ au point A₁₇.
   ---
   O = point(0, 0, visible=faux)
   A1 = point(1, 0, visible=faux)
   A2 = point(1, 1, visible=faux)
   A3 = point(0.293, 1.707, visible=faux)
   A4 = point(-0.693, 1.876, visible=faux)
   A5 = point(-1.631, 1.53, visible=faux)
   A6 = point(-2.315, 0.801, visible=faux)
   A7 = point(-2.642, -0.145, visible=faux)
   A8 = point(-2.587, -1.143, visible=faux)
   A9 = point(-2.183, -2.058, visible=faux)
   A10 = point(-1.497, -2.785, visible=faux)
   A11 = point(-0.616, -3.259, visible=faux)
   A12 = point(0.366, -3.445, visible=faux)
   A13 = point(1.361, -3.339, visible=faux)
   A14 = point(2.287, -2.962, visible=faux)
   A15 = point(3.078, -2.35, visible=faux)
   A16 = point(3.685, -1.556, visible=faux)
   A17 = point(4.074, -0.634, visible=faux)
   segment(O, A1, couleur="bleu")
   segment(O, A2, couleur="bleu")
   segment(O, A3, couleur="bleu")
   segment(O, A4, couleur="bleu")
   segment(O, A5, couleur="bleu")
   segment(O, A6, couleur="bleu")
   segment(O, A7, couleur="bleu")
   segment(O, A8, couleur="bleu")
   segment(O, A9, couleur="bleu")
   segment(O, A10, couleur="bleu")
   segment(O, A11, couleur="bleu")
   segment(O, A12, couleur="bleu")
   segment(O, A13, couleur="bleu")
   segment(O, A14, couleur="bleu")
   segment(O, A15, couleur="bleu")
   segment(O, A16, couleur="bleu")
   segment(O, A17, couleur="bleu")
   segment(A1, A2, couleur="orange", epaisseur=2)
   segment(A2, A3, couleur="orange", epaisseur=2)
   segment(A3, A4, couleur="orange", epaisseur=2)
   segment(A4, A5, couleur="orange", epaisseur=2)
   segment(A5, A6, couleur="orange", epaisseur=2)
   segment(A6, A7, couleur="orange", epaisseur=2)
   segment(A7, A8, couleur="orange", epaisseur=2)
   segment(A8, A9, couleur="orange", epaisseur=2)
   segment(A9, A10, couleur="orange", epaisseur=2)
   segment(A10, A11, couleur="orange", epaisseur=2)
   segment(A11, A12, couleur="orange", epaisseur=2)
   segment(A12, A13, couleur="orange", epaisseur=2)
   segment(A13, A14, couleur="orange", epaisseur=2)
   segment(A14, A15, couleur="orange", epaisseur=2)
   segment(A15, A16, couleur="orange", epaisseur=2)
   segment(A16, A17, couleur="orange", epaisseur=2)
   texte(1.42, 0.16, "A₁")
   texte(-0.838, 2.27, "A₄")
   texte(-2.489, -2.346, "A₉")
   texte(4.072, -1.719, "A₁₆")
   texte(4.489, -0.699, "A₁₇")
   ```

3. On reconnaît l'identité ~(x-y)(x+y)=x^2-y^2~ : le produit est égal à ~(n+1)-n=1~. Comme $\sqrt{n+1}+\sqrt{n}$ est strictement positif, on en déduit :

   $$OA_{n+1}-OA_n=\dfrac{1}{\sqrt{n+1}+\sqrt{n}}$$

   Cet écart est inférieur à $0.01=\dfrac{1}{100}$ si et seulement si $\sqrt{n+1}+\sqrt{n}>100$. On sait que $\sqrt{2500}=50$.

   Si $n\geqslant2500$, alors $\sqrt{n}\geqslant50$ et $\sqrt{n+1}>50$. La somme est strictement supérieure à ~100~ : ces entiers conviennent.

   Si $n\leqslant2499$, alors $\sqrt{n}<50$ et $\sqrt{n+1}\leqslant50$. La somme est strictement inférieure à ~100~ : ces entiers ne conviennent pas.

   **Les entiers cherchés sont tous les entiers $n\geqslant2500$.**

4. Pour $\sqrt{7}$, on remarque que ~7=16-9=4^2-3^2~. **On construit un triangle rectangle d'hypoténuse ~4~ et dont un côté de l'angle droit mesure ~3~.** Pour cela, on trace un angle droit, on reporte ~3~ sur un côté, puis on coupe l'autre côté avec un arc de cercle de rayon ~4~. D'après le théorème de Pythagore, le troisième côté mesure $\sqrt{16-9}=\sqrt{7}$.

   Pour $\sqrt{13}$, on remarque que $13=4+9=2^2+3^2$. **On construit un triangle rectangle dont les côtés de l'angle droit mesurent ~2~ et ~3~.** Son hypoténuse mesure $\sqrt{4+9}=\sqrt{13}$.
