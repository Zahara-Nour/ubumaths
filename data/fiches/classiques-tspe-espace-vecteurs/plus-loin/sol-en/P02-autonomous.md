In space, collinearity comes from the intersection of two planes. In a single plane, we prove it by calculating with vectors starting from $O$.

1. The point $K$ lies on $(AB)$, which is contained in $\mathcal{P}$, so $K$ lies in $\mathcal{P}$. It also lies on $(A'B')$, which is contained in $\mathcal{P}'$, so $K$ lies in $\mathcal{P}'$. In the same way, $L$ lies on $(BC)$ and on $(B'C')$, and $M$ lies on $(CA)$ and on $(C'A')$: these two points also lie in both planes.

   Now $\mathcal{P}$ and $\mathcal{P}'$ are different and have at least one common point: their intersection is a line. The points $K$, $L$ and $M$ all lie on this line: **they are collinear**.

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

2. The two triangles lie in the same plane: we have $\mathcal{P}=\mathcal{P}'$. The intersection is the whole plane, no longer a line: saying that $K$, $L$ and $M$ lie in it tells us nothing any more.

   **The point $K$.** The points $O$, $A$ and $B$ are not collinear, because $(AA')$ and $(BB')$ are distinct; the same goes for $O$, $A'$ and $B'$. Since $K$ lies on $(AB)$ and on $(A'B')$, the tool gives two real numbers $s$ and $t$ such that:

   $$\begin{align*} \overrightarrow{OK} &= s\overrightarrow{OA}+(1-s)\overrightarrow{OB} \\ \overrightarrow{OK} &= t\overrightarrow{OA'}+(1-t)\overrightarrow{OB'} \\ &= 2t\overrightarrow{OA}+3(1-t)\overrightarrow{OB} \end{align*}$$

   The vectors $\overrightarrow{OA}$ and $\overrightarrow{OB}$ are not collinear: the coefficients are equal. So $s=2t$ and $1-s=3(1-t)$. Substituting, $1-2t=3-3t$, hence $t=2$ and $s=4$:

   $$\overrightarrow{OK}=4\overrightarrow{OA}-3\overrightarrow{OB}$$

   **The point $L$.** In the same way, with $s\overrightarrow{OB}+(1-s)\overrightarrow{OC}$ and $t\overrightarrow{OB'}+(1-t)\overrightarrow{OC'}$, we obtain $s=3t$ and $1-s=\dfrac{3}{2}(1-t)$. So $2-6t=3-3t$, hence $t=-\dfrac{1}{3}$ and $s=-1$:

   $$\overrightarrow{OL}=-\overrightarrow{OB}+2\overrightarrow{OC}$$

   **The point $M$.** With $s\overrightarrow{OA}+(1-s)\overrightarrow{OC}$ and $t\overrightarrow{OA'}+(1-t)\overrightarrow{OC'}$, we obtain $s=2t$ and $1-s=\dfrac{3}{2}(1-t)$. So $2-4t=3-3t$, hence $t=-1$ and $s=-2$:

   $$\overrightarrow{OM}=-2\overrightarrow{OA}+3\overrightarrow{OC}$$

   **Collinearity.** We subtract:

   $$\begin{align*} \overrightarrow{KL} &= \overrightarrow{OL}-\overrightarrow{OK} \\ &= -4\overrightarrow{OA}+2\overrightarrow{OB}+2\overrightarrow{OC} \end{align*}$$

   $$\begin{align*} \overrightarrow{KM} &= \overrightarrow{OM}-\overrightarrow{OK} \\ &= -6\overrightarrow{OA}+3\overrightarrow{OB}+3\overrightarrow{OC} \end{align*}$$

   So $\overrightarrow{KM}=\dfrac{3}{2}\overrightarrow{KL}$: **the points $K$, $L$ and $M$ are collinear**.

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

3. **Three different numbers.** We use a common denominator:

   $$\begin{align*} \alpha-\beta &= \dfrac{a(1-b)-b(1-a)}{(1-a)(1-b)} \\ &= \dfrac{a-b}{(1-a)(1-b)} \end{align*}$$

   Since $a\neq b$, we have $\alpha\neq\beta$. The same calculation gives $\beta\neq\gamma$ and $\gamma\neq\alpha$.

   **The equality for $K$.** Let $N$ be the point such that $(\alpha-\beta)\overrightarrow{ON}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$. Dividing by $\alpha-\beta$, we write $\overrightarrow{ON}$ with the coefficients $\dfrac{\alpha}{\alpha-\beta}$ and $-\dfrac{\beta}{\alpha-\beta}$, which add up to ~1~: $N$ lies on $(AB)$.

   On the other hand, $\overrightarrow{OA}=\dfrac{1}{a}\overrightarrow{OA'}$, and $\dfrac{\alpha}{a}=\dfrac{1}{1-a}$. Now:

   $$1+\alpha=\dfrac{1-a+a}{1-a}=\dfrac{1}{1-a}$$

   So $\alpha\overrightarrow{OA}=(1+\alpha)\overrightarrow{OA'}$. In the same way, $\beta\overrightarrow{OB}=(1+\beta)\overrightarrow{OB'}$. We obtain:

   $$(\alpha-\beta)\overrightarrow{ON}=(1+\alpha)\overrightarrow{OA'}-(1+\beta)\overrightarrow{OB'}$$

   We divide by $\alpha-\beta$. The coefficients add up to:

   $$\dfrac{(1+\alpha)-(1+\beta)}{\alpha-\beta}=1$$

   So $N$ also lies on $(A'B')$. Now $(AB)$ and $(A'B')$ are distinct, otherwise $(AA')$ and $(BB')$ would be the same line: they have only one common point, and $N=K$. We have therefore proved that $(\alpha-\beta)\overrightarrow{OK}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$.

   **Collinearity.** The same reasoning, with $b$ and $c$, then with $c$ and $a$, gives:

   $$\begin{align*} (\beta-\gamma)\overrightarrow{OL} &= \beta\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\gamma-\alpha)\overrightarrow{OM} &= \gamma\overrightarrow{OC}-\alpha\overrightarrow{OA} \end{align*}$$

   When we add the three equalities, everything on the right cancels out:

   $$(\alpha-\beta)\overrightarrow{OK}+(\beta-\gamma)\overrightarrow{OL}+(\gamma-\alpha)\overrightarrow{OM}=\vec{0}$$

   We replace $\overrightarrow{OL}$ by $\overrightarrow{OK}+\overrightarrow{KL}$ and $\overrightarrow{OM}$ by $\overrightarrow{OK}+\overrightarrow{KM}$. The coefficient of $\overrightarrow{OK}$ becomes $(\alpha-\beta)+(\beta-\gamma)+(\gamma-\alpha)=0$. This leaves:

   $$(\beta-\gamma)\overrightarrow{KL}+(\gamma-\alpha)\overrightarrow{KM}=\vec{0}$$

   Since $\beta-\gamma\neq0$, we can write $\overrightarrow{KL}=-\dfrac{\gamma-\alpha}{\beta-\gamma}\overrightarrow{KM}$. These vectors are collinear: **the points $K$, $L$ and $M$ are collinear**. The theorem is proved, in the plane as well as in space.

4. We have $\overrightarrow{A'B'}=\overrightarrow{OB'}-\overrightarrow{OA'}=a\overrightarrow{OB}-a\overrightarrow{OA}=a\overrightarrow{AB}$: the lines $(AB)$ and $(A'B')$ are parallel. They are distinct, as in question 3): **the point $K$ does not exist**.

   The equalities for $L$ and $M$ remain true, because $b\neq c$ and $c\neq a$. Since $a=b$, we have $\beta=\alpha$. Changing the signs in the equality for $M$, we obtain:

   $$\begin{align*} (\alpha-\gamma)\overrightarrow{OL} &= \alpha\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\alpha-\gamma)\overrightarrow{OM} &= \alpha\overrightarrow{OA}-\gamma\overrightarrow{OC} \end{align*}$$

   We subtract the second equality from the first:

   $$(\alpha-\gamma)\overrightarrow{ML}=\alpha\overrightarrow{AB}$$

   The numbers $\alpha-\gamma$ and $\alpha$ are not zero: $\overrightarrow{ML}$ and $\overrightarrow{AB}$ are collinear and non-zero. **The line $(ML)$ is parallel to $(AB)$**, and so also to $(A'B')$. The three lines that were supposed to pass through $K$ all have the same direction.
