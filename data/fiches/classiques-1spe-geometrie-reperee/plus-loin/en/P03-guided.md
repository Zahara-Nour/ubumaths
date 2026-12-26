The perpendicular bisector of a segment consists of the points equidistant from two points. Can we compare a point with two circles of different radii in the same way? To do so, we use a number that measures the position of a point relative to a circle, its power. The coordinate system is orthonormal.

**A new tool: the power of a point**

Let $\mathcal{C}$ be a circle with centre $\Omega$ and radius ~R~, and let $M$ be a point of the plane. The **power** of $M$ with respect to $\mathcal{C}$ is the number:

$$p(M)=\Omega M^2-R^2$$

**Example.** Let $\mathcal{C}$ be the circle with centre $\Omega(1\,;2)$ and radius ~3~. For $M(5\,;5)$, $\Omega M^2=4^2+3^2=25$, so $p(M)=25-9=16$. For $N(1\,;3)$, $\Omega N^2=1$, so $p(N)=1-9=-8$. So a power can be negative.

For two circles $\mathcal{C}_1$ and $\mathcal{C}_2$, let $p_1(M)$ and $p_2(M)$ be the powers of $M$ with respect to each of them. When the set of points $M$ such that $p_1(M)=p_2(M)$ is a line, it is called the **radical axis** of the two circles.

1. Understanding the power. Let $\mathcal{C}$ be a circle with centre $\Omega(a\,;b)$ and radius ~R~.
   a. What is the sign of $p(M)$ if $M$ is outside $\mathcal{C}$? on $\mathcal{C}$? inside $\mathcal{C}$?
   b. Prove that $p(M)=x^2+y^2-2ax-2by+a^2+b^2-R^2$ for every point $M(x\,;y)$. How is this expression related to the expanded equation of the circle? For the circle with equation ~x^2+y^2-6x+5=0~, work out the power of the point $(1\,;4)$ without finding the centre.
   c. Let $M$ be a point outside $\mathcal{C}$ and $T$ a point on $\mathcal{C}$ such that the line $(MT)$ is a tangent to the circle. Prove that $MT^2=p(M)$.
2. Two intersecting circles. Let $\mathcal{C}_1$ be the circle with equation ~x^2+y^2-25=0~ and $\mathcal{C}_2$ the circle with centre $(5\,;5)$ and radius $\sqrt{5}$.
   a. Check that $\mathcal{C}_2$ has equation ~x^2+y^2-10x-10y+45=0~.
   b. Prove that $p_1(M)=p_2(M)$ is equivalent to ~x+y=7~, where $M(x\,;y)$.
   c. Why must a point common to both circles lie on the line with equation ~x+y=7~? Work out the coordinates of the common points. What does the radical axis represent here?
   d. Prove that the radical axis is perpendicular to the line through the centres.
3. Two circles with no common points. Let $\mathcal{C}_3$ be the circle with centre $O$ and radius ~2~, and $\mathcal{C}_4$ the circle with centre $(8\,;0)$ and radius ~4~.
   a. Write down an expanded equation of each circle, then find their radical axis.
   b. Let $M$ be a point on this axis, with y-coordinate ~y~. Express $p_3(M)$ in terms of ~y~ and deduce that $M$ is outside both circles.
   c. From $M$, we draw a tangent to $\mathcal{C}_3$, at $T$, and a tangent to $\mathcal{C}_4$, at $U$. Compare $MT$ and $MU$.
4. The general case. Let $\mathcal{C}$ and $\mathcal{C}'$ be two circles with centres $\Omega(a\,;b)$ and $\Omega'(c\,;d)$, and radii ~R~ and $R'$. Let $p(M)$ and $p'(M)$ be the powers of $M(x\,;y)$.
   a. Prove that $p(M)-p'(M)=2(c-a)x+2(d-b)y+k$, where ~k~ is a real number that does not depend on $M$.
   b. Suppose that the centres are distinct. Prove that the set of points $M$ such that $p(M)=p'(M)$ is a line, perpendicular to $(\Omega\Omega')$.
   c. What happens if the two circles have the same centre and different radii?
5. Three circles. To the circles $\mathcal{C}_3$ and $\mathcal{C}_4$ of question 3), we add the circle $\mathcal{C}_5$ with centre $(2\,;6)$ and radius ~1~.

   ```figure
   fenetre: -3 ; 13 ; -5 ; 8
   taille: grande
   axes: oui
   graduations: non
   description: Three circles with no common points: C₃ with centre O and radius 2, C₄ with centre (8 ; 0) and radius 4, C₅ with centre (2 ; 6) and radius 1.
   ---
   O3 = point(0, 0, couleur="bleu", etiquette="aucune")
   O4 = point(8, 0, couleur="orange", etiquette="aucune")
   O5 = point(2, 6, couleur="vert", etiquette="aucune")
   c3 = cercle(O3, rayon=2, couleur="bleu")
   c4 = cercle(O4, rayon=4, couleur="orange")
   c5 = cercle(O5, rayon=1, couleur="vert")
   texte(-1.9, 1.9, "C₃", couleur="bleu")
   texte(11.6, 3.5, "C₄", couleur="orange")
   texte(3.5, 6.9, "C₅", couleur="vert")
   ```

   a. Write down an expanded equation of $\mathcal{C}_5$, then prove that the radical axis of $\mathcal{C}_3$ and $\mathcal{C}_5$ has equation ~4x+12y-43=0~.
   b. Work out the coordinates of the point $I$ common to this line and to the radical axis of $\mathcal{C}_3$ and $\mathcal{C}_4$.
   c. Without working out an equation, prove that $I$ also lies on the radical axis of $\mathcal{C}_4$ and $\mathcal{C}_5$.
   d. Work out $p_3(I)$. Deduce that the points of contact of the six tangents from $I$ to the three circles lie on one circle. Give its centre and its radius.
