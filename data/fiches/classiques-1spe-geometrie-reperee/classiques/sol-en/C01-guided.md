We turn "arriving at the same time" into an equality of distances, then we square it to obtain the equation of a circle.

1.
   a. The fast boat travels at speed ~2v~. The durations, in hours, are $\dfrac{MA}{2v}$ for the fast boat and $\dfrac{MB}{v}$ for the slow boat. Since ~v>0~, we can multiply by ~2v~: $\dfrac{MA}{2v}=\dfrac{MB}{v}$ is equivalent to **~MA=2MB~**.
   b. Similarly, ~MA>2MB~ is equivalent to $\dfrac{MA}{2v}>\dfrac{MB}{v}$: the fast boat's journey takes longer. **The slow boat arrives first.**

2.
   a. For $M(x\,;0)$, we have $MA=|x|$ and $MB=|x-6|$. So ~MA=2MB~ is equivalent to $|x|=2|x-6|$, that is, to ~x=2(x-6)~ or ~x=-2(x-6)~.

      The first equation gives ~x=12~. The second gives ~3x=12~, so ~x=4~. The two points on the axis are **$(4\,;0)$ and $(12\,;0)$**.

   b. We calculate the two distances:

      $$\begin{align*} KA &= \sqrt{8^2+4^2}=\sqrt{80} \\ KB &= \sqrt{(8-6)^2+4^2}=\sqrt{20} \end{align*}$$

      Now $\sqrt{80}=\sqrt{4\times20}=2\sqrt{20}$, so ~KA=2KB~: **the point ~K~ is suitable**.

3.
   a. The numbers ~MA~ and ~2MB~ are positive or zero. Two such numbers are equal if and only if their squares are equal. So ~MA=2MB~ is equivalent to ~MA^2=(2MB)^2~, that is, **~MA^2=4MB^2~**.
   b. We have ~MA^2=x^2+y^2~ and ~MB^2=(x-6)^2+y^2~. So the following equalities are equivalent:

      $$\begin{align*} MA^2 &= 4MB^2 \\ x^2+y^2 &= 4(x^2-12x+36+y^2) \\ 0 &= 3x^2+3y^2-48x+144 \\ 0 &= x^2+y^2-16x+48 \end{align*}$$

      In the last line, we have divided by ~3~.

   c. We complete the square: ~x^2-16x=(x-8)^2-64~. The equation is equivalent to ~(x-8)^2-64+y^2+48=0~, that is, ~(x-8)^2+y^2=16~. The required set is **the circle $\mathcal{C}$ with centre $\Omega(8\,;0)$ and radius ~4~**. The points $(4\,;0)$, $(12\,;0)$ and $K(8\,;4)$ are indeed on it.

4.
   a. We expand:

      $$\begin{align*} &MA^2-4MB^2 \\ &= x^2+y^2-4(x^2-12x+36+y^2) \\ &= -3x^2-3y^2+48x-144 \\ &= -3(x^2+y^2-16x+48) \end{align*}$$

      Lengths are positive, so ~MA>2MB~ is equivalent to ~MA^2-4MB^2>0~, that is, to ~x^2+y^2-16x+48<0~ (we divide by ~-3~, so the inequality sign changes direction). According to question 3) c), this can be written ~(x-8)^2+y^2<16~, that is, $\Omega M^2<16$, or $\Omega M<4$. The slow boat arrives first **if and only if ~M~ is strictly inside $\mathcal{C}$**.

   b. We compare the distances to the centre with the radius ~4~:

      $$\begin{align*} \Omega P &= \sqrt{(9-8)^2+3^2}=\sqrt{10}<4 \\ \Omega Q &= \sqrt{(6-8)^2+4^2}=\sqrt{20}>4 \end{align*}$$

      The port ~P~ is inside the circle, the port ~Q~ is outside. **The slow boat arrives before the fast boat at ~P~, but not at ~Q~.**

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

5.
   a. For ~k=1~, we are looking for the points such that ~MA=MB~: this is **the perpendicular bisector of $[AB]$**. It is perpendicular to the ~x~-axis and passes through the midpoint $(3\,;0)$ of $[AB]$: its equation is ~x=3~.
   b. Since ~k>0~, the numbers ~MA~ and ~kMB~ are positive or zero. So the following equalities are equivalent:

      $$\begin{align*} MA^2 &= k^2MB^2 \\ x^2+y^2 &= k^2(x^2-12x+36+y^2) \\ 0 &= (k^2-1)(x^2+y^2) \\ &\ \ \ -12k^2x+36k^2 \end{align*}$$

      Since ~k>0~ and $k\neq1$, we have $k^2-1\neq0$. Dividing by ~k^2-1~, we obtain the equation in the question.

   c. Let $u=\dfrac{6k^2}{k^2-1}$. The equation can be written $x^2-2ux+y^2+\dfrac{36k^2}{k^2-1}=0$, that is:

      $$(x-u)^2+y^2=u^2-\dfrac{36k^2}{k^2-1}$$

      We calculate the right-hand side:

      $$\begin{align*} &\dfrac{36k^4}{(k^2-1)^2}-\dfrac{36k^2}{k^2-1} \\ &= \dfrac{36k^4-36k^2(k^2-1)}{(k^2-1)^2} \\ &= \dfrac{36k^2}{(k^2-1)^2} \end{align*}$$

      This number is strictly positive. Its square root is $\dfrac{6k}{|k^2-1|}$, because ~6k>0~. So the required set is **the circle with centre $\left(\dfrac{6k^2}{k^2-1}\,;0\right)$ and radius $\dfrac{6k}{|k^2-1|}$**.

   d. For ~k=2~, the ~x~-coordinate of the centre is $\dfrac{6\times4}{3}=8$ and the radius is $\dfrac{6\times2}{3}=4$. **This is the circle $\mathcal{C}$ again.**
