A vector in the plane has two coordinates, a vector in space has three. With four or more coordinates, we can no longer draw, but we can still calculate. These calculations are used, for example, to balance a chemical reaction.

**Tool 1: vectors with $n$ coordinates.** Let $n$ be an integer greater than or equal to ~1~. A **vector in $\mathbb{R}^n$** is a list of $n$ real numbers $(x_1\,;x_2\,;\ldots\,;x_n)$, its coordinates. The zero vector $\vec{0}$ has all its coordinates equal to zero. As in the plane and in space, we add two vectors, and we multiply a vector by a real number, coordinate by coordinate. A **linear combination** of $\vec{f}$ and $\vec{g}$ is a vector of the form $x\vec{f}+y\vec{g}$, where $x$ and $y$ are real numbers; the same goes for three or more vectors.

For example, in $\mathbb{R}^4$, with $\vec{f}=(1\,;2\,;0\,;1)$ and $\vec{g}=(0\,;1\,;1\,;0)$:

$$2\vec{f}-\vec{g}=(2\,;3\,;-1\,;2)$$

**Tool 2: linearly independent and linearly dependent families.** When all its coefficients are zero, a linear combination always equals $\vec{0}$. A family of vectors is **linearly independent** if this is the only way of obtaining $\vec{0}$; it is **linearly dependent** if we can also obtain $\vec{0}$ with coefficients that are not all zero.

Let us go back to $\vec{f}$ and $\vec{g}$, and let $\vec{m}=(2\,;3\,;-1\,;2)$.

- The family $(\vec{f},\vec{g},\vec{m})$ is linearly dependent: we saw that $\vec{m}=2\vec{f}-\vec{g}$, so $2\vec{f}-\vec{g}-\vec{m}=\vec{0}$, with coefficients ~2~, ~-1~ and ~-1~.
- The family $(\vec{f},\vec{g})$ is linearly independent: $x\vec{f}+y\vec{g}=(x\,;2x+y\,;y\,;x)$. If this vector is zero, then $x=0$ (first coordinate) and $y=0$ (third coordinate).

1. In $\mathbb{R}^4$, let $\vec{u}=(1\,;0\,;2\,;-1)$, $\vec{v}=(0\,;1\,;1\,;3)$, $\vec{w}=(3\,;-2\,;4\,;-9)$ and $\vec{r}=(1\,;1\,;1\,;1)$.
   a. Work out $2\vec{u}-\vec{v}$.
   b. Find two real numbers $x$ and $y$ such that $\vec{w}=x\vec{u}+y\vec{v}$.
   c. Prove that $\vec{r}$ is not a linear combination of $\vec{u}$ and $\vec{v}$.
   d. Is the family $(\vec{u},\vec{v})$ linearly independent? What about the family $(\vec{u},\vec{v},\vec{w})$?
2. The link with geometry. Recall that three vectors in space are coplanar if and only if one of them is a linear combination of the other two, and that three non-coplanar vectors form a basis of space.
   a. Prove that two vectors form a linearly dependent family if and only if they are collinear.
   b. Prove that three vectors form a linearly dependent family if and only if one of them is a linear combination of the other two.
   c. Complete: in space, three vectors form a linearly independent family if and only if they are not …
3. A family of vectors in $\mathbb{R}^n$ is a **basis** of $\mathbb{R}^n$ if every vector in $\mathbb{R}^n$ can be written in exactly one way as a linear combination of the vectors in the family. In $\mathbb{R}^4$, let $\vec{a}=(1\,;0\,;0\,;0)$, $\vec{b}=(1\,;1\,;0\,;0)$, $\vec{c}=(1\,;1\,;1\,;0)$ and $\vec{d}=(1\,;1\,;1\,;1)$.
   a. Work out the coordinates of $x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d}$, then prove that the family $(\vec{a},\vec{b},\vec{c},\vec{d})$ is linearly independent.
   b. Let $(x_1\,;x_2\,;x_3\,;x_4)$ be any vector in $\mathbb{R}^4$. Express $x$, $y$, $z$ and $t$ in terms of its coordinates so that it equals $x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d}$. Conclude.
   c. Write $(5\,;3\,;2\,;-1)$ as a linear combination of $\vec{a}$, $\vec{b}$, $\vec{c}$ and $\vec{d}$.
4. Three vectors in the plane. We consider three vectors in $\mathbb{R}^2$.
   a. Suppose that two of them are collinear. Prove that the family of three vectors is linearly dependent.
   b. Suppose that two of them are not collinear. What do these two vectors form? Deduce that the family of three vectors is still linearly dependent.
5. A chemical reaction. We assume that the result of question 4) generalises: $n+1$ vectors in $\mathbb{R}^n$ always form a linearly dependent family.

   When it burns, propane $\text{C}_3\text{H}_8$ reacts with oxygen $\text{O}_2$; carbon dioxide $\text{CO}_2$ and water $\text{H}_2\text{O}$ are formed. We represent each molecule by a vector in $\mathbb{R}^3$: its number of carbon atoms, then of hydrogen atoms, then of oxygen atoms. So propane is represented by $\vec{p}=(3\,;8\,;0)$. Let $\vec{q}$, $\vec{k}$ and $\vec{h}$ be the vectors of oxygen, carbon dioxide and water.
   a. Write down the coordinates of $\vec{q}$, $\vec{k}$ and $\vec{h}$. Without any calculation, what can we say about the family $(\vec{p},\vec{q},\vec{k},\vec{h})$?
   b. Prove that $x\vec{p}+y\vec{q}+z\vec{k}+t\vec{h}=\vec{0}$ if and only if $y=5x$, $z=-3x$ and $t=-4x$.
   c. Balancing a reaction means finding how many molecules of each kind are needed for each atom to be counted as many times before as after. Balance the combustion of propane with the smallest possible integers. Are there any other ways of balancing it?
