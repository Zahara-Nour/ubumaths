In the plane, the points equidistant from $A$ and $B$ form a line, and the points at a given distance from a centre form a circle. What do these sets become in space? Everything is worked out as in the plane, with one more coordinate.

**Tool 1: three coordinates**

An **orthonormal coordinate system in space** consists of three axes with the same origin $O$, perpendicular to one another, with the same unit. A point has three coordinates $(x\,;y\,;z)$: we move ~x~ along the first axis, ~y~ parallel to the second axis, then ~z~ upwards. Here, the point $E$ has coordinates $(2\,;3\,;4)$; $O$ and $E$ are two opposite vertices of a cuboid.

```figure
fenetre: -2.6 ; 4.9 ; -1.9 ; 5.4
description: The three axes of space in perspective and a cuboid with edges 2, 3 and 4 along these axes; the vertex opposite the origin O is the point E.
---
A0 = point(0, 0, visible=faux)
X1 = point(-1, -0.8, visible=faux)
Y1 = point(3, 0, visible=faux)
Z1 = point(0, 4, visible=faux)
XY = point(2, -0.8, visible=faux)
XZ = point(-1, 3.2, visible=faux)
YZ = point(3, 4, visible=faux)
X2 = point(-2, -1.6, visible=faux)
Y2 = point(4.4, 0, visible=faux)
Z2 = point(0, 5, visible=faux)
E = point(2, 3.2, couleur="orange", etiquette="bas-gauche")
segment(X1, X2, couleur="noir")
segment(Y1, Y2, couleur="noir")
segment(Z1, Z2, couleur="noir")
segment(A0, X1, couleur="noir", trait="tirets")
segment(A0, Y1, couleur="noir", trait="tirets")
segment(A0, Z1, couleur="noir", trait="tirets")
segment(X1, XY, couleur="bleu")
segment(XY, Y1, couleur="bleu")
segment(X1, XZ, couleur="bleu")
segment(XZ, Z1, couleur="bleu")
segment(Y1, YZ, couleur="bleu")
segment(YZ, Z1, couleur="bleu")
segment(XY, E, couleur="bleu")
segment(XZ, E, couleur="bleu")
segment(YZ, E, couleur="bleu")
texte(0.25, 0.25, "O", couleur="noir")
texte(-1.3, -0.65, "2", couleur="noir")
texte(3.2, -0.3, "3", couleur="noir")
texte(-0.3, 4.2, "4", couleur="noir")
texte(-2.2, -1.35, "x", couleur="noir")
texte(4.4, 0.3, "y", couleur="noir")
texte(0.3, 5, "z", couleur="noir")
```

The points with height ~z=0~ form the horizontal plane containing the first two axes (the **height** is the third coordinate).

The midpoint of a segment and the coordinates of a vector are worked out as in the plane. For example, with $E(2\,;3\,;4)$ and $G(4\,;3\,;0)$, the midpoint of $[EG]$ is $(3\,;3\,;2)$ and $\overrightarrow{EG}$ has coordinates $(2\,;0\,;-4)$.

**Tool 2: distance between two points** (formula proved in question 1)

For $A(x_A\,;y_A\,;z_A)$ and $B(x_B\,;y_B\,;z_B)$:

$$AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2+(z_B-z_A)^2}$$

For example, the distance from $O$ to the point $E(2\,;3\,;4)$ is $\sqrt{2^2+3^2+4^2}=\sqrt{29}$.

**Tool 3: equation of a plane (assumed)**

Let ~a~, ~b~, ~c~ and ~d~ be real numbers, with ~a~, ~b~ and ~c~ not all zero. The set of points $M(x\,;y\,;z)$ such that ~ax+by+cz=d~ is a **plane**. For example, the plane with equation ~x+y+z=3~ contains the point $(1\,;1\,;1)$, because ~1+1+1=3~, but not $O$, because $0\neq3$. The equation ~z=5~ is that of the horizontal plane at height ~5~.

**Tool 4: the sphere**

The **sphere** with centre $\Omega$ and radius ~R~ (~R>0~) is the set of points $M$ in space such that $\Omega M=R$. Both numbers are positive, so $\Omega M=R$ is equivalent to $\Omega M^2=R^2$: this is how we obtain the equation of the sphere. For example, the sphere with centre $O$ and radius ~2~ has equation ~x^2+y^2+z^2=4~.

1. Distance. The points $A$ and $B$ are two opposite vertices of a cuboid whose edges are parallel to the axes. Let $K(x_B\,;y_A\,;z_A)$ and $H(x_B\,;y_B\,;z_A)$.

   ```figure
   fenetre: -2.2 ; 5 ; -1.9 ; 3.4
   description: A cuboid in perspective, with A and B as two opposite vertices. K and H are two vertices of the bottom face: we go from A to K, from K to H, then up from H to B.
   ---
   A = point(0, 0, etiquette="haut-gauche")
   K = point(-1.5, -1.2, etiquette="bas-gauche")
   H = point(3, -1.2, etiquette="bas-droite")
   B = point(3, 1.8, etiquette="haut-gauche")
   P1 = point(4.5, 0, visible=faux)
   P2 = point(0, 3, visible=faux)
   P3 = point(-1.5, 1.8, visible=faux)
   P4 = point(4.5, 3, visible=faux)
   segment(A, K, couleur="bleu", trait="tirets")
   segment(A, P1, couleur="bleu", trait="tirets")
   segment(A, P2, couleur="bleu", trait="tirets")
   segment(K, H, couleur="bleu")
   segment(H, B, couleur="bleu")
   segment(K, P3, couleur="bleu")
   segment(P3, B, couleur="bleu")
   segment(H, P1, couleur="bleu")
   segment(P1, P4, couleur="bleu")
   segment(P4, B, couleur="bleu")
   segment(P4, P2, couleur="bleu")
   segment(P2, P3, couleur="bleu")
   segment(A, H, couleur="orange", trait="tirets")
   segment(A, B, couleur="orange")
   ```

   a. Justify the equalities $AK^2=(x_B-x_A)^2$ and $KH^2=(y_B-y_A)^2$. Deduce $AH^2$ using triangle $AKH$.
   b. In which right-angled triangle is the segment $[AB]$ the hypotenuse? Prove the formula given in tool 2.
   c. For practice: work out the distance between the points $(1\,;0\,;2)$ and $(3\,;3\,;8)$.
2. The perpendicular bisector plane. From now on, $A(1\,;2\,;0)$ and $B(3\,;0\,;4)$. We are looking for the points $M(x\,;y\,;z)$ equidistant from $A$ and $B$.
   a. Express $MA^2$ and $MB^2$ in terms of ~x~, ~y~ and ~z~, then expand.
   b. Prove that $MA=MB$ is equivalent to ~x-y+2z-5=0~. What type of set is this? It is called the **perpendicular bisector plane** of $[AB]$.
   c. Work out the coordinates of the midpoint $I$ of $[AB]$. Does it lie in this plane? What about the origin $O$?
   d. Work out the coordinates of $\overrightarrow{AB}$ and compare them with the coefficients of ~x~, ~y~ and ~z~ in the equation of the plane. Which property of lines in the plane does this bring to mind?
3. A sphere. Let $\Omega(1\,;2\,;2)$ and let $\mathcal{S}$ be the sphere with centre $\Omega$ passing through $O$.
   a. Work out the radius of $\mathcal{S}$, then write down an equation of $\mathcal{S}$.
   b. Expand this equation and write it in the form $x^2+y^2+z^2+mx+ny+pz=0$.
   c. The other way round: suppose we know only the expanded equation. Complete the square for ~x^2-2x~, ~y^2-4y~ and ~z^2-4z~, and recover the centre and the radius.
4. Slices of a sphere. We cut $\mathcal{S}$ by the horizontal plane with equation ~z=k~, where ~k~ is a real number. In this plane, a point is located by its first two coordinates ~x~ and ~y~, as in an orthonormal coordinate system of the plane.
   a. Prove that a point $M(x\,;y\,;k)$ lies on $\mathcal{S}$ if and only if ~(x-1)^2+(y-2)^2=9-(k-2)^2~.
   b. Describe the cross-section for ~k=0~, for ~k=5~, then for ~k=6~.
   c. Discuss the type of cross-section according to the value of ~k~.
5. Twice as far. Let $C(0\,;0\,;3)$. We are looking for the points $M(x\,;y\,;z)$ such that $MO=2MC$.
   a. Justify that $MO=2MC$ is equivalent to $MO^2=4MC^2$, then to ~x^2+y^2+z^2-8z+12=0~.
   b. Deduce the type of this set and its characteristic features.
