A vector in the plane has two coordinates, a vector in space has three. With four or more coordinates, we can no longer draw, but we can still calculate. These calculations are used, for example, to balance a chemical reaction.

**Tool 1: vectors with $n$ coordinates.** Let $n$ be an integer greater than or equal to ~1~. A **vector in $\mathbb{R}^n$** is a list of $n$ real numbers $(x_1\,;x_2\,;\ldots\,;x_n)$, its coordinates. The zero vector $\vec{0}$ has all its coordinates equal to zero. As in the plane and in space, we add two vectors, and we multiply a vector by a real number, coordinate by coordinate. A **linear combination** of $\vec{f}$ and $\vec{g}$ is a vector of the form $x\vec{f}+y\vec{g}$, where $x$ and $y$ are real numbers; the same goes for three or more vectors.

For example, in $\mathbb{R}^4$, with $\vec{f}=(1\,;2\,;0\,;1)$ and $\vec{g}=(0\,;1\,;1\,;0)$:

$$2\vec{f}-\vec{g}=(2\,;3\,;-1\,;2)$$

**Tool 2: linearly independent and linearly dependent families.** When all its coefficients are zero, a linear combination always equals $\vec{0}$. A family of vectors is **linearly independent** if this is the only way of obtaining $\vec{0}$; it is **linearly dependent** if we can also obtain $\vec{0}$ with coefficients that are not all zero.

Let us go back to $\vec{f}$ and $\vec{g}$, and let $\vec{m}=(2\,;3\,;-1\,;2)$.

- The family $(\vec{f},\vec{g},\vec{m})$ is linearly dependent: we saw that $\vec{m}=2\vec{f}-\vec{g}$, so $2\vec{f}-\vec{g}-\vec{m}=\vec{0}$, with coefficients ~2~, ~-1~ and ~-1~.
- The family $(\vec{f},\vec{g})$ is linearly independent: $x\vec{f}+y\vec{g}=(x\,;2x+y\,;y\,;x)$. If this vector is zero, then $x=0$ (first coordinate) and $y=0$ (third coordinate).

**Tool 3: bases.** A family of vectors in $\mathbb{R}^n$ is a **basis** of $\mathbb{R}^n$ if every vector in $\mathbb{R}^n$ can be written in exactly one way as a linear combination of the vectors in the family. For example, $(1\,;0)$ and $(0\,;1)$ form a basis of $\mathbb{R}^2$: the only possible way of writing $(x_1\,;x_2)$ is $x_1\times(1\,;0)+x_2\times(0\,;1)$.

1. In $\mathbb{R}^4$, let $\vec{u}=(1\,;0\,;2\,;-1)$, $\vec{v}=(0\,;1\,;1\,;3)$, $\vec{w}=(3\,;-2\,;4\,;-9)$ and $\vec{r}=(1\,;1\,;1\,;1)$. Are the vectors $\vec{w}$ and $\vec{r}$ linear combinations of $\vec{u}$ and $\vec{v}$? Are the families $(\vec{u},\vec{v})$, $(\vec{u},\vec{v},\vec{w})$ and $(\vec{u},\vec{v},\vec{r})$ linearly independent or linearly dependent?
2. Prove that three vectors form a linearly dependent family if and only if one of them is a linear combination of the other two. For three vectors in space, what is this situation called? Then prove that three vectors in $\mathbb{R}^2$ always form a linearly dependent family.
3. In $\mathbb{R}^4$, let $\vec{a}=(1\,;0\,;0\,;0)$, $\vec{b}=(1\,;1\,;0\,;0)$, $\vec{c}=(1\,;1\,;1\,;0)$ and $\vec{d}=(1\,;1\,;1\,;1)$. Prove that the family $(\vec{a},\vec{b},\vec{c},\vec{d})$ is a basis of $\mathbb{R}^4$, then write $(5\,;3\,;2\,;-1)$ as a linear combination of these four vectors.
4. When it burns, propane $\text{C}_3\text{H}_8$ reacts with oxygen $\text{O}_2$; carbon dioxide $\text{CO}_2$ and water $\text{H}_2\text{O}$ are formed. Balancing this reaction means finding how many molecules of each kind are needed for each atom to be counted as many times before as after.

   We represent each molecule by a vector in $\mathbb{R}^3$: its number of carbon atoms, then of hydrogen atoms, then of oxygen atoms. So propane is represented by $\vec{p}=(3\,;8\,;0)$. We assume that, in $\mathbb{R}^n$, a family of $n+1$ vectors is always linearly dependent.

   Explain why some linear combination of the four molecule vectors is zero with coefficients that are not all zero. Find all the zero combinations, then balance the reaction with the smallest possible integers. Are there any other ways of balancing it?
