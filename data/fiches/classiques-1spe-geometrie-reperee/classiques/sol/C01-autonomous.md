On traduit « arriver en même temps » par une égalité de distances, puis on élève au carré pour obtenir l'équation d'un cercle.

1. On note ~v~ la vitesse du bateau lent ; celle du bateau rapide est ~2v~. Les durées des trajets sont $\dfrac{MB}{v}$ et $\dfrac{MA}{2v}$. Elles sont égales si et seulement si **~MA=2MB~**.

   Les deux membres sont positifs ou nuls, donc cette égalité équivaut à ~MA^2=4MB^2~. Avec $M(x\,;y)$, les égalités suivantes sont équivalentes :

   $$\begin{align*} MA^2 &= 4MB^2 \\ x^2+y^2 &= 4(x^2-12x+36+y^2) \\ 0 &= 3x^2+3y^2-48x+144 \\ 0 &= x^2+y^2-16x+48 \\ 16 &= (x-8)^2+y^2 \end{align*}$$

   L'ensemble $\mathcal{C}$ est donc **le cercle de centre $\Omega(8\,;0)$ et de rayon ~4~**. Pour le tracer, on peut remarquer qu'il passe par $(4\,;0)$, $(12\,;0)$ et $K(8\,;4)$.

2. Le bateau lent arrive le premier en ~M~ si et seulement si $\dfrac{MB}{v}<\dfrac{MA}{2v}$, c'est-à-dire ~MA>2MB~. Les longueurs sont positives, donc cela équivaut à ~MA^2-4MB^2>0~. Or :

   $$\begin{align*} &MA^2-4MB^2 \\ &= -3(x^2+y^2-16x+48) \\ &= -3\left((x-8)^2+y^2-16\right) \end{align*}$$

   Ce nombre est strictement positif si et seulement si ~(x-8)^2+y^2<16~, c'est-à-dire $\Omega M<4$. L'ensemble cherché est **l'intérieur du cercle $\mathcal{C}$**, sans le cercle. On compare :

   $$\begin{align*} \Omega P &= \sqrt{(9-8)^2+3^2}=\sqrt{10}<4 \\ \Omega Q &= \sqrt{(6-8)^2+4^2}=\sqrt{20}>4 \end{align*}$$

   **Le bateau lent arrive avant le bateau rapide en ~P~, mais pas en ~Q~.**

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

3. Si ~k=1~, on cherche les points tels que ~MA=MB~ : c'est **la médiatrice de $[AB]$**, d'équation ~x=3~.

   Si $k\neq1$, les nombres ~MA~ et ~kMB~ sont positifs ou nuls. Les égalités suivantes sont donc équivalentes :

   $$\begin{align*} MA^2 &= k^2MB^2 \\ x^2+y^2 &= k^2(x^2-12x+36+y^2) \\ 0 &= (k^2-1)(x^2+y^2) \\ &\ \ \ -12k^2x+36k^2 \end{align*}$$

   Comme $k^2-1\neq0$, on peut diviser par ~k^2-1~. On pose $u=\dfrac{6k^2}{k^2-1}$ et on obtient $x^2-2ux+y^2+\dfrac{36k^2}{k^2-1}=0$, c'est-à-dire :

   $$(x-u)^2+y^2=u^2-\dfrac{36k^2}{k^2-1}$$

   On calcule le second membre :

   $$\begin{align*} &\dfrac{36k^4}{(k^2-1)^2}-\dfrac{36k^2}{k^2-1} \\ &= \dfrac{36k^4-36k^2(k^2-1)}{(k^2-1)^2} \\ &= \dfrac{36k^2}{(k^2-1)^2} \end{align*}$$

   Ce nombre est strictement positif : l'ensemble cherché est **le cercle de centre $\left(\dfrac{6k^2}{k^2-1}\,;0\right)$ et de rayon $\dfrac{6k}{|k^2-1|}$**.

   Contrôle : pour ~k=2~, l'abscisse du centre est $\dfrac{24}{3}=8$ et le rayon est $\dfrac{12}{3}=4$. On retrouve le cercle $\mathcal{C}$.
