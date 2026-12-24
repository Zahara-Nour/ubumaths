1. Dans ce repère, $A(0\,;\,0\,;\,0)$ et $B(1\,;\,0\,;\,0)$. Le point $I$ est le milieu de $[AB]$, donc $I\left(\dfrac{1}{2}\,;\,0\,;\,0\right)$.

   De même, $C(1\,;\,1\,;\,0)$ et $G(1\,;\,1\,;\,1)$. Le point $J$ est le milieu de $[CG]$, donc $J\left(1\,;\,1\,;\,\dfrac{1}{2}\right)$.
2. On a $E(0\,;\,0\,;\,1)$, $F(1\,;\,0\,;\,1)$ et $H(0\,;\,1\,;\,1)$. On en déduit :

   $$\overrightarrow{EJ}\left(1\,;\,1\,;\,-\dfrac{1}{2}\right)$$

   ainsi que $\overrightarrow{FH}\,(-1\,;\,1\,;\,0)$ et $\overrightarrow{FI}\left(-\dfrac{1}{2}\,;\,0\,;\,-1\right)$.

   Le repère est orthonormé, on calcule donc les produits scalaires à l'aide des coordonnées :

   $$\overrightarrow{EJ}\,\cdot\overrightarrow{FH}\,=1\times(-1)+1\times1+0=0$$

   et

   $$\overrightarrow{EJ}\,\cdot\overrightarrow{FI}\,=-\dfrac{1}{2}+0+\dfrac{1}{2}=0$$

   Les vecteurs $\overrightarrow{FH}$ et $\overrightarrow{FI}$ ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{FI}$ est nulle, pas celle de $\overrightarrow{FH}$, et $\overrightarrow{FI}$ n'est pas le vecteur nul. Le vecteur $\overrightarrow{EJ}$ est orthogonal à deux vecteurs non colinéaires du plan $(FHI)$ : il est **normal à ce plan**.
3. Le vecteur $\vec{n}=-2\,\overrightarrow{EJ}$, de coordonnées $(-2\,;\,-2\,;\,1)$, est aussi normal au plan $(FHI)$. Ce plan a donc une équation de la forme :

   $$-2x-2y+z+d=0$$

   Le point $F(1\,;\,0\,;\,1)$ appartient au plan, donc $-2-0+1+d=0$, d'où $d=1$. Une équation cartésienne du plan $(FHI)$ est bien $-2x-2y+z+1=0$.
4. La droite $(EJ)$ passe par $E(0\,;\,0\,;\,1)$ et a pour vecteur directeur $\overrightarrow{EJ}\left(1\,;\,1\,;\,-\dfrac{1}{2}\right)$. Elle a donc pour représentation paramétrique :

   $$\begin{cases}x=t\\
   y=t\\
   z=1-\tfrac{1}{2}t\end{cases},\ t\in\mathbb{R}$$
5.
   1. La droite $(EJ)$ passe par $E$ et est orthogonale au plan $(FHI)$. Le point $K$ est donc l'intersection de cette droite et de ce plan. Il a pour coordonnées $\left(t\,;\,t\,;\,1-\dfrac{1}{2}t\right)$, où $t$ vérifie :

      $$\begin{array}{cl}&-2t-2t+1-0{,}5t+1=0\\
      \iff&-4{,}5t+2=0\\
      \iff&t=\dfrac{4}{9}\end{array}$$

      Alors $1-\dfrac{1}{2}\times\dfrac{4}{9}=\dfrac{7}{9}$. Donc $K\left(\dfrac{4}{9}\,;\,\dfrac{4}{9}\,;\,\dfrac{7}{9}\right)$.
   2. On choisit pour base le triangle $EFH$. Il est rectangle en $E$, car $EFGH$ est un carré de côté $1~\text{cm}$. Son aire est donc :

      $$\dfrac{EF\times EH}{2}=\dfrac{1\times1}{2}=\dfrac{1}{2}~\text{cm}^2$$

      Le point $L$ est le projeté orthogonal de $I$ sur le plan $(EFH)$ : la hauteur relative à cette base est $IL$. Le milieu $L$ de $[EF]$ a pour coordonnées $\left(\dfrac{1}{2}\,;\,0\,;\,1\right)$, donc $\overrightarrow{IL}\,(0\,;\,0\,;\,1)$ et $IL=1~\text{cm}$.

      Le volume $V$ de la pyramide $EFHI$ est :

      $$V=\dfrac{1}{3}\times\dfrac{1}{2}\times1=\dfrac{1}{6}~\text{cm}^3.$$
   3. On choisit maintenant pour base le triangle $FHI$, d'aire $\mathcal{A}$. La hauteur relative à cette base est $EK$, car $K$ est le projeté orthogonal de $E$ sur le plan $(FHI)$.

      D'après la question 5.a, $\overrightarrow{EK}\,=\dfrac{4}{9}\,\overrightarrow{EJ}$. Or :

      $$EJ=\sqrt{1^2+1^2+\left(-\dfrac{1}{2}\right)^2}=\sqrt{\dfrac{9}{4}}=\dfrac{3}{2}$$

      Donc $EK=\dfrac{4}{9}\times\dfrac{3}{2}=\dfrac{2}{3}~\text{cm}$.

      Le volume de la pyramide s'écrit aussi $V=\dfrac{1}{3}\times\mathcal{A}\times EK$, c'est-à-dire :

      $$\dfrac{1}{6}=\dfrac{1}{3}\times\mathcal{A}\times\dfrac{2}{3}=\dfrac{2}{9}\mathcal{A}$$

      On en déduit $\mathcal{A}=\dfrac{1}{6}\times\dfrac{9}{2}=\dfrac{3}{4}$. L'aire du triangle $FHI$ est $\dfrac{3}{4}~\text{cm}^2$.
