On écrit l'aire du même triangle de trois façons : les trois expressions sont égales, et on en tire la loi des sinus.

1. L'aire du triangle est $S=\dfrac{1}{2}bc\sin\alpha=\dfrac{1}{2}ca\sin\beta=\dfrac{1}{2}ab\sin\gamma$. On multiplie par ~2~ et on divise par ~abc~, qui n'est pas nul :

   $$\dfrac{\sin\alpha}{a}=\dfrac{\sin\beta}{b}=\dfrac{\sin\gamma}{c}$$

   Les angles d'un triangle sont strictement compris entre $0°$ et $180°$, donc leurs sinus ne sont pas nuls. On prend les inverses : **$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$**.

2. On calcule ~BC~, puis ~BD~, puis ~AD~. Dans le triangle ~ABC~, l'angle de sommet ~C~ mesure $180°-58°-71°=51°$. Dans le triangle ~BCD~, l'angle de sommet ~D~ mesure $180°-64°-67°=49°$. La loi des sinus dans ces deux triangles donne :

   $$\begin{align*} BC &= \dfrac{10\sin58°}{\sin51°}\approx10.91 \\ BD &= \dfrac{BC\sin67°}{\sin49°}\approx13.31 \end{align*}$$

   ~A~ et ~D~ sont de part et d'autre de la droite $(BC)$, donc l'angle de sommet ~B~ du triangle ~ABD~ mesure $71°+64°=135°$. Avec les valeurs non arrondies, la formule d'Al-Kashi donne :

   $$\begin{align*} AD^2 &= AB^2+BD^2-2\,AB\times BD\cos135° \\ &\approx 465.37 \end{align*}$$

   **La distance ~AD~ est d'environ ~21.57~ km.**

3. On cherche ~c~ avec la formule d'Al-Kashi : $a^2=b^2+c^2-2bc\cos30°$, donc $25=64+c^2-8\sqrt{3}\,c$, soit $c^2-8\sqrt{3}\,c+39=0$. Le discriminant est ~192-156=36~. Les solutions sont :

   $$\begin{align*} \dfrac{8\sqrt{3}-6}{2} &= 4\sqrt{3}-3\approx3.93 \\ \dfrac{8\sqrt{3}+6}{2} &= 4\sqrt{3}+3\approx9.93 \end{align*}$$

   Elles sont toutes les deux positives. Pour chacune, le triangle construit avec $\alpha=30°$, ~AC=8~ et ~AB=c~ vérifie bien ~BC=5~ : **il y a deux triangles**. D'après la loi des sinus :

   $$\sin\beta=\dfrac{8\sin30°}{5}=0.8$$

   Comme $\sin(180°-x)=\sin x$, on a $\beta\approx53.1°$ ou $\beta\approx126.9°$, et donc $\gamma\approx96.9°$ ou $\gamma\approx23.1°$. Or $c=\dfrac{5}{\sin30°}\sin\gamma=10\sin\gamma$, ce qui donne $c\approx9.93$ dans le premier cas et $c\approx3.93$ dans le second. Ainsi **$c=4\sqrt{3}+3$ avec $\beta\approx53.1°$, ou $c=4\sqrt{3}-3$ avec $\beta\approx126.9°$**.

4. ~O~ est sur la médiatrice de $[BC]$, donc son abscisse est $\dfrac{a}{2}$. On note ~y~ son ordonnée. Alors $OB^2=\dfrac{a^2}{4}+y^2$ et, comme $\cos^2\beta+\sin^2\beta=1$ :

   $$\begin{align*} OA^2 &= \left(c\cos\beta-\dfrac{a}{2}\right)^2+(c\sin\beta-y)^2 \\ &= c^2-ac\cos\beta+\dfrac{a^2}{4} \\ &\ \ \ -2cy\sin\beta+y^2 \end{align*}$$

   L'égalité ~OA^2=OB^2~ donne $c^2-ac\cos\beta=2cy\sin\beta$. On divise par $2c\sin\beta$, qui n'est pas nul : $y=\dfrac{c-a\cos\beta}{2\sin\beta}$. Alors :

   $$\begin{align*} R^2 &= \dfrac{a^2}{4}+\dfrac{(c-a\cos\beta)^2}{4\sin^2\beta} \\ &= \dfrac{a^2+c^2-2ac\cos\beta}{4\sin^2\beta} \\ &= \dfrac{b^2}{4\sin^2\beta} \end{align*}$$

   On a utilisé $a^2\sin^2\beta+a^2\cos^2\beta=a^2$ à la deuxième ligne, puis la formule d'Al-Kashi à la troisième. Les nombres ~R~, ~b~ et $\sin\beta$ sont positifs, donc $R=\dfrac{b}{2\sin\beta}$, soit **$\dfrac{b}{\sin\beta}=2R$** : les trois rapports de la loi des sinus sont égaux au diamètre du cercle circonscrit.
