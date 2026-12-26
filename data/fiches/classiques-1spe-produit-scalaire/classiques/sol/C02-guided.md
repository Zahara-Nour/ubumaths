On écrit l'aire du même triangle de trois façons : les trois expressions sont égales, et on en tire la loi des sinus.

1.
   a. En partant des angles $\alpha$ et $\beta$, on obtient **$S=\dfrac{1}{2}bc\sin\alpha$** et **$S=\dfrac{1}{2}ca\sin\beta$**.
   b. On a donc $bc\sin\alpha=ca\sin\beta=ab\sin\gamma$. On divise ces trois nombres par ~abc~, qui n'est pas nul :

      $$\dfrac{\sin\alpha}{a}=\dfrac{\sin\beta}{b}=\dfrac{\sin\gamma}{c}$$

      Les angles d'un triangle sont strictement compris entre $0°$ et $180°$, donc leurs sinus ne sont pas nuls. On peut prendre les inverses : **$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$**.

2.
   a. La somme des angles du triangle ~ABC~ est $180°$, donc l'angle de sommet ~C~ mesure $180°-58°-71°=51°$. D'après la loi des sinus :

      $$\dfrac{BC}{\sin58°}=\dfrac{AC}{\sin71°}=\dfrac{10}{\sin51°}$$

      On en déduit les deux longueurs :

      $$\begin{align*} BC &= \dfrac{10\sin58°}{\sin51°}\approx10.91 \\ AC &= \dfrac{10\sin71°}{\sin51°}\approx12.17 \end{align*}$$

      **~BC~ mesure environ ~10.91~ km et ~AC~ environ ~12.17~ km.**

   b. Dans le triangle ~BCD~, l'angle de sommet ~D~ mesure $180°-64°-67°=49°$. Le côté $[BD]$ est opposé à l'angle de $67°$ et le côté $[BC]$ à l'angle de $49°$, donc :

      $$BD=\dfrac{BC\sin67°}{\sin49°}\approx13.31$$

      **~BD~ mesure environ ~13.31~ km.**

   c. ~A~ et ~D~ sont de part et d'autre de la droite $(BC)$, donc l'angle de sommet ~B~ du triangle ~ABD~ mesure $71°+64°=135°$. La formule d'Al-Kashi dans ce triangle donne :

      $$\begin{align*} AD^2 &= AB^2+BD^2-2\,AB\times BD\cos135° \\ &\approx 465.37 \end{align*}$$

      **La distance ~AD~ est d'environ ~21.57~ km.** On n'a mesuré qu'une seule longueur au sol.

3.
   a. D'après la loi des sinus, $\dfrac{8}{\sin\beta}=\dfrac{5}{\sin30°}$. Donc :

      $$\sin\beta=\dfrac{8\sin30°}{5}=\dfrac{4}{5}=0.8$$

      La calculatrice donne un angle d'environ $53.1°$. Comme $\sin(180°-x)=\sin x$, l'angle $\beta$ peut aussi être obtus : **$\beta\approx53.1°$ ou $\beta\approx126.9°$**.

   b. $a^2=b^2+c^2-2bc\cos\alpha$, avec $\cos30°=\dfrac{\sqrt{3}}{2}$. Donc $25=64+c^2-8\sqrt{3}\,c$, soit **$c^2-8\sqrt{3}\,c+39=0$**. Son discriminant est $(8\sqrt{3})^2-4\times39=192-156=36$. Les solutions sont :

      $$\begin{align*} \dfrac{8\sqrt{3}-6}{2} &= 4\sqrt{3}-3\approx3.93 \\ \dfrac{8\sqrt{3}+6}{2} &= 4\sqrt{3}+3\approx9.93 \end{align*}$$

   c. Les deux solutions sont positives. Pour chacune, on peut construire un triangle avec $\alpha=30°$, ~AC=8~ et ~AB=c~ ; le calcul précédent montre qu'alors ~BC^2=25~, donc ~BC=5~. **Il y a deux triangles**, un pour chaque valeur de $\beta$. Pour $\beta\approx53.1°$, on a $\gamma\approx96.9°$ et $c=10\sin\gamma\approx9.93$ ; pour $\beta\approx126.9°$, on a $\gamma\approx23.1°$ et $c\approx3.93$. Connaître un angle et deux côtés ne suffit donc pas toujours pour connaître le triangle.

4.
   a. ~O~ est à égale distance de ~B~ et de ~C~ : il est sur la médiatrice de $[BC]$. Comme ~B~ est l'origine et que $C(a\,;0)$, cette médiatrice est l'ensemble des points d'abscisse $\dfrac{a}{2}$. Donc **$O\left(\dfrac{a}{2}\,;y\right)$**.
   b. On développe ~OA^2~, en utilisant $\cos^2\beta+\sin^2\beta=1$ :

      $$\begin{align*} OA^2 &= \left(c\cos\beta-\dfrac{a}{2}\right)^2+(c\sin\beta-y)^2 \\ &= c^2-ac\cos\beta+\dfrac{a^2}{4} \\ &\ \ \ -2cy\sin\beta+y^2 \end{align*}$$

      Or $OB^2=\dfrac{a^2}{4}+y^2$. L'égalité ~OA^2=OB^2~ donne donc $c^2-ac\cos\beta-2cy\sin\beta=0$. On divise par ~c~, qui n'est pas nul : $c-a\cos\beta=2y\sin\beta$. Comme $\sin\beta$ n'est pas nul, **$y=\dfrac{c-a\cos\beta}{2\sin\beta}$**.

   c. ~R^2=OB^2~, donc :

      $$\begin{align*} R^2 &= \dfrac{a^2}{4}+\dfrac{(c-a\cos\beta)^2}{4\sin^2\beta} \\ &= \dfrac{a^2\sin^2\beta+(c-a\cos\beta)^2}{4\sin^2\beta} \end{align*}$$

      Le numérateur est égal à $a^2\sin^2\beta+c^2-2ac\cos\beta+a^2\cos^2\beta$, soit $a^2+c^2-2ac\cos\beta$. Donc **$R^2=\dfrac{a^2+c^2-2ac\cos\beta}{4\sin^2\beta}$**.

   d. D'après la formule d'Al-Kashi, le numérateur est égal à ~b^2~. Donc $R^2=\dfrac{b^2}{4\sin^2\beta}$. Les nombres ~R~, ~b~ et $\sin\beta$ sont positifs, donc $R=\dfrac{b}{2\sin\beta}$ et **$\dfrac{b}{\sin\beta}=2R$**. Les trois rapports de la loi des sinus sont égaux au **diamètre du cercle circonscrit**.
