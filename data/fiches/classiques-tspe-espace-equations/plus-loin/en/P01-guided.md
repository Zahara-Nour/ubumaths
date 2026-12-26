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

1. **A vector orthogonal to the other two.** Let $\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$ and $\vec{v}\begin{pmatrix}a'\\b'\\c'\end{pmatrix}$ be two vectors.
   a. Prove that $\vec{u}\times\vec{v}$ is orthogonal to $\vec{u}$ and to $\vec{v}$.
   b. Prove that $\vec{v}\times\vec{u}=-\left(\vec{u}\times\vec{v}\right)$.
2. **An area.**
   a. By expanding both sides, prove that:

      $$\|\vec{u}\times\vec{v}\|^2+(\vec{u}\cdot\vec{v})^2=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

   b. Suppose that $\vec{u}$ and $\vec{v}$ are not zero, and let $\theta$ be the angle between these vectors, with $0^\circ\leqslant\theta\leqslant180^\circ$. Prove that $\|\vec{u}\times\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$. Deduce that, if $\vec{u}$ and $\vec{v}$ are not collinear, this number is the area of the parallelogram built on $\vec{u}$ and $\vec{v}$.
   c. Prove that $\vec{u}\times\vec{v}=\vec{0}$ if and only if $\vec{u}$ and $\vec{v}$ are collinear. Deduce a normal vector to a plane whose direction vectors are two non-collinear vectors $\vec{u}$ and $\vec{v}$.
3. **A plane.** We are given $A(1\,;0\,;0)$, $B(0\,;2\,;0)$ and $C(0\,;0\,;3)$.
   a. Calculate the coordinates and the norm of $\overrightarrow{AB}\times\overrightarrow{AC}$. Deduce a Cartesian equation of the plane $(ABC)$ and the area of the triangle $ABC$.
   b. Find the coordinates of the orthogonal projection $H$ of $O$ onto the plane $(ABC)$, then the distance $OH$.
   c. Calculate the volume of the tetrahedron $OABC$ in two ways.
4. **A volume.** Let $\vec{u}$ and $\vec{v}$ be two non-collinear vectors, $\vec{w}$ a vector and $S$ a point. We plot the points $I$, $J$ and $K$ such that $\overrightarrow{SI}=\vec{u}$, $\overrightarrow{SJ}=\vec{v}$ and $\overrightarrow{SK}=\vec{w}$. Let $\vec{n}=\vec{u}\times\vec{v}$.
   a. Let $L$ be the orthogonal projection of $K$ onto the plane $(SIJ)$. Prove that $KL=\dfrac{|\vec{n}\cdot\vec{w}|}{\|\vec{n}\|}$.
   b. A **parallelepiped** is a solid whose six faces are parallelograms; its volume is the product of the area of a base and the corresponding height. Suppose that $K$ is not in the plane $(SIJ)$. Prove that the volume of the parallelepiped with edges $[SI]$, $[SJ]$ and $[SK]$ is $|(\vec{u}\times\vec{v})\cdot\vec{w}|$, and that the volume of the tetrahedron $SIJK$ is one sixth of it.
   c. What condition on $(\vec{u}\times\vec{v})\cdot\vec{w}$ tells us that the vectors $\vec{u}$, $\vec{v}$ and $\vec{w}$ are coplanar?
   d. With the points in question 3), we are also given $D(1\,;2\,;3)$ and $E(2\,;-2\,;0)$. Calculate the volume of the tetrahedron $ABCD$. Is the point $E$ in the plane $(ABC)$?
5. **The distance between two lines.** We use $\vec{u}\begin{pmatrix}1\\2\\2\end{pmatrix}$, $\vec{v}\begin{pmatrix}2\\1\\-2\end{pmatrix}$ and $\vec{n}=\vec{u}\times\vec{v}$, calculated above, again. The line $d_1$ passes through $O$ with direction vector $\vec{u}$. The line $d_2$ passes through $G(1\,;3\,;1)$ with direction vector $\vec{v}$.
   a. Calculate $\overrightarrow{OG}\cdot\vec{n}$. Deduce that $d_1$ and $d_2$ are not coplanar.
   b. Let $M$ be a point of $d_1$ and $N$ a point of $d_2$. Prove that $\overrightarrow{MN}\cdot\vec{n}=9$, then that $MN\geqslant1$.
   c. Find $M$ and $N$ such that $\overrightarrow{MN}=\dfrac{1}{9}\vec{n}$. What is the shortest distance between a point of $d_1$ and a point of $d_2$?
