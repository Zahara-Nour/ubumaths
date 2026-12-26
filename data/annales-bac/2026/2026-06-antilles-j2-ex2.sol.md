**Partie A**

1.
   1. Le point $A$ est l'origine du repère, donc $\overrightarrow{AC}$ a pour coordonnées $\left(\tfrac{9}{4}\,;\,3\,;\,0\right)$. De plus, $\overrightarrow{BC}$ a pour coordonnées $\left(-\tfrac{9}{4}\,;\,3\,;\,0\right)$. Donc :

      $$AC=\sqrt{\left(\tfrac{9}{4}\right)^2+3^2+0^2}=\sqrt{\tfrac{225}{16}}=\tfrac{15}{4}$$

      et de même :

      $$BC=\sqrt{\left(-\tfrac{9}{4}\right)^2+3^2+0^2}=\tfrac{15}{4}$$

      Donc $AC=BC$ : le triangle $ABC$ est isocèle en $C$.
   2. Dans un triangle isocèle en $C$, la hauteur issue de $C$ passe par le milieu $K$ de la base $[AB]$. Ce milieu a pour coordonnées $K\left(\tfrac{9}{4}\,;\,0\,;\,0\right)$. Le vecteur $\overrightarrow{KC}$ a donc pour coordonnées $(0\,;\,3\,;\,0)$, et $KC=3$.

      Comme $AB=\dfrac{9}{2}=4{,}5$, l'aire du triangle est :

      $$\dfrac{AB\times KC}{2}=\dfrac{4{,}5\times3}{2}=6{,}75$$

      L'aire du triangle $ABC$ est bien $6{,}75~\text{m}^2$.
2.
   1. Les trois points $A(0\,;\,0\,;\,0)$, $B\left(\tfrac{9}{2}\,;\,0\,;\,0\right)$ et $C\left(\tfrac{9}{4}\,;\,3\,;\,0\right)$ ont une cote nulle : leurs coordonnées vérifient $z=0$. Ils ne sont pas alignés, puisque $ABC$ est un triangle d'aire non nulle. Ils définissent donc un seul plan, et $z=0$ est une équation cartésienne du plan $(ABC)$.
   2. Le point $H\left(\tfrac{3}{2}\,;\,1\,;\,0\right)$ a une cote nulle, donc il appartient au plan $(ABC)$.

      Le vecteur $\overrightarrow{DH}$ a pour coordonnées $(0\,;\,0\,;\,-3)$, donc $\overrightarrow{DH}\,=-3\,\vec{k}$. Or $\vec{k}\,(0\,;\,0\,;\,1)$ est un vecteur normal au plan d'équation $z=0$. La droite $(DH)$ est donc orthogonale au plan $(ABC)$.

      Le point $H$ est bien le projeté orthogonal de $D$ sur le plan $(ABC)$.
3. On prend pour base le triangle $ABC$, d'aire $6{,}75~\text{m}^2$. La hauteur relative à cette base est $DH=3~\text{m}$. Donc :

   $$V=\dfrac{1}{3}\times6{,}75\times3=6{,}75$$

   Le volume du module est $6{,}75~\text{m}^3$.

**Partie B**

1.
   1. On utilise deux vecteurs du plan $(BCD)$. Le vecteur $\overrightarrow{BC}$ a pour coordonnées $\left(-\tfrac{9}{4}\,;\,3\,;\,0\right)$ et $\overrightarrow{BD}$ a pour coordonnées $(-3\,;\,1\,;\,3)$. Ils ne sont pas colinéaires, car la troisième coordonnée de $\overrightarrow{BC}$ est nulle, pas celle de $\overrightarrow{BD}$, et $\overrightarrow{BC}$ n'est pas nul.

      On calcule les produits scalaires :

      $$\begin{array}{l}\vec{n}\,\cdot\,\overrightarrow{BC}\,=4\times\left(-\tfrac{9}{4}\right)+3\times3+3\times0=0\\
      \;\\
      \vec{n}\,\cdot\,\overrightarrow{BD}\,=4\times(-3)+3\times1+3\times3=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(BCD)$. C'est donc un vecteur normal à ce plan.
   2. Le plan $(BCD)$ a donc une équation de la forme $4x+3y+3z+d=0$. Le point $B\left(\tfrac{9}{2}\,;\,0\,;\,0\right)$ appartient au plan, donc $4\times\tfrac{9}{2}+d=0$, d'où $d=-18$. Une équation cartésienne du plan $(BCD)$ est bien :

      $$4x+3y+3z-18=0.$$
   3. La droite $\Delta$ est orthogonale au plan $(BCD)$, donc $\vec{n}\,(4\,;\,3\,;\,3)$ est un de ses vecteurs directeurs. Elle passe par $D\left(\tfrac{3}{2}\,;\,1\,;\,3\right)$. Une représentation paramétrique de $\Delta$ est :

      $$\begin{cases}x=\tfrac{3}{2}+4t\\
      y=1+3t\\
      z=3+3t\end{cases},\ t\in\mathbb{R}$$
2. Le point $L$ est sur $\Delta$ et dans le plan $(ABC)$ d'équation $z=0$. Sa cote vérifie donc $3+3t=0$, d'où $t=-1$. On remplace dans la représentation paramétrique :

   $$\begin{cases}x=\tfrac{3}{2}-4=-\tfrac{5}{2}\\
   y=1-3=-2\\
   z=3-3=0\end{cases}$$

   Donc $L$ a pour coordonnées $\left(-\tfrac{5}{2}\,;\,-2\,;\,0\right)$.
3. Le vecteur $\overrightarrow{DL}$ a pour coordonnées $(-4\,;\,-3\,;\,-3)$ et $\overrightarrow{DH}$ a pour coordonnées $(0\,;\,0\,;\,-3)$. On calcule :

   $$\overrightarrow{DL}\,\cdot\,\overrightarrow{DH}\,=0+0+(-3)\times(-3)=9$$

   Les longueurs sont $DL=\sqrt{16+9+9}=\sqrt{34}$ et $DH=3$. Or $\overrightarrow{DL}\,\cdot\,\overrightarrow{DH}\,=DL\times DH\times\cos\widehat{LDH}$, donc :

   $$\cos\widehat{LDH}=\dfrac{9}{3\sqrt{34}}=\dfrac{3}{\sqrt{34}}$$

   À la calculatrice, $\widehat{LDH}\approx59{,}04°$. Cet angle est strictement inférieur à $60°$ : **le module est adapté aux débutants**.
