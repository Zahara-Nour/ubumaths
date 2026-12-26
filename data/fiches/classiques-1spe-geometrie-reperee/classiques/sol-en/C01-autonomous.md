We turn "arriving at the same time" into an equality of distances, then we square it to obtain the equation of a circle.

1. Let ~v~ be the speed of the slow boat; that of the fast boat is ~2v~. The durations of the journeys are $\dfrac{MB}{v}$ and $\dfrac{MA}{2v}$. They are equal if and only if **~MA=2MB~**.

   Both sides are positive or zero, so this equality is equivalent to ~MA^2=4MB^2~. With $M(x\,;y)$, the following equalities are equivalent:

   $$\begin{align*} MA^2 &= 4MB^2 \\ x^2+y^2 &= 4(x^2-12x+36+y^2) \\ 0 &= 3x^2+3y^2-48x+144 \\ 0 &= x^2+y^2-16x+48 \\ 16 &= (x-8)^2+y^2 \end{align*}$$

   So the set $\mathcal{C}$ is **the circle with centre $\Omega(8\,;0)$ and radius ~4~**. To draw it, we can notice that it passes through $(4\,;0)$, $(12\,;0)$ and $K(8\,;4)$.

2. The slow boat arrives at ~M~ first if and only if $\dfrac{MB}{v}<\dfrac{MA}{2v}$, that is, ~MA>2MB~. Lengths are positive, so this is equivalent to ~MA^2-4MB^2>0~. Now:

   $$\begin{align*} &MA^2-4MB^2 \\ &= -3(x^2+y^2-16x+48) \\ &= -3\left((x-8)^2+y^2-16\right) \end{align*}$$

   This number is strictly positive if and only if ~(x-8)^2+y^2<16~, that is, $\Omega M<4$. The required set is **the inside of the circle $\mathcal{C}$**, without the circle itself. We compare:

   $$\begin{align*} \Omega P &= \sqrt{(9-8)^2+3^2}=\sqrt{10}<4 \\ \Omega Q &= \sqrt{(6-8)^2+4^2}=\sqrt{20}>4 \end{align*}$$

   **The slow boat arrives before the fast boat at ~P~, but not at ~Q~.**

   ```figure
   fenetre: -1 ; 13.4 ; -4.6 ; 5
   axes: oui
   graduations: non
   taille: grande
   description: The circle with centre Ω(8 ; 0) and radius 4, the points A, B and K. The port P is inside the circle, the port Q is outside.
   ---
   Ω = point(8, 0, etiquette="haut-droite")
   cercle(Ω, 4, couleur="bleu", epaisseur=2)
   A = point(0, 0, etiquette="haut-gauche")
   B = point(6, 0, etiquette="haut")
   K = point(8, 4, etiquette="haut")
   P = point(9, 3, etiquette="droite", couleur="orange")
   Q = point(6, 4, etiquette="gauche", couleur="orange")
   E = point(4, 0, etiquette="aucune")
   F = point(12, 0, etiquette="aucune")
   texte(3.6, -0.6, "4")
   texte(6, -0.6, "6")
   texte(8, -0.6, "8")
   texte(12.6, -0.6, "12")
   ```

3. If ~k=1~, we are looking for the points such that ~MA=MB~: this is **the perpendicular bisector of $[AB]$**, with equation ~x=3~.

   If $k\neq1$, the numbers ~MA~ and ~kMB~ are positive or zero. So the following equalities are equivalent:

   $$\begin{align*} MA^2 &= k^2MB^2 \\ x^2+y^2 &= k^2(x^2-12x+36+y^2) \\ 0 &= (k^2-1)(x^2+y^2) \\ &\ \ \ -12k^2x+36k^2 \end{align*}$$

   Since $k^2-1\neq0$, we can divide by ~k^2-1~. Let $u=\dfrac{6k^2}{k^2-1}$; we obtain $x^2-2ux+y^2+\dfrac{36k^2}{k^2-1}=0$, that is:

   $$(x-u)^2+y^2=u^2-\dfrac{36k^2}{k^2-1}$$

   We calculate the right-hand side:

   $$\begin{align*} &\dfrac{36k^4}{(k^2-1)^2}-\dfrac{36k^2}{k^2-1} \\ &= \dfrac{36k^4-36k^2(k^2-1)}{(k^2-1)^2} \\ &= \dfrac{36k^2}{(k^2-1)^2} \end{align*}$$

   This number is strictly positive: the required set is **the circle with centre $\left(\dfrac{6k^2}{k^2-1}\,;0\right)$ and radius $\dfrac{6k}{|k^2-1|}$**.

   Check: for ~k=2~, the ~x~-coordinate of the centre is $\dfrac{24}{3}=8$ and the radius is $\dfrac{12}{3}=4$. This is the circle $\mathcal{C}$ again.
