In space, collinearity comes from the intersection of two planes. In a single plane, we prove it by calculating with vectors starting from $O$.

1.
   a. The lines $(AA')$ and $(BB')$ are distinct and meet at $O$: they define a plane. It contains $A$, $A'$, $B$ and $B'$: **these four points lie in the same plane**.

      In space, two lines taken at random are in general neither intersecting nor parallel. Here, $(AB)$ and $(A'B')$ are coplanar: they are either intersecting or parallel. So it is natural to suppose that they meet.

   b. $K$ lies on $(AB)$, which is contained in $\mathcal{P}$, so $K$ lies in $\mathcal{P}$. $K$ also lies on $(A'B')$, which is contained in $\mathcal{P}'$, so $K$ lies in $\mathcal{P}'$. **This is also true for $L$ and $M$**, with the lines $(BC)$ and $(B'C')$, then $(CA)$ and $(C'A')$.

   c. The planes $\mathcal{P}$ and $\mathcal{P}'$ are different and have at least the point $K$ in common: their intersection is **a line**. By question 1) b), the points $K$, $L$ and $M$ all lie on this line: **they are collinear**.

   ```figure
   fenetre: -3 ; 10 ; -8.2 ; 1.2
   taille: grande
   description: Three lines through a point O, drawn in perspective. Triangle ABC, in blue, and triangle A'B'C', in orange, have their vertices on these three lines. The extended sides meet at K, L and M, which lie on a green line.
   ---
   O = point(0, 0, etiquette="haut")
   A = point(-0.8, -2.7, etiquette="gauche")
   B = point(1.2, -3.7, etiquette="bas-gauche")
   C = point(3.8, -2.5, etiquette="haut")
   A' = point(-1.8, -6.08, etiquette="bas-gauche")
   B' = point(2.1, -6.48, etiquette="bas")
   C' = point(5.32, -3.5, etiquette="bas-droite")
   K = point(7.95, -7.08, etiquette="droite", couleur="vert")
   L = point(9, -0.1, etiquette="droite", couleur="vert")
   M = point(8.67, -2.29, etiquette="droite", couleur="vert")
   D1 = point(7.84, -7.77, visible=faux)
   D2 = point(9.1, 0.6, visible=faux)
   segment(D1, D2, couleur="vert", epaisseur=2)
   segment(B, K, couleur="bleu", trait="pointilles")
   segment(B', K, couleur="orange", trait="pointilles")
   segment(C, L, couleur="bleu", trait="pointilles")
   segment(C', L, couleur="orange", trait="pointilles")
   segment(C, M, couleur="bleu", trait="pointilles")
   segment(C', M, couleur="orange", trait="pointilles")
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

2.
   a. The two triangles lie in the same plane: we have $\mathcal{P}=\mathcal{P}'$. The intersection is the whole plane, no longer a line: saying that $K$, $L$ and $M$ lie in this intersection **tells us nothing any more**.

   b. Since $\overrightarrow{OA}=\dfrac{1}{2}\overrightarrow{OA'}$ and $\overrightarrow{OB}=\dfrac{1}{3}\overrightarrow{OB'}$:

      $$\begin{align*} \overrightarrow{OK} &= 4\overrightarrow{OA}-3\overrightarrow{OB} \\ &= 2\overrightarrow{OA'}-\overrightarrow{OB'} \end{align*}$$

      The points $O$, $A$ and $B$ are not collinear, because $(AA')$ and $(BB')$ are distinct. Since ~4+(-3)=1~, the tool gives: $K$ lies on $(AB)$. In the same way, $O$, $A'$ and $B'$ are not collinear and ~2+(-1)=1~: $K$ lies on $(A'B')$.

      These two lines are distinct, otherwise $(AA')$ and $(BB')$ would be the same line. So they have only one common point: **$K$ is the intersection of $(AB)$ and $(A'B')$**.

   c. We replace $\overrightarrow{OB}$ by $\dfrac{1}{3}\overrightarrow{OB'}$, $\overrightarrow{OC}$ by $\dfrac{2}{3}\overrightarrow{OC'}$ and $\overrightarrow{OA}$ by $\dfrac{1}{2}\overrightarrow{OA'}$:

      $$\begin{align*} \overrightarrow{OL} &= -\overrightarrow{OB}+2\overrightarrow{OC} \\ &= -\dfrac{1}{3}\overrightarrow{OB'}+\dfrac{4}{3}\overrightarrow{OC'} \end{align*}$$

      $$\begin{align*} \overrightarrow{OM} &= -2\overrightarrow{OA}+3\overrightarrow{OC} \\ &= -\overrightarrow{OA'}+2\overrightarrow{OC'} \end{align*}$$

      In each expression, the coefficients add up to ~1~: for $\overrightarrow{OL}$, ~-1+2=1~ and $-\dfrac{1}{3}+\dfrac{4}{3}=1$; for $\overrightarrow{OM}$, ~-2+3=1~ and ~-1+2=1~. So **$L$ is the intersection of $(BC)$ and $(B'C')$, and $M$ that of $(CA)$ and $(C'A')$**.

   d. We subtract:

      $$\begin{align*} \overrightarrow{KL} &= \overrightarrow{OL}-\overrightarrow{OK} \\ &= -4\overrightarrow{OA}+2\overrightarrow{OB}+2\overrightarrow{OC} \end{align*}$$

      $$\begin{align*} \overrightarrow{KM} &= \overrightarrow{OM}-\overrightarrow{OK} \\ &= -6\overrightarrow{OA}+3\overrightarrow{OB}+3\overrightarrow{OC} \end{align*}$$

      So $\overrightarrow{KM}=\dfrac{3}{2}\overrightarrow{KL}$: these vectors are collinear, and **the points $K$, $L$ and $M$ are collinear**.

   ```figure
   fenetre: -0.8 ; 7 ; -2 ; 6
   taille: grande
   description: In the plane, three lines through O. Triangle ABC, in blue, and triangle A'B'C', in orange, have their vertices on these three lines. The extended sides meet at K, L and M, which lie on a green line.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   A = point(2, 2, etiquette="haut-gauche")
   B = point(2, 1, etiquette="haut-gauche")
   C = point(3, 1, etiquette="bas")
   A' = point(4, 4, etiquette="haut-droite")
   B' = point(6, 3, etiquette="droite")
   C' = point(4.5, 1.5, etiquette="bas-droite")
   K = point(2, 5, etiquette="haut-droite", couleur="vert")
   L = point(4, 1, etiquette="bas-gauche", couleur="vert")
   M = point(5, -1, etiquette="droite", couleur="vert")
   D1 = point(1.7, 5.6, visible=faux)
   D2 = point(5.3, -1.6, visible=faux)
   segment(D1, D2, couleur="vert", epaisseur=2)
   segment(A, K, couleur="bleu", trait="pointilles")
   segment(A', K, couleur="orange", trait="pointilles")
   segment(C, L, couleur="bleu", trait="pointilles")
   segment(C', L, couleur="orange", trait="pointilles")
   segment(C, M, couleur="bleu", trait="pointilles")
   segment(C', M, couleur="orange", trait="pointilles")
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

3.
   a. We use a common denominator:

      $$\begin{align*} \alpha-\beta &= \dfrac{a(1-b)-b(1-a)}{(1-a)(1-b)} \\ &= \dfrac{a-b}{(1-a)(1-b)} \end{align*}$$

      Since $a\neq b$, this number is not zero: $\alpha\neq\beta$. The same calculation with the other letters gives $\beta\neq\gamma$ and $\gamma\neq\alpha$: **the three numbers are all different from one another**.

   b. We divide by $\alpha-\beta$, which is not zero:

      $$\overrightarrow{OK}=\dfrac{\alpha}{\alpha-\beta}\overrightarrow{OA}-\dfrac{\beta}{\alpha-\beta}\overrightarrow{OB}$$

      The coefficients add up to $\dfrac{\alpha-\beta}{\alpha-\beta}=1$, and $O$, $A$ and $B$ are not collinear: by the tool, **$K$ lies on $(AB)$**.

   c. We have $\overrightarrow{OA}=\dfrac{1}{a}\overrightarrow{OA'}$ and $\dfrac{\alpha}{a}=\dfrac{1}{1-a}$. Now:

      $$1+\alpha=\dfrac{1-a+a}{1-a}=\dfrac{1}{1-a}$$

      So $\alpha\overrightarrow{OA}=(1+\alpha)\overrightarrow{OA'}$. In the same way, $\beta\overrightarrow{OB}=(1+\beta)\overrightarrow{OB'}$. We obtain:

      $$(\alpha-\beta)\overrightarrow{OK}=(1+\alpha)\overrightarrow{OA'}-(1+\beta)\overrightarrow{OB'}$$

      We divide by $\alpha-\beta$ again. The coefficients add up to:

      $$\dfrac{(1+\alpha)-(1+\beta)}{\alpha-\beta}=1$$

      So **$K$ also lies on $(A'B')$**: it is indeed the intersection of $(AB)$ and $(A'B')$, as in the theorem.

   d. We replace $a$ and $b$ by $b$ and $c$, then by $c$ and $a$. The three equalities are:

      $$\begin{align*} (\alpha-\beta)\overrightarrow{OK} &= \alpha\overrightarrow{OA}-\beta\overrightarrow{OB} \\ (\beta-\gamma)\overrightarrow{OL} &= \beta\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\gamma-\alpha)\overrightarrow{OM} &= \gamma\overrightarrow{OC}-\alpha\overrightarrow{OA} \end{align*}$$

      When we add them, everything on the right cancels out:

      $$(\alpha-\beta)\overrightarrow{OK}+(\beta-\gamma)\overrightarrow{OL}+(\gamma-\alpha)\overrightarrow{OM}=\vec{0}$$

      We replace $\overrightarrow{OL}$ by $\overrightarrow{OK}+\overrightarrow{KL}$ and $\overrightarrow{OM}$ by $\overrightarrow{OK}+\overrightarrow{KM}$. The coefficient of $\overrightarrow{OK}$ becomes $(\alpha-\beta)+(\beta-\gamma)+(\gamma-\alpha)=0$. This leaves:

      $$(\beta-\gamma)\overrightarrow{KL}+(\gamma-\alpha)\overrightarrow{KM}=\vec{0}$$

      Since $\beta-\gamma\neq0$, we can write $\overrightarrow{KL}=-\dfrac{\gamma-\alpha}{\beta-\gamma}\overrightarrow{KM}$. These vectors are collinear: **the points $K$, $L$ and $M$ are collinear**. The theorem is proved, in the plane as well as in space.

      Check with question 2): $\alpha=-2$, $\beta=-\dfrac{3}{2}$ and $\gamma=-3$, so $\dfrac{3}{2}\overrightarrow{KL}-\overrightarrow{KM}=\vec{0}$. This is indeed the equality we found.

4.
   a. We have $\overrightarrow{A'B'}=\overrightarrow{OB'}-\overrightarrow{OA'}=a\overrightarrow{OB}-a\overrightarrow{OA}=a\overrightarrow{AB}$: the lines $(AB)$ and $(A'B')$ are **parallel**. They are distinct, as in question 2) b): they have no common point, and $K$ does not exist.

   b. Since $a=b$, we have $\beta=\alpha$. Changing the signs in the equality for $M$, we obtain:

      $$\begin{align*} (\alpha-\gamma)\overrightarrow{OL} &= \alpha\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\alpha-\gamma)\overrightarrow{OM} &= \alpha\overrightarrow{OA}-\gamma\overrightarrow{OC} \end{align*}$$

      We subtract the second equality from the first:

      $$(\alpha-\gamma)\overrightarrow{ML}=\alpha\overrightarrow{AB}$$

      The numbers $\alpha-\gamma$ and $\alpha$ are not zero: $\overrightarrow{ML}$ and $\overrightarrow{AB}$ are collinear and non-zero. **The line $(ML)$ is parallel to $(AB)$**, and so also to $(A'B')$. The three lines that were supposed to pass through $K$ all have the same direction.
