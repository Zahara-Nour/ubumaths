**Partie A**

1. On calcule les coordonnées des vecteurs $\overrightarrow{AB}\,(3\,;\,3\,;\,3)$ et $\overrightarrow{AC}\,(3\,;\,0\,;\,-3)$. Le repère est orthonormé, donc :

   $$\overrightarrow{AB}\,\cdot\,\overrightarrow{AC}\,=3\times3+3\times0+3\times(-3)=0$$

   Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont orthogonaux, donc le triangle $ABC$ est rectangle en $A$.
2. On remplace $x$, $y$ et $z$ par les coordonnées de $A$ :

   $$3+(-2)+2-3=0$$

   L'équation est vérifiée : $A$ est un point du plan $P$.
3. Le plan $P'$ est orthogonal à la droite $(AC)$, donc $\overrightarrow{AC}\,(3\,;\,0\,;\,-3)$ est un vecteur normal à $P'.$ Le vecteur $\dfrac{1}{3}\overrightarrow{AC}$, de coordonnées $(1\,;\,0\,;\,-1)$, l'est aussi. Le plan $P'$ a donc une équation de la forme :

   $$x-z+d=0$$

   Le point $A(3\,;\,-2\,;\,2)$ appartient à $P'$, donc $3-2+d=0$, d'où $d=-1$.

   Une équation cartésienne de $P'$ est $x-z-1=0$.
4. Notons $\delta$ la droite de représentation paramétrique donnée. On montre que tous ses points sont dans les deux plans. Pour tout réel $t$ :

   $$(t+1)+(-2t+2)+t-3=0$$

   donc le point de paramètre $t$ appartient à $P.$ De même :

   $$(t+1)-t-1=0$$

   donc ce point appartient à $P'.$

   La droite $\delta$ est ainsi contenue dans $P$ et dans $P'$, donc dans leur intersection. Or cette intersection est la droite $(\Delta)$. Les deux droites sont donc confondues : la représentation paramétrique donnée est bien celle de $(\Delta)$.

**Partie B**

1. On a $\overrightarrow{AD}\,(-3\,;\,6\,;\,-3)$. On calcule deux produits scalaires :

   $$\begin{array}{rcl}\overrightarrow{AD}\,\cdot\,\overrightarrow{AB}&=&-9+18-9=0\\
   \overrightarrow{AD}\,\cdot\,\overrightarrow{AC}&=&-9+0+9=0\end{array}$$

   Le vecteur $\overrightarrow{AD}$ est orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AC}$. Ces deux vecteurs du plan $(ABC)$ ne sont pas colinéaires, car le triangle $ABC$ est rectangle en $A$. La droite $(AD)$ est donc orthogonale au plan $(ABC)$.
2. On prend pour base le triangle $ABC$. La hauteur correspondante est $[AD]$, d'après la question précédente. On calcule les longueurs :

   $$\begin{array}{rcl}AB&=&\sqrt{3^2+3^2+3^2}=3\sqrt{3}\\
   AC&=&\sqrt{3^2+0^2+(-3)^2}=3\sqrt{2}\\
   AD&=&\sqrt{(-3)^2+6^2+(-3)^2}=3\sqrt{6}\end{array}$$

   Le triangle $ABC$ est rectangle en $A$, donc son aire est :

   $$\mathcal{B}=\dfrac{AB\times AC}{2}=\dfrac{3\sqrt{3}\times3\sqrt{2}}{2}=\dfrac{9\sqrt{6}}{2}$$

   Le volume de la pyramide est donc :

   $$V=\dfrac{1}{3}\times\dfrac{9\sqrt{6}}{2}\times3\sqrt{6}=\dfrac{9\times6}{2}=27.$$

   Le volume est égal à $27$ unités de volume.
3. **Avec les coordonnées.** On a $\overrightarrow{DB}\,(6\,;\,-3\,;\,6)$ et $\overrightarrow{DC}\,(6\,;\,-6\,;\,0)$, donc :

   $$\overrightarrow{DB}\,\cdot\,\overrightarrow{DC}\,=36+18+0=54$$

   **Avec les longueurs et l'angle.** On calcule :

   $$\begin{array}{rcl}DB&=&\sqrt{36+9+36}=\sqrt{81}=9\\
   DC&=&\sqrt{36+36+0}=\sqrt{72}=6\sqrt{2}\end{array}$$

   donc :

   $$\begin{array}{rcl}\overrightarrow{DB}\,\cdot\,\overrightarrow{DC}&=&DB\times DC\times\cos\widehat{BDC}\\
   &=&54\sqrt{2}\times\cos\widehat{BDC}\end{array}$$

   **Conclusion.** En égalant les deux résultats :

   $$\cos\widehat{BDC}=\dfrac{54}{54\sqrt{2}}=\dfrac{1}{\sqrt{2}}=\dfrac{\sqrt{2}}{2}$$

   L'angle géométrique $\widehat{BDC}$ est compris entre $0$ et $\pi$, donc $\widehat{BDC}=\dfrac{\pi}{4}$.
4. Soit $K$ le projeté orthogonal de $C$ sur la droite $(DB)$. Dans le triangle $DKC$, rectangle en $K$ :

   $$CK=DC\times\sin\widehat{BDC}=6\sqrt{2}\times\dfrac{\sqrt{2}}{2}=6$$

   La hauteur issue de $C$ dans le triangle $BDC$ mesure donc $6$, et l'aire de ce triangle est :

   $$\dfrac{DB\times CK}{2}=\dfrac{9\times6}{2}=27.$$
5. On calcule de nouveau le volume de la pyramide $ABCD$, en prenant cette fois pour base le triangle $BCD$. La hauteur correspondante est la distance $h$ du point $A$ au plan $(BCD)$, donc :

   $$V=\dfrac{1}{3}\times27\times h=9h$$

   Or $V=27$ d'après la question 2. Donc $9h=27$, d'où $h=3$.

   La distance du point $A$ au plan $(BCD)$ est égale à $3$.
