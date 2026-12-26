Girard Desargues was a French mathematician and architect of the 17th century. His theorem is about two triangles “in perspective”: seen from a point $O$, their vertices hide one another in pairs.

**Theorem.** Two triangles $ABC$ and $A'B'C'$ are such that the lines $(AA')$, $(BB')$ and $(CC')$ are distinct and meet at a point $O$, different from the six vertices. Suppose that $(AB)$ and $(A'B')$ meet at a point $K$, $(BC)$ and $(B'C')$ at a point $L$, $(CA)$ and $(C'A')$ at a point $M$. Then **the points $K$, $L$ and $M$ are collinear**.

**Tool: recognising a point on a line from its coefficients.** Let $O$, $A$ and $B$ be three points that are not collinear, and let $N$ be a point defined by $\overrightarrow{ON}=s\overrightarrow{OA}+t\overrightarrow{OB}$, where $s$ and $t$ are real numbers. Then **$N$ lies on the line $(AB)$ if and only if $s+t=1$**.

Proof. We have $\overrightarrow{AN}=\overrightarrow{ON}-\overrightarrow{OA}=(s-1)\overrightarrow{OA}+t\overrightarrow{OB}$. The point $N$ lies on $(AB)$ if and only if there is a real number $\lambda$ such that $\overrightarrow{AN}=\lambda\overrightarrow{AB}$, that is, $\overrightarrow{AN}=-\lambda\overrightarrow{OA}+\lambda\overrightarrow{OB}$. The vectors $\overrightarrow{OA}$ and $\overrightarrow{OB}$ are not collinear: the equality is equivalent to $s-1=-\lambda$ and $t=\lambda$. Such a $\lambda$ exists if and only if $s-1=-t$, that is, $s+t=1$.

Example: if $\overrightarrow{ON}=\dfrac{1}{4}\overrightarrow{OA}+\dfrac{3}{4}\overrightarrow{OB}$, then $N$ lies on $(AB)$, because the coefficients add up to ~1~. However, if $\overrightarrow{ON}=\overrightarrow{OA}+\overrightarrow{OB}$, the sum is ~2~: $N$ does not lie on $(AB)$.

1. In space, a proof without calculation. Suppose that the triangles lie in two **different** planes: $ABC$ in the plane $\mathcal{P}$ and $A'B'C'$ in the plane $\mathcal{P}'$.

   ```figure
   fenetre: -3 ; 6.6 ; -7.6 ; 1
   taille: moyenne
   description: Three lines through a point O, drawn in perspective. Triangle ABC, in blue, and triangle A'B'C', in orange, have their vertices on these three lines.
   ---
   O = point(0, 0, etiquette="haut")
   A = point(-0.8, -2.7, etiquette="gauche")
   B = point(1.2, -3.7, etiquette="bas-gauche")
   C = point(3.8, -2.5, etiquette="haut-droite")
   A' = point(-1.8, -6.08, etiquette="bas-gauche")
   B' = point(2.1, -6.48, etiquette="bas")
   C' = point(5.32, -3.5, etiquette="bas-droite")
   segment(O, A', couleur="gris")
   segment(O, B', couleur="gris")
   segment(O, C', couleur="gris")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(A, C, couleur="bleu", trait="tirets", epaisseur=2)
   segment(A', B', couleur="orange", epaisseur=2)
   segment(B', C', couleur="orange", epaisseur=2)
   segment(A', C', couleur="orange", trait="tirets", epaisseur=2)
   ```

   a. Prove that the points $A$, $B$, $A'$ and $B'$ lie in the same plane. Why does this matter for the lines $(AB)$ and $(A'B')$?
   b. Prove that $K$ lies both in $\mathcal{P}$ and in $\mathcal{P}'$. Is this also true for $L$ and $M$?
   c. What is the intersection of $\mathcal{P}$ and $\mathcal{P}'$? Conclude.
2. An example in the plane. The two triangles now lie in the same plane, with $\overrightarrow{OA'}=2\overrightarrow{OA}$, $\overrightarrow{OB'}=3\overrightarrow{OB}$ and $\overrightarrow{OC'}=\dfrac{3}{2}\overrightarrow{OC}$.

   ```figure
   fenetre: -0.8 ; 7 ; -0.6 ; 4.6
   taille: moyenne
   description: In the plane, three lines through O. Triangle ABC, in blue, and triangle A'B'C', in orange, have their vertices on these three lines.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   A = point(2, 2, etiquette="haut-gauche")
   B = point(2, 1, etiquette="haut-gauche")
   C = point(3, 1, etiquette="bas-droite")
   A' = point(4, 4, etiquette="haut-droite")
   B' = point(6, 3, etiquette="droite")
   C' = point(4.5, 1.5, etiquette="bas-droite")
   segment(O, A', couleur="gris")
   segment(O, B', couleur="gris")
   segment(O, C', couleur="gris")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(C, A, couleur="bleu", epaisseur=2)
   segment(A', B', couleur="orange", epaisseur=2)
   segment(B', C', couleur="orange", epaisseur=2)
   segment(C', A', couleur="orange", epaisseur=2)
   ```

   a. Why is the proof in question 1) no longer enough to conclude?
   b. Let $K$ be the point such that $\overrightarrow{OK}=4\overrightarrow{OA}-3\overrightarrow{OB}$. Write $\overrightarrow{OK}$ in terms of $\overrightarrow{OA'}$ and $\overrightarrow{OB'}$, then prove that $K$ is the intersection of $(AB)$ and $(A'B')$.
   c. Let $L$ and $M$ be the points such that $\overrightarrow{OL}=-\overrightarrow{OB}+2\overrightarrow{OC}$ and $\overrightarrow{OM}=-2\overrightarrow{OA}+3\overrightarrow{OC}$. Prove in the same way that $L$ is the intersection of $(BC)$ and $(B'C')$, and $M$ that of $(CA)$ and $(C'A')$.
   d. Express $\overrightarrow{KL}$ and $\overrightarrow{KM}$ in terms of $\overrightarrow{OA}$, $\overrightarrow{OB}$ and $\overrightarrow{OC}$. Conclude.
3. The general case, in the plane or in space. Let $\overrightarrow{OA'}=a\overrightarrow{OA}$, $\overrightarrow{OB'}=b\overrightarrow{OB}$ and $\overrightarrow{OC'}=c\overrightarrow{OC}$, where $a$, $b$ and $c$ are non-zero real numbers, different from ~1~ and all different from one another. Let also:

   $$\alpha=\dfrac{a}{1-a}\,\,;\,\,\beta=\dfrac{b}{1-b}\,\,;\,\,\gamma=\dfrac{c}{1-c}$$

   a. Prove that $\alpha-\beta=\dfrac{a-b}{(1-a)(1-b)}$. Deduce that $\alpha$, $\beta$ and $\gamma$ are all different from one another.
   b. Let $K$ be the point such that $(\alpha-\beta)\overrightarrow{OK}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$. Prove that $K$ lies on $(AB)$.
   c. Check that $\alpha\overrightarrow{OA}=(1+\alpha)\overrightarrow{OA'}$. Deduce that $K$ also lies on $(A'B')$.
   d. Without repeating the calculations, write down the two similar equalities for $L$ and for $M$. Add the three equalities, then prove that:

      $$(\beta-\gamma)\overrightarrow{KL}+(\gamma-\alpha)\overrightarrow{KM}=\vec{0}$$

      Conclude.
4. An excluded case. We keep the notation of question 3), but suppose that $a=b$ and $c\neq a$.
   a. Prove that $(AB)$ and $(A'B')$ are parallel: the point $K$ does not exist.
   b. Using the equalities for $L$ and $M$, express $(\alpha-\gamma)\overrightarrow{ML}$ in terms of $\overrightarrow{AB}$. What can we say about the line $(ML)$?
