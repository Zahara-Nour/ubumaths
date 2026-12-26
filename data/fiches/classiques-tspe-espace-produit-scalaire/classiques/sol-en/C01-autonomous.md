We split the direction vector along the normals of the three mirrors: each mirror changes the sign of a single term.

1. The vectors $\vec{n}_1$, $\vec{n}_2$ and $\vec{n}_3$ are unit vectors, each orthogonal to the other two: they form an orthonormal basis of space. So we can write $\vec{u}=x\,\vec{n}_1+y\,\vec{n}_2+z\,\vec{n}_3$, with ~x~, ~y~ and ~z~ real.

   We calculate $\vec{u}\cdot\vec{n}_1=x$. So the mirror with normal $\vec{n}_1$ turns $\vec{u}$ into $\vec{u}-2x\,\vec{n}_1$: it changes ~x~ into ~-x~ and keeps ~y~ and ~z~. In the same way, the mirror with normal $\vec{n}_2$ changes only the sign of ~y~, and the one with normal $\vec{n}_3$ only the sign of ~z~.

   After the three mirrors, in any order, the direction vector is $-x\,\vec{n}_1-y\,\vec{n}_2-z\,\vec{n}_3$, that is $-\vec{u}$. **The ray leaves parallel to itself, in the opposite direction.**

   With only two mirrors, with normals $\vec{n}_1$ and $\vec{n}_2$, we obtain $-x\,\vec{n}_1-y\,\vec{n}_2+z\,\vec{n}_3$. This vector is equal to $-\vec{u}$ only if ~z=0~. **Two mirrors are not enough**, except for rays orthogonal to $\vec{n}_3$.

2. A point ~M~ of the ray satisfies $\overrightarrow{AM}=t\,\vec{u}$ with $t\geqslant0$, so $M(5-t\,;4-t\,;6-2t)$. The coordinates are zero for ~t=5~, ~t=4~ and ~t=3~. The third one is the first to reach zero, for ~t=3~: **$P(2\,;1\,;0)$**, on the mirror $(O\,;\vec{i},\vec{j})$. The third coordinate of the direction vector changes sign.

   The ray leaves ~P~ with the vector $\begin{pmatrix}-1\\-1\\2\end{pmatrix}$, and passes through the points $(2-t\,;1-t\,;2t)$. The second coordinate is the first to reach zero, for ~t=1~: **$Q(1\,;0\,;2)$**, on the mirror $(O\,;\vec{k},\vec{i})$.

   The ray leaves ~Q~ with the vector $\begin{pmatrix}-1\\1\\2\end{pmatrix}$, and passes through the points $(1-t\,;t\,;2+2t)$. The first coordinate is zero for ~t=1~: **$R(0\,;1\,;4)$**, on the mirror $(O\,;\vec{j},\vec{k})$.

   The ray leaves ~R~ with **direction vector $\begin{pmatrix}1\\1\\2\end{pmatrix}$, which is indeed $-\vec{u}$**. For example, it passes through $S(1\,;2\,;6)$.

   ```figure
   fenetre: -1.7 ; 4.3 ; -2.9 ; 5.7
   taille: grande
   description: The corner formed by three mirrors, in blue: the floor and two walls. The ray, in orange, starts from A, hits the floor at P, one wall at Q, the other wall at R, then passes through S.
   ---
   polygone(point(0, 0, visible=faux), point(-1.294, -2.041, visible=faux), point(2.57, -2.479, visible=faux), point(3.864, -0.438, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   polygone(point(0, 0, visible=faux), point(-1.294, -2.041, visible=faux), point(-1.294, 3.397, visible=faux), point(0, 5.438, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.18, epaisseur=1)
   polygone(point(0, 0, visible=faux), point(3.864, -0.438, visible=faux), point(3.864, 5, visible=faux), point(0, 5.438, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.08, epaisseur=1)
   O = point(0, 0, etiquette="haut-gauche")
   A = point(2.57, 2.959, etiquette="droite")
   P = point(0.448, -0.926, etiquette="bas-droite")
   Q = point(-0.259, 1.404, etiquette="gauche")
   R = point(0.966, 3.516, etiquette="haut-gauche")
   S = point(1.673, 4.811, etiquette="haut-droite")
   segment(point(2.57, 2.959, visible=faux), point(2.57, -2.479, visible=faux), couleur="gris", trait="tirets")
   segment(A, P, couleur="orange", epaisseur=2)
   vecteur(A, point(1.297, 0.628, visible=faux), couleur="orange", epaisseur=2)
   segment(P, Q, couleur="orange", epaisseur=2)
   vecteur(P, point(0.024, 0.472, visible=faux), couleur="orange", epaisseur=2)
   segment(Q, R, couleur="orange", epaisseur=2)
   vecteur(Q, point(0.476, 2.671, visible=faux), couleur="orange", epaisseur=2)
   segment(R, S, couleur="orange", epaisseur=2)
   vecteur(R, point(1.39, 4.293, visible=faux), couleur="orange", epaisseur=2)
   vecteur(O, point(-0.259, -0.408, visible=faux), couleur="noir", epaisseur=2)
   texte(-0.309, -0.658, "i⃗")
   vecteur(O, point(0.966, -0.109, visible=faux), couleur="noir", epaisseur=2)
   texte(1.166, -0.389, "j⃗")
   vecteur(O, point(0, 0.906, visible=faux), couleur="noir", epaisseur=2)
   texte(-0.25, 0.906, "k⃗")
   ```

3. **Distance between the two lines.** They are parallel: it is the distance from ~R~ to $(AP)$. Let ~H~ be the orthogonal projection of ~R~ onto $(AP)$, with $\overrightarrow{PH}=\lambda\vec{u}$. Since $\overrightarrow{HR}=\overrightarrow{PR}-\lambda\vec{u}$ is orthogonal to $\vec{u}$:

   $$\lambda=\dfrac{\overrightarrow{PR}\cdot\vec{u}}{\|\vec{u}\|^2}$$

   With $\overrightarrow{PR}\begin{pmatrix}-2\\0\\4\end{pmatrix}$, we find $\lambda=\dfrac{2-8}{6}=-1$. So $H(3\,;2\,;2)$ and $\overrightarrow{HR}\begin{pmatrix}-3\\-1\\2\end{pmatrix}$: **the distance is $\sqrt{14}$ cm, about ~3.74~ cm**.

   **Distance from ~O~ to the line $(AP)$.** Let ~G~ be the orthogonal projection of ~O~. Since $\overrightarrow{PO}\begin{pmatrix}-2\\-1\\0\end{pmatrix}$, we have $\overrightarrow{PO}\cdot\vec{u}=3$. So $\overrightarrow{PG}=\dfrac{1}{2}\vec{u}$ and $G(1.5\,;0.5\,;-1)$. Hence:

   $$\begin{align*} OG &= \sqrt{2.25+0.25+1} \\ &= \sqrt{3.5} \\ &= \dfrac{\sqrt{14}}{2} \end{align*}$$

   **The shift is twice the distance from ~O~ to $(AP)$.**

   **Explanation.** At each mirror, the line of the reflected ray is the image of the line of the incoming ray under reflection in the plane of the mirror. Each of these reflections changes the sign of one coordinate. One after the other, they send the point $(x\,;y\,;z)$ to $(-x\,;-y\,;-z)$. So the outgoing line is the image of $(AP)$ under point symmetry about ~O~. **The point ~O~ is halfway between the two lines**, hence the factor ~2~.
