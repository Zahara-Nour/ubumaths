How can we find, with a single calculation, a vector orthogonal to two given vectors? With the **vector product**, a tool studied in higher education. We are going to see that it also gives areas, volumes and distances. The space has an orthonormal coordinate system.

**Definition.** The **vector product** of the vectors $\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$ and $\vec{v}\begin{pmatrix}a'\\b'\\c'\end{pmatrix}$ is the vector written $\vec{u}\times\vec{v}$ (we say "u cross v"), with coordinates:

$$\begin{pmatrix}bc'-cb'\\ca'-ac'\\ab'-ba'\end{pmatrix}$$

**How to find them again.** We write the coordinates of the two vectors side by side, then copy the first two rows underneath. Here is the table for $\vec{u}\begin{pmatrix}1\\2\\2\end{pmatrix}$ and $\vec{v}\begin{pmatrix}2\\1\\-2\end{pmatrix}$:

| Row | $\vec{u}$ | $\vec{v}$ |
| --- | --- | --- |
| 1 | $1$ | $2$ |
| 2 | $2$ | $1$ |
| 3 | $2$ | $-2$ |
| 4 | $1$ | $2$ |
| 5 | $2$ | $1$ |

We calculate three "cross-multiplications": top left number times bottom right number, minus bottom left number times top right number.

- Rows 2 and 3: $2\times(-2)-2\times1=-6$.
- Rows 3 and 4: $2\times2-1\times(-2)=6$.
- Rows 4 and 5: $1\times1-2\times2=-3$.

So $\vec{u}\times\vec{v}\begin{pmatrix}-6\\6\\-3\end{pmatrix}$.

```figure
fenetre: -1.3 ; 3.877 ; -0.946 ; 3.15
taille: moyenne
description: Seen in perspective, two vectors drawn from the same point and the parallelogram built on these two vectors. Their vector product is drawn from the same point.
---
polygone(point(0, 0, visible=faux), point(2.296, -0.496, visible=faux), point(3.477, -0.199, visible=faux), point(1.181, 0.297, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15)
vecteur(point(0, 0, visible=faux), point(2.296, -0.496, visible=faux), couleur="bleu", epaisseur=3)
vecteur(point(0, 0, visible=faux), point(1.181, 0.297, visible=faux), couleur="bleu", epaisseur=3)
vecteur(point(0, 0, visible=faux), point(0, 2.85, visible=faux), couleur="orange", epaisseur=3)
texte(1.148, -0.548, "u")
texte(0.541, 0.509, "v")
texte(-0.62, 2.35, "u × v")
```

1. **Orthogonality and area.** Let $\vec{u}$ and $\vec{v}$ be two vectors. Prove that $\vec{u}\times\vec{v}$ is orthogonal to $\vec{u}$ and to $\vec{v}$, then that:

   $$\|\vec{u}\times\vec{v}\|^2+(\vec{u}\cdot\vec{v})^2=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

   Deduce that $\vec{u}\times\vec{v}=\vec{0}$ if and only if $\vec{u}$ and $\vec{v}$ are collinear and that, otherwise, $\|\vec{u}\times\vec{v}\|$ is the area of the parallelogram built on $\vec{u}$ and $\vec{v}$.
2. **A plane.** We are given $A(1\,;0\,;0)$, $B(0\,;2\,;0)$ and $C(0\,;0\,;3)$. Using a vector product, find a Cartesian equation of the plane $(ABC)$ and the area of the triangle $ABC$. Calculate the distance from $O$ to the plane $(ABC)$, then, in two ways, the volume of the tetrahedron $OABC$.
3. **A volume.** Let $SIJK$ be a tetrahedron. Prove that its volume is:

   $$\dfrac{1}{6}\left|\left(\overrightarrow{SI}\times\overrightarrow{SJ}\right)\cdot\overrightarrow{SK}\right|$$

   You may use the orthogonal projection $L$ of $K$ onto the plane $(SIJ)$. With the points in question 2), calculate the volume of the tetrahedron $ABCD$, where $D(1\,;2\,;3)$. Is the point $E(2\,;-2\,;0)$ in the plane $(ABC)$?
4. **The distance between two lines.** We use the vectors $\vec{u}\begin{pmatrix}1\\2\\2\end{pmatrix}$ and $\vec{v}\begin{pmatrix}2\\1\\-2\end{pmatrix}$ of the example again. The line $d_1$ passes through $O$ with direction vector $\vec{u}$. The line $d_2$ passes through $G(1\,;3\,;1)$ with direction vector $\vec{v}$. Let $M$ be a point of $d_1$ and $N$ a point of $d_2$. Prove that $\overrightarrow{MN}\cdot(\vec{u}\times\vec{v})$ does not depend on $M$ and $N$. Deduce the shortest distance between a point of $d_1$ and a point of $d_2$, and the points $M$ and $N$ for which it is reached.
