1.
   1. $D(0\,;\,1\,;\,0)$, $B(1\,;\,0\,;\,0)$, $I\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,0\right)$ et $G(1\,;\,1\,;\,1)$.
   2. Le vecteur $\overrightarrow{IG}$ a pour coordonnées $\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,1\right)$.

      Donc $\overrightarrow{IL}\,=\dfrac{3}{4}\,\overrightarrow{IG}$ a pour coordonnées $\left(\dfrac{3}{8}\,;\,\dfrac{3}{8}\,;\,\dfrac{3}{4}\right)$.

      On ajoute les coordonnées de $I$ :

      $$x_L=y_L=\dfrac{1}{2}+\dfrac{3}{8}=\dfrac{7}{8}$$

      et $z_L=0+\dfrac{3}{4}=\dfrac{3}{4}$. Donc $L\left(\dfrac{7}{8}\,;\,\dfrac{7}{8}\,;\,\dfrac{3}{4}\right)$.
2. L'équation $x+y-z-1=0$ est celle d'un plan, car les coefficients de $x$, $y$ et $z$ ne sont pas tous nuls. On vérifie que les trois points appartiennent à ce plan :
   - pour $B$ : $1+0-0-1=0$ ;
   - pour $D$ : $0+1-0-1=0$ ;
   - pour $G$ : $1+1-1-1=0$.

   Les vecteurs $\overrightarrow{BD}\,(-1\,;\,1\,;\,0)$ et $\overrightarrow{BG}\,(0\,;\,1\,;\,1)$ ne sont pas colinéaires : les points $B$, $D$ et $G$ ne sont pas alignés et définissent un seul plan. Une équation cartésienne du plan $(BDG)$ est donc $x+y-z-1=0$.
3.
   1. D'après son équation, le plan $(BDG)$ a pour vecteur normal $\vec{n}\,(1\,;\,1\,;\,-1)$. La droite $\Delta$ est perpendiculaire à ce plan, donc $\vec{n}$ est un vecteur directeur de $\Delta$.

      De plus, $\Delta$ passe par $L\left(\dfrac{7}{8}\,;\,\dfrac{7}{8}\,;\,\dfrac{3}{4}\right)$. Une représentation paramétrique de $\Delta$ est donc :

      $$\begin{cases}x=\tfrac{7}{8}+t\\
      y=\tfrac{7}{8}+t\\
      z=\tfrac{3}{4}-t\end{cases}\quad\text{où }t\in\mathbb{R}.$$
   2. La droite $(AE)$ passe par $A(0\,;\,0\,;\,0)$ et a pour vecteur directeur $\overrightarrow{AE}\,(0\,;\,0\,;\,1)$. C'est l'ensemble des points dont l'abscisse et l'ordonnée sont nulles.

      Un point de $\Delta$ appartient à $(AE)$ si et seulement si $\dfrac{7}{8}+t=0$, c'est-à-dire $t=-\dfrac{7}{8}$. Sa cote est alors :

      $$z=\dfrac{3}{4}+\dfrac{7}{8}=\dfrac{13}{8}$$

      Les droites $\Delta$ et $(AE)$ ont donc un seul point commun : elles sont sécantes en $K\left(0\,;\,0\,;\,\dfrac{13}{8}\right)$.
   3. Le point $L$ appartient au plan $(BDG)$, car $\dfrac{7}{8}+\dfrac{7}{8}-\dfrac{3}{4}-1=0$. De plus, la droite $(KL)$, qui est la droite $\Delta$, est perpendiculaire à ce plan.

      Donc $L$ est **le projeté orthogonal de $K$ sur le plan $(BDG)$**.
4.
   1. Le vecteur $\overrightarrow{KL}$ a pour coordonnées $\left(\dfrac{7}{8}\,;\,\dfrac{7}{8}\,;\,-\dfrac{7}{8}\right)$, donc :

      $$KL=\sqrt{3\times\left(\dfrac{7}{8}\right)^2}=\dfrac{7\sqrt{3}}{8}.$$
   2. Le point $I$ est le milieu de $[BD]$ et le triangle $DBG$ est équilatéral : la médiane $[GI]$ est aussi une hauteur.

      On calcule la base : $\overrightarrow{BD}\,(-1\,;\,1\,;\,0)$, donc $BD=\sqrt{2}$.

      On calcule la hauteur : $\overrightarrow{IG}\,\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,1\right)$, donc :

      $$IG=\sqrt{\dfrac{1}{4}+\dfrac{1}{4}+1}=\sqrt{\dfrac{3}{2}}$$

      L'aire du triangle $DBG$ est donc :

      $$\dfrac{BD\times IG}{2}=\dfrac{1}{2}\times\sqrt{2\times\dfrac{3}{2}}=\dfrac{\sqrt{3}}{2}.$$
   3. On prend pour base le triangle $DBG$. D'après la question **3**, la hauteur issue de $K$ est $[KL]$. Donc :

      $$V=\dfrac{1}{3}\times\dfrac{\sqrt{3}}{2}\times\dfrac{7\sqrt{3}}{8}$$

      Comme $\sqrt{3}\times\sqrt{3}=3$, le volume du tétraèdre $KDBG$ est égal à $\dfrac{7}{16}$.
5.
   1. La base $ABCD$ est un carré de côté 1, donc d'aire 1. Le point $K_a$ est sur la droite $(AE)$, perpendiculaire au plan $(ABC)$ : la hauteur est $AK_a=a$, car $a$ est positif. Donc :

      $$V_a=\dfrac{1}{3}\times1\times a=\dfrac{a}{3}.$$
   2. On remplace $x$, $y$ et $z$ par leurs expressions dans l'équation du plan $(BDG)$ :

      $$t'+t'-(-t'+a)-1=0$$

      Cette équation équivaut à $3t'=a+1$, c'est-à-dire $t'=\dfrac{a+1}{3}$.

      Donc $x=y=\dfrac{a+1}{3}$ et :

      $$z=-\dfrac{a+1}{3}+a=\dfrac{2a-1}{3}$$

      Les coordonnées de $L_a$ sont bien $\left(\dfrac{a+1}{3}\,;\,\dfrac{a+1}{3}\,;\,\dfrac{2a-1}{3}\right)$.
   3. La droite $\Delta_a$ passe par $K_a$ (pour $t'=0$) et a pour vecteur directeur $\vec{n}\,(1\,;\,1\,;\,-1)$, normal au plan $(BDG)$. Donc $L_a$ est le projeté orthogonal de $K_a$ sur le plan $(BDG)$ : la hauteur issue de $K_a$ du tétraèdre $GBDK_a$ est $[K_aL_a]$.

      Avec $t'=\dfrac{a+1}{3}$, on a $\overrightarrow{K_aL_a}\,=\dfrac{a+1}{3}\,\vec{n}$. Comme $a+1>0$ et $\lVert\vec{n}\rVert=\sqrt{3}$ :

      $$K_aL_a=\dfrac{(a+1)\sqrt{3}}{3}$$

      Le volume du tétraèdre $GBDK_a$ est donc :

      $$\dfrac{1}{3}\times\dfrac{\sqrt{3}}{2}\times\dfrac{(a+1)\sqrt{3}}{3}=\dfrac{a+1}{6}$$

      On cherche $a$ tel que les deux volumes sont égaux :

      $$\begin{array}{rcl}\dfrac{a+1}{6}=\dfrac{a}{3}&\iff&a+1=2a\\
      &\iff&a=1\end{array}$$

      Il existe donc un seul réel strictement positif qui convient : $a=1$. Le point $K_a$ est alors le point $E$, et les deux volumes sont égaux à $\dfrac{1}{3}$.
