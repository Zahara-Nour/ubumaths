On suit la droite qui passe par le point et qui est orthogonale au plan : elle coupe le plan au projeté orthogonal.

1. **La plus courte distance.** Soit ~M~ un point de ~P~. La droite $(AH)$ est orthogonale à ~P~, donc $\overrightarrow{AH}\cdot\overrightarrow{HM}=0$. (Si ~A~ est dans ~P~, alors ~H=A~ et l'égalité reste vraie.) Ainsi :

   $$\begin{align*} AM^2 &= \|\overrightarrow{AH}+\overrightarrow{HM}\|^2 \\ &= AH^2+2\,\overrightarrow{AH}\cdot\overrightarrow{HM}+HM^2 \\ &= AH^2+HM^2 \end{align*}$$

   Donc $AM\geqslant AH$, avec égalité seulement si ~M=H~. **La longueur ~AH~ est la plus courte distance de ~A~ aux points de ~P~.**

   **La formule.** Le vecteur $\vec{n}\begin{pmatrix}a\\b\\c\end{pmatrix}$ est normal à ~P~, donc $\overrightarrow{AH}=t\,\vec{n}$ pour un certain réel ~t~. Le point $H(x_0+ta\,;y_0+tb\,;z_0+tc)$ est dans ~P~, donc :

   $$\begin{align*} a(x_0+ta)+b(y_0+tb)& \\ +\,c(z_0+tc)+d &= 0 \end{align*}$$

   Comme $a^2+b^2+c^2$ n'est pas nul, on obtient :

   $$t=-\dfrac{ax_0+by_0+cz_0+d}{a^2+b^2+c^2}$$

   Or $AH=|t|\times\|\vec{n}\|$ et $\|\vec{n}\|=\sqrt{a^2+b^2+c^2}$. En simplifiant par $\sqrt{a^2+b^2+c^2}$ :

   $$AH=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$

   **C'est la formule annoncée.**

2. Les vecteurs normaux $\begin{pmatrix}2\\-1\\2\end{pmatrix}$ et $\begin{pmatrix}2\\2\\-1\end{pmatrix}$ ont tous deux pour norme $\sqrt{4+4+1}=3$. Un point $M(x\,;y\,;z)$ est donc à égale distance des deux plans si et seulement si :

   $$|2x-y+2z-3|=|2x+2y-z-3|$$

   Deux nombres ont la même valeur absolue si et seulement s'ils sont égaux ou opposés.

   - S'ils sont égaux : $-y+2z=2y-z$, c'est-à-dire ~y=z~.
   - S'ils sont opposés, leur somme est nulle : $4x+y+z-6=0$.

   **L'ensemble cherché est la réunion des plans d'équations $y-z=0$ et $4x+y+z-6=0$.** Ils ont pour vecteurs normaux $\begin{pmatrix}0\\1\\-1\end{pmatrix}$ et $\begin{pmatrix}4\\1\\1\end{pmatrix}$, de produit scalaire $0+1-1=0$ : **ces vecteurs sont orthogonaux**. On dit que les deux plans sont perpendiculaires.

3. On cherche une équation de la forme $ax+by+cz+d=0$. Les coordonnées de ~U~, ~V~ et ~W~ donnent $12a=-d$, $6b=-d$ et $6c=-d$. Avec $d=-12$, on obtient ~a=1~, ~b=2~ et ~c=2~ : **$(UVW)$ a pour équation $x+2y+2z-12=0$**.

   Les autres faces sont dans les plans d'équations ~x=0~, ~y=0~ et ~z=0~. À l'intérieur du tétraèdre, les coordonnées du centre $\Omega$ sont positives, et elles sont égales à ses distances à ces trois plans. Donc $\Omega(r\,;r\,;r)$. La distance de $\Omega$ à $(UVW)$ donne alors :

   $$\dfrac{|5r-12|}{3}=r$$

   Le point $\Omega$ est du même côté de $(UVW)$ que ~O~, pour lequel $x+2y+2z-12$ vaut ~-12~. Donc $5r-12<0$ et $12-5r=3r$, soit $r=\dfrac{3}{2}$. (L'autre solution, ~r=6~, place $\Omega$ de l'autre côté de $(UVW)$, hors du tétraèdre.)

   **La boule a pour centre $\Omega(1.5\,;1.5\,;1.5)$ et pour rayon ~1.5~.**

4. **Première façon.** Le triangle ~OUV~ est rectangle en ~O~, d'aire $\dfrac{12\times6}{2}=36$, et la hauteur ~OW~ vaut ~6~. Le volume est donc $\dfrac{1}{3}\times36\times6=72$.

   **Deuxième façon.** On découpe ~OUVW~ en quatre tétraèdres de sommet $\Omega$, qui ont pour bases les faces et pour hauteur ~r~. Les triangles ~OUV~, ~OUW~ et ~OVW~ ont pour aires ~36~, ~36~ et ~18~. La distance de ~O~ à $(UVW)$ est $\dfrac{12}{3}=4$, donc l'aire de ~UVW~ est $\dfrac{3\times72}{4}=54$. L'aire totale est ~144~, et le volume est aussi $\dfrac{1}{3}\times144\times r=48r$.

   De $48r=72$, on tire $r=\dfrac{3}{2}$ : **les deux calculs concordent**.
