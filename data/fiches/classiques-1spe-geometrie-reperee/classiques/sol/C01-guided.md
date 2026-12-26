On traduit « arriver en même temps » par une égalité de distances, puis on élève au carré pour obtenir l'équation d'un cercle.

1.
   a. Le bateau rapide va à la vitesse ~2v~. Les durées, en heures, sont $\dfrac{MA}{2v}$ pour le bateau rapide et $\dfrac{MB}{v}$ pour le bateau lent. Comme ~v>0~, on peut multiplier par ~2v~ : $\dfrac{MA}{2v}=\dfrac{MB}{v}$ équivaut à **~MA=2MB~**.
   b. De même, ~MA>2MB~ équivaut à $\dfrac{MA}{2v}>\dfrac{MB}{v}$ : le trajet du bateau rapide dure plus longtemps. **Le bateau lent arrive le premier.**

2.
   a. Pour $M(x\,;0)$, on a $MA=|x|$ et $MB=|x-6|$. Donc ~MA=2MB~ équivaut à $|x|=2|x-6|$, c'est-à-dire à ~x=2(x-6)~ ou ~x=-2(x-6)~.

      La première équation donne ~x=12~. La seconde donne ~3x=12~, soit ~x=4~. Les deux points de l'axe sont **$(4\,;0)$ et $(12\,;0)$**.

   b. On calcule les deux distances :

      $$\begin{align*} KA &= \sqrt{8^2+4^2}=\sqrt{80} \\ KB &= \sqrt{(8-6)^2+4^2}=\sqrt{20} \end{align*}$$

      Or $\sqrt{80}=\sqrt{4\times20}=2\sqrt{20}$, donc ~KA=2KB~ : **le point ~K~ convient**.

3.
   a. Les nombres ~MA~ et ~2MB~ sont positifs ou nuls. Deux nombres positifs ou nuls sont égaux si et seulement si leurs carrés sont égaux. Donc ~MA=2MB~ équivaut à ~MA^2=(2MB)^2~, soit **~MA^2=4MB^2~**.
   b. On a ~MA^2=x^2+y^2~ et ~MB^2=(x-6)^2+y^2~. Les égalités suivantes sont donc équivalentes :

      $$\begin{align*} MA^2 &= 4MB^2 \\ x^2+y^2 &= 4(x^2-12x+36+y^2) \\ 0 &= 3x^2+3y^2-48x+144 \\ 0 &= x^2+y^2-16x+48 \end{align*}$$

      À la dernière ligne, on a divisé par ~3~.

   c. On écrit la forme canonique : ~x^2-16x=(x-8)^2-64~. L'équation équivaut à ~(x-8)^2-64+y^2+48=0~, soit ~(x-8)^2+y^2=16~. L'ensemble cherché est **le cercle $\mathcal{C}$ de centre $\Omega(8\,;0)$ et de rayon ~4~**. On y retrouve les points $(4\,;0)$, $(12\,;0)$ et $K(8\,;4)$.

4.
   a. On développe :

      $$\begin{align*} &MA^2-4MB^2 \\ &= x^2+y^2-4(x^2-12x+36+y^2) \\ &= -3x^2-3y^2+48x-144 \\ &= -3(x^2+y^2-16x+48) \end{align*}$$

      Les longueurs sont positives, donc ~MA>2MB~ équivaut à ~MA^2-4MB^2>0~, c'est-à-dire à ~x^2+y^2-16x+48<0~ (on divise par ~-3~, le sens change). D'après la question 3) c), cela s'écrit ~(x-8)^2+y^2<16~, soit $\Omega M^2<16$, ou encore $\Omega M<4$. Le bateau lent arrive le premier **si et seulement si ~M~ est strictement à l'intérieur de $\mathcal{C}$**.

   b. On compare les distances au centre avec le rayon ~4~ :

      $$\begin{align*} \Omega P &= \sqrt{(9-8)^2+3^2}=\sqrt{10}<4 \\ \Omega Q &= \sqrt{(6-8)^2+4^2}=\sqrt{20}>4 \end{align*}$$

      Le port ~P~ est à l'intérieur du cercle, le port ~Q~ est à l'extérieur. **Le bateau lent arrive avant le bateau rapide en ~P~, mais pas en ~Q~.**

      ```figure
      fenetre: -1 ; 13.4 ; -4.6 ; 5
      axes: oui
      graduations: non
      taille: grande
      description: Le cercle de centre Ω(8 ; 0) et de rayon 4, les points A, B et K. Le port P est à l'intérieur du cercle, le port Q est à l'extérieur.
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
   a. Pour ~k=1~, on cherche les points tels que ~MA=MB~ : c'est **la médiatrice de $[AB]$**. Elle est perpendiculaire à l'axe des abscisses et passe par le milieu $(3\,;0)$ de $[AB]$ : son équation est ~x=3~.
   b. Comme ~k>0~, les nombres ~MA~ et ~kMB~ sont positifs ou nuls. Les égalités suivantes sont donc équivalentes :

      $$\begin{align*} MA^2 &= k^2MB^2 \\ x^2+y^2 &= k^2(x^2-12x+36+y^2) \\ 0 &= (k^2-1)(x^2+y^2) \\ &\ \ \ -12k^2x+36k^2 \end{align*}$$

      Comme ~k>0~ et $k\neq1$, on a $k^2-1\neq0$. En divisant par ~k^2-1~, on obtient l'équation de l'énoncé.

   c. On pose $u=\dfrac{6k^2}{k^2-1}$. L'équation s'écrit $x^2-2ux+y^2+\dfrac{36k^2}{k^2-1}=0$, c'est-à-dire :

      $$(x-u)^2+y^2=u^2-\dfrac{36k^2}{k^2-1}$$

      On calcule le second membre :

      $$\begin{align*} &\dfrac{36k^4}{(k^2-1)^2}-\dfrac{36k^2}{k^2-1} \\ &= \dfrac{36k^4-36k^2(k^2-1)}{(k^2-1)^2} \\ &= \dfrac{36k^2}{(k^2-1)^2} \end{align*}$$

      Ce nombre est strictement positif. Sa racine carrée est $\dfrac{6k}{|k^2-1|}$, car ~6k>0~. L'ensemble cherché est donc **le cercle de centre $\left(\dfrac{6k^2}{k^2-1}\,;0\right)$ et de rayon $\dfrac{6k}{|k^2-1|}$**.

   d. Pour ~k=2~, l'abscisse du centre est $\dfrac{6\times4}{3}=8$ et le rayon est $\dfrac{6\times2}{3}=4$. **On retrouve le cercle $\mathcal{C}$.**
