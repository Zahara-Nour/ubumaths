A fast boat leaves the point $A(0\,;0)$ and a slow boat leaves the point $B(6\,;0)$, at the same moment. They both travel in a straight line to a point ~M~ of the sea. The first one goes twice as fast as the second one. The coordinate system is orthonormal and the unit is the nautical mile. Which of the two arrives first?

```figure
fenetre: -1 ; 7.5 ; -1 ; 4
axes: oui
graduations: non
taille: moyenne
description: The points A and B on the x-axis, a point M above the axis, the segments MA and MB.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas")
M = point(5, 3, etiquette="haut")
segment(A, M, couleur="orange", epaisseur=2)
segment(B, M, couleur="bleu", epaisseur=2)
```

1. The condition. Let ~v~ be the speed of the slow boat, in nautical miles per hour.
   a. Express the duration of each boat's journey in terms of ~v~ and of the distances ~MA~ and ~MB~. Deduce that the two boats arrive at ~M~ at the same time if and only if ~MA=2MB~.
   b. Which boat arrives first when ~MA>2MB~?
2. Some points reached at the same time by the two boats.
   a. Let $M(x\,;0)$ be a point on the ~x~-axis. Show that ~MA=2MB~ is equivalent to $|x|=2|x-6|$. Deduce the two points on the axis which are suitable.
   b. Check that the point $K(8\,;4)$ is suitable too.
3. All the points reached at the same time. Let $M(x\,;y)$ be a point of the plane.
   a. Why is the equality ~MA=2MB~ equivalent to ~MA^2=4MB^2~?
   b. Show that ~MA=2MB~ is equivalent to ~x^2+y^2-16x+48=0~.
   c. Deduce that the set of points ~M~ such that ~MA=2MB~ is a circle $\mathcal{C}$. State its centre $\Omega$ and its radius.
4. Two ports.
   a. Show that $MA^2-4MB^2=-3(x^2+y^2-16x+48)$. Deduce that the slow boat arrives at ~M~ first if and only if ~M~ is strictly inside $\mathcal{C}$.
   b. The slow boat can take shelter in the port $P(9\,;3)$ or in the port $Q(6\,;4)$. In which one does it arrive before the fast boat?
5. Any ratio. Let ~k~ be a strictly positive number. We are looking for the points $M(x\,;y)$ such that ~MA=kMB~.
   a. What is this set when ~k=1~? Give an equation of it.
   b. Suppose that $k\neq1$. Show that ~MA=kMB~ is equivalent to:

      $$x^2+y^2-\dfrac{12k^2}{k^2-1}x+\dfrac{36k^2}{k^2-1}=0$$

   c. Deduce that the required set is the circle with centre $\left(\dfrac{6k^2}{k^2-1}\,;0\right)$ and radius $\dfrac{6k}{|k^2-1|}$.
   d. Check that this gives the result of question 3) c) again.

These circles are called **circles of Apollonius**, after a mathematician of Ancient Greece.

Source: Pappus of Alexandria, Mathematical Collection, Book VII, which describes a lost treatise by Apollonius, Plane Loci.
