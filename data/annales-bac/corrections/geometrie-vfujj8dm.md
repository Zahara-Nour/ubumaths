1. Le triangle est équilatéral : la hauteur issue de ~C~ coupe $[AB]$ en son milieu, de coordonnées $(3~;~0)$. Sa longueur est donc $\sqrt{(3-3)^2+\left(3\sqrt{3}-0\right)^2}=3\sqrt{3}$.
2. ~A~ et ~B~ ont pour ordonnée ~0~ : la droite ~(AB)~ a pour équation ~y=0~.
3. **Coordonnées de $C'$.** Le point $C'$ est sur ~(AB)~, donc $C'(x~;~0)$. De plus, $\overrightarrow{MC'}\cdot\overrightarrow{AB}=0$, avec $\overrightarrow{MC'}\begin{pmatrix}x-x_M\\-y_M\end{pmatrix}$ et $\overrightarrow{AB}\begin{pmatrix}6\\0\end{pmatrix}$ :

   $$6(x-x_M)=0, \text{ soit } x=x_M.$$

   Donc $C'(x_M~;~0)$.

   **Coordonnées de $B'$.** La droite ~(AC)~ a pour équation $y=\sqrt{3}\,x$, donc $B'\left(x~;~\sqrt{3}\,x\right)$. De plus, $\overrightarrow{MB'}\cdot\overrightarrow{AC}=0$, avec $\overrightarrow{AC}\begin{pmatrix}3\\3\sqrt{3}\end{pmatrix}$ :

   $$3(x-x_M)+3\sqrt{3}\left(\sqrt{3}\,x-y_M\right)=0.$$

   On divise par ~3~ et on développe : $x-x_M+3x-\sqrt{3}\,y_M=0$, donc :

   $$x=\dfrac{x_M+\sqrt{3}\,y_M}{4}$$

   et l'ordonnée est $\sqrt{3}\,x=\dfrac{\sqrt{3}\,x_M+3y_M}{4}$.

   **Coordonnées de $A'$.** La droite ~(BC)~ a pour équation $y=-\sqrt{3}(x-6)$, donc $A'\left(x~;~-\sqrt{3}(x-6)\right)$. De plus, $\overrightarrow{MA'}\cdot\overrightarrow{BC}=0$, avec $\overrightarrow{BC}\begin{pmatrix}-3\\3\sqrt{3}\end{pmatrix}$ :

   $$\begin{align*}-3(x-x_M)&\\
   {}+3\sqrt{3}\left(-\sqrt{3}(x-6)-y_M\right)&=0.\end{align*}$$

   On divise par ~3~ et on développe : $-x+x_M-3x+18-\sqrt{3}\,y_M=0$, donc :

   $$x=\dfrac{x_M-\sqrt{3}\,y_M+18}{4}$$

   et l'ordonnée, $-\sqrt{3}(x-6)$, est :

   $$\begin{align*}&-\sqrt{3}\times\dfrac{x_M-\sqrt{3}\,y_M-6}{4}\\
   &=\dfrac{-\sqrt{3}\,x_M+3y_M+6\sqrt{3}}{4}\end{align*}$$
4. ~M~ est à l'intérieur du triangle, donc $y_M>0$ et $MC'=y_M$.

   On calcule $\overrightarrow{MB'}\begin{pmatrix}\dfrac{-3x_M+\sqrt{3}\,y_M}{4}\\\dfrac{\sqrt{3}\,x_M-y_M}{4}\end{pmatrix}$, soit $\overrightarrow{MB'}=\dfrac{\sqrt{3}\,x_M-y_M}{4}\begin{pmatrix}-\sqrt{3}\\1\end{pmatrix}$. Ce dernier vecteur a pour norme $\sqrt{3+1}=2$. Comme ~M~ est au-dessous de la droite ~(AC)~, $\sqrt{3}\,x_M-y_M>0$ et :

   $$MB'=\dfrac{\sqrt{3}\,x_M-y_M}{2}.$$

   De même, $\overrightarrow{MA'}=\dfrac{6\sqrt{3}-\sqrt{3}\,x_M-y_M}{4}\begin{pmatrix}\sqrt{3}\\1\end{pmatrix}$. Comme ~M~ est au-dessous de la droite ~(BC)~, $6\sqrt{3}-\sqrt{3}\,x_M-y_M>0$ et :

   $$MA'=\dfrac{6\sqrt{3}-\sqrt{3}\,x_M-y_M}{2}.$$
5. On additionne d'abord $MA'$ et $MB'$ : les termes en $x_M$ s'annulent.

   $$MA'+MB'=\dfrac{6\sqrt{3}-2y_M}{2}=3\sqrt{3}-y_M$$

   Comme $MC'=y_M$, on obtient $MA'+MB'+MC'=3\sqrt{3}$.

   **La somme ne dépend pas de la position de ~M~ : elle est égale à la longueur des hauteurs du triangle.** C'est le théorème de Viviani.
