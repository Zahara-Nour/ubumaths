Chaque triangle ajoute ~1~ au carré de l'hypoténuse : on obtient ainsi l'une après l'autre toutes les racines carrées des entiers.

1.
   a. Le triangle $OA_1A_2$ est rectangle en $A_1$. D'après le théorème de Pythagore, $OA_2^2=1^2+1^2=2$, donc **$OA_2=\sqrt{2}$**. De même, dans le triangle $OA_2A_3$ rectangle en $A_2$, $OA_3^2=2+1=3$, donc **$OA_3=\sqrt{3}$**. Enfin, $OA_4^2=3+1=4$, donc **$OA_4=2$**.
   b. On suppose que $OA_n=\sqrt{n}$. Le triangle $OA_nA_{n+1}$ est rectangle en $A_n$, avec $A_nA_{n+1}=1$. D'après le théorème de Pythagore :

      $$\begin{align*} OA_{n+1}^2 &= OA_n^2+A_nA_{n+1}^2 \\ &= n+1 \end{align*}$$

      Une longueur est positive, donc **$OA_{n+1}=\sqrt{n+1}$**.

      Or $OA_1=1=\sqrt{1}$. On en déduit $OA_2=\sqrt{2}$, puis $OA_3=\sqrt{3}$, puis $OA_4=\sqrt{4}$, et ainsi de suite : de proche en proche, on atteint tous les entiers. Donc **$OA_n=\sqrt{n}$ pour tout entier $n\geqslant1$**.

   c. Le nombre $\sqrt{n}$ est entier lorsque ~n~ est le carré d'un entier. Entre ~1~ et ~17~, ces carrés sont ~1~, ~4~, ~9~ et ~16~. Les longueurs entières sont **$OA_1=1$, $OA_4=2$, $OA_9=3$ et $OA_{16}=4$**.

2. On cherche le plus grand carré qui divise le nombre écrit sous la racine :

   $$\begin{align*} OA_8 &= \sqrt{4\times2}=2\sqrt{2} \\ OA_{12} &= \sqrt{4\times3}=2\sqrt{3} \\ OA_{18} &= \sqrt{9\times2}=3\sqrt{2} \end{align*}$$

   Donc $OA_8=2\times OA_2$ et $OA_{18}=3\times OA_2$ : **$OA_8$ et $OA_{18}$ sont des multiples entiers de $OA_2$**. De même $OA_{12}=2\times OA_3$ : **$OA_{12}$ est un multiple entier de $OA_3$**.

   Il n'y en a pas d'autre : on calcule $\dfrac{OA_{12}}{OA_2}=\sqrt{6}$, $\dfrac{OA_8}{OA_3}=\sqrt{\dfrac{8}{3}}$ et $\dfrac{OA_{18}}{OA_3}=\sqrt{6}$, qui ne sont pas des entiers.

3.
   a. Dans le triangle $OA_nA_{n+1}$ rectangle en $A_n$, le côté opposé à l'angle de sommet ~O~ est $[A_nA_{n+1}]$ et le côté adjacent est $[OA_n]$. Donc :

      $$\tan(t_n)=\dfrac{A_nA_{n+1}}{OA_n}=\dfrac{1}{\sqrt{n}}$$

   b. On a $\tan(t_1)=1$, $\tan(t_2)=\dfrac{1}{\sqrt{2}}$ et $\tan(t_3)=\dfrac{1}{\sqrt{3}}$. À la calculatrice, **$t_1=45^\circ$, $t_2\approx35.3^\circ$ et $t_3=30^\circ$**.

4.
   a. La tangente de ~t_n~ est $\dfrac{1}{\sqrt{n}}$, et on ajoute à chaque tour l'angle du nouveau triangle :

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

      À la fin, `n` est **le nombre de triangles tracés** avant le recouvrement et `total` est **la somme de leurs angles en ~O~**, en degrés.

   b. Le programme affiche ~16~ et environ ~351.2~. Avec un triangle de plus, la somme serait environ ~364.8~, ce qui dépasse ~360~. **On peut tracer ~16~ triangles.** Le dernier est $OA_{16}A_{17}$, donc le dernier segment tracé à partir de ~O~ est $[OA_{17}]$, de longueur **$\sqrt{17}$**. C'est justement la racine carrée à laquelle Théodore s'est arrêté : une coïncidence amusante !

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

5.
   a. On reconnaît l'identité ~(x-y)(x+y)=x^2-y^2~ :

      $$\begin{align*} &(\sqrt{n+1}-\sqrt{n})(\sqrt{n+1}+\sqrt{n}) \\ &= (n+1)-n \\ &= 1 \end{align*}$$

      Le nombre $\sqrt{n+1}+\sqrt{n}$ est strictement positif. En divisant par ce nombre, on obtient **l'égalité demandée**.

   b. Si $n\geqslant2500$, alors $\sqrt{n}\geqslant\sqrt{2500}=50$ et $\sqrt{n+1}\geqslant\sqrt{2501}>50$. Donc $\sqrt{n+1}+\sqrt{n}>100$. Quand un nombre positif augmente, son inverse diminue, donc :

      $$OA_{n+1}-OA_n=\dfrac{1}{\sqrt{n+1}+\sqrt{n}}<\dfrac{1}{100}$$

      C'est bien **$OA_{n+1}-OA_n<0.01$**.

6. Dans un triangle rectangle d'hypoténuse ~4~, on veut un côté égal à $\sqrt{7}$. D'après le théorème de Pythagore, le carré de l'autre côté est ~16-7=9~ : **cet autre côté mesure ~3~**. On trace donc un angle droit, on reporte ~3~ sur un côté, puis on coupe l'autre côté avec un arc de cercle de rayon ~4~. Le segment obtenu sur cet autre côté mesure $\sqrt{7}$.

   Pour $\sqrt{13}$, on remarque que $13=4+9=2^2+3^2$. **L'hypoténuse d'un triangle rectangle dont les côtés de l'angle droit mesurent ~2~ et ~3~ a pour longueur $\sqrt{13}$.**
