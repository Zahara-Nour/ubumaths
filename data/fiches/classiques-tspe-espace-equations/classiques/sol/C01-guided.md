On suit la droite qui passe par le point et qui est orthogonale au plan : elle coupe le plan au projeté orthogonal.

1.
   a. Le vecteur $\vec{n}\begin{pmatrix}2\\-1\\2\end{pmatrix}$ est normal à ~P~ : il dirige la droite. Elle a pour représentation paramétrique :

      $$\begin{cases} x=4+2t \\ y=-1-t \\ z=6+2t \end{cases}\ (t\in\mathbb{R})$$

      Le point de paramètre ~t~ est dans ~P~ si et seulement si :

      $$\begin{align*} 2(4+2t)-(-1-t)+2(6+2t)-3 &= 0 \\ 18+9t &= 0 \\ t &= -2 \end{align*}$$

      Donc **$H(0\,;1\,;2)$**. Alors $\overrightarrow{AH}\begin{pmatrix}-4\\2\\-4\end{pmatrix}$ et $AH=\sqrt{16+4+16}$ : **~AH=6~**.
   b. La droite $(AH)$ est orthogonale à ~P~, donc $\overrightarrow{AH}\cdot\overrightarrow{HM}=0$ pour tout point ~M~ de ~P~. Ainsi :

      $$\begin{align*} AM^2 &= \|\overrightarrow{AH}+\overrightarrow{HM}\|^2 \\ &= AH^2+2\,\overrightarrow{AH}\cdot\overrightarrow{HM}+HM^2 \\ &= AH^2+HM^2 \end{align*}$$

      Comme $HM^2\geqslant0$, on a $AM\geqslant AH$, avec égalité seulement si ~M=H~. **La longueur ~AH~ est la plus courte distance de ~A~ aux points de ~P~**, d'où son nom.

2.
   a. La droite $(EG)$ est orthogonale à ~R~, donc $\overrightarrow{EG}$ est colinéaire à $\vec{n}$ : il existe un réel ~t~ tel que $\overrightarrow{EG}=t\,\vec{n}$. (Si ~E~ est dans ~R~, alors ~G=E~ et ~t=0~.) Le point ~G~ a pour coordonnées $(x_0+ta\,;y_0+tb\,;z_0+tc)$. Il est dans ~R~, donc :

      $$\begin{align*} a(x_0+ta)+b(y_0+tb)& \\ +\,c(z_0+tc)+d &= 0 \end{align*}$$

      En regroupant les termes en ~t~ :

      $$\begin{align*} t(a^2+b^2+c^2) &= -(ax_0+by_0+cz_0+d) \end{align*}$$

      Comme $\vec{n}$ n'est pas nul, $a^2+b^2+c^2$ n'est pas nul. En divisant, **on obtient l'expression de ~t~**.
   b. On a $EG=|t|\times\|\vec{n}\|$ et $\|\vec{n}\|=\sqrt{a^2+b^2+c^2}$. Donc :

      $$\begin{align*} EG &= \dfrac{|ax_0+by_0+cz_0+d|}{a^2+b^2+c^2}\times\sqrt{a^2+b^2+c^2} \\ &= \dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}} \end{align*}$$

      **C'est la formule annoncée.** Pour ~A~ et ~P~ :

      $$\begin{align*} AH &= \dfrac{|2\times4-(-1)+2\times6-3|}{\sqrt{2^2+(-1)^2+2^2}} \\ &= \dfrac{18}{3} \\ &= 6 \end{align*}$$

      **On retrouve ~AH=6~.**

3.
   a. **$k(A)=18$**, et $k(B)=2-3-2-3$, donc **$k(B)=-6$**. La distance de ~B~ à ~P~ est $\dfrac{|k(B)|}{3}=\dfrac{6}{3}$ : **elle vaut ~2~**.
   b. On a $\overrightarrow{AB}\begin{pmatrix}-3\\4\\-7\end{pmatrix}$, donc $M_s(4-3s\,;-1+4s\,;6-7s)$ et :

      $$\begin{align*} k(M_s) &= 2(4-3s)-(-1+4s) \\ &\ \ \ +2(6-7s)-3 \\ &= 18-24s \end{align*}$$

      Le point $M_s$ est dans ~P~ si et seulement si $k(M_s)=0$, c'est-à-dire $s=\dfrac{3}{4}$. **Le segment $[AB]$ traverse ~P~ au point $I\left(\dfrac{7}{4}\,;2\,;\dfrac{3}{4}\right)$.**
   c. Le long de $[AB]$, $k(M_s)$ est positif avant ~I~, nul en ~I~, négatif après. C'est général : le long d'un segment d'extrémités ~C~ et ~D~, ~k~ est une fonction affine de ~s~, qui va de $k(C)$ à $k(D)$. Si ces nombres sont de signes contraires, elle s'annule : le segment traverse ~P~. S'ils sont de même signe, elle ne s'annule pas : le segment ne rencontre pas ~P~.

      **Le signe de $k(M)$ dit de quel côté de ~P~ se trouve ~M~.** Ici, ~A~ et ~B~ sont de part et d'autre de ~P~.

4.
   a. Le vecteur $\vec{n}\begin{pmatrix}2\\-1\\2\end{pmatrix}$ est normal à ~P~ et à $P'$ : **les deux plans sont parallèles**. Un point ~M~ de $P'$ vérifie $2x-y+2z=-9$, donc $k(M)=-9-3=-12$. Sa distance à ~P~ est $\dfrac{|k(M)|}{3}=\dfrac{12}{3}$ : **elle vaut ~4~**, quel que soit le point de $P'$ choisi.
   b. Un point ~M~ est à la distance ~2~ de ~P~ si et seulement si $\dfrac{|k(M)|}{3}=2$, c'est-à-dire $k(M)=6$ ou $k(M)=-6$. **L'ensemble cherché est la réunion de deux plans parallèles à ~P~**, un de chaque côté :

      $$\begin{align*} 2x-y+2z-9 &= 0 \\ 2x-y+2z+3 &= 0 \end{align*}$$

5.
   a. Le vecteur $\begin{pmatrix}2\\2\\-1\end{pmatrix}$, normal à ~Q~, a aussi pour norme ~3~. Les deux distances sont donc égales si et seulement si :

      $$|2x-y+2z-3|=|2x+2y-z-3|$$

      Deux nombres ont la même valeur absolue s'ils sont égaux ou opposés.

      - S'ils sont égaux : $-y+2z=2y-z$, soit $3z=3y$, c'est-à-dire **~y=z~**.
      - S'ils sont opposés, leur somme est nulle : **$4x+y+z-6=0$**.

      Chaque étape est une équivalence, donc la réciproque est vraie aussi.
   b. Ces deux plans ont pour vecteurs normaux $\begin{pmatrix}0\\1\\-1\end{pmatrix}$ et $\begin{pmatrix}4\\1\\1\end{pmatrix}$. Leur produit scalaire est $0+1-1=0$ : **les vecteurs normaux sont orthogonaux, donc les deux plans sont perpendiculaires**. Ils jouent le rôle des deux bissectrices de deux droites sécantes : on les appelle parfois plans bissecteurs.

6.
   a. Les coordonnées des trois points vérifient l'équation :

      - pour ~U~ : $12+0+0-12=0$ ;
      - pour ~V~ : $0+2\times6+0-12=0$ ;
      - pour ~W~ : $0+0+2\times6-12=0$.

      Les points ~U~, ~V~ et ~W~ ne sont pas alignés, donc ils définissent un seul plan : **$(UVW)$ a pour équation $x+2y+2z-12=0$**.
   b. Les trois autres faces sont dans les plans d'équations ~x=0~, ~y=0~ et ~z=0~. La distance de $\Omega(x\,;y\,;z)$ à ces plans est $|x|$, $|y|$ et $|z|$. À l'intérieur du tétraèdre, les coordonnées sont positives, donc ~x=y=z=r~ : **$\Omega(r\,;r\,;r)$**.

      Un vecteur normal à $(UVW)$ est $\begin{pmatrix}1\\2\\2\end{pmatrix}$, de norme ~3~. La distance de $\Omega$ à $(UVW)$ est ~r~, donc :

      $$\dfrac{|5r-12|}{3}=r$$

      Le point $\Omega$ est du même côté de $(UVW)$ que ~O~. Pour ~O~, le premier membre de l'équation du plan vaut ~-12~, donc $5r-12<0$ et $|5r-12|=12-5r$. Alors $12-5r=3r$, soit $8r=12$ : **$r=\dfrac{3}{2}$**.

      Sans cette remarque, on trouve aussi ~r=6~ : ce centre est à égale distance des quatre plans, mais de l'autre côté de $(UVW)$, hors du tétraèdre.
   c. Le triangle ~OUV~ est rectangle en ~O~, d'aire $\dfrac{12\times6}{2}=36$, et la hauteur ~OW~ vaut ~6~. Le volume du tétraèdre est donc $\dfrac{1}{3}\times36\times6$, soit **~72~**.

      La distance de ~O~ à $(UVW)$ est $\dfrac{12}{3}=4$. Si $\mathcal{A}$ est l'aire de ~UVW~, alors $\dfrac{1}{3}\times\mathcal{A}\times4=72$, donc **$\mathcal{A}=54$**.

      Les quatre tétraèdres de sommet $\Omega$ ont pour bases les faces et pour hauteur ~r~. Les triangles ~OUV~, ~OUW~, ~OVW~ et ~UVW~ ont pour aires ~36~, ~36~, ~18~ et ~54~, soit ~144~ au total. Donc :

      $$\begin{align*} \dfrac{1}{3}\times144\times r &= 72 \\ r &= \dfrac{72}{48} \\ &= \dfrac{3}{2} \end{align*}$$

      **On retrouve $r=\dfrac{3}{2}$.**
