1. $F(3\,;\,0\,;\,1)$, $H(0\,;\,1\,;\,1)$ et $M\left(\dfrac{3}{2}\,;\,1\,;\,0\right)$.
2.
   1. On calcule les coordonnées de deux vecteurs du plan $(HMF)$ :

      $$\overrightarrow{HM}\begin{pmatrix}1{,}5\\0\\-1\end{pmatrix}\quad\text{et}\quad\overrightarrow{HF}\begin{pmatrix}3\\-1\\0\end{pmatrix}$$

      Ils ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{HM}$ est nulle, pas celle de $\overrightarrow{HF}$, et $\overrightarrow{HM}$ n'est pas nul. Ils dirigent donc le plan $(HMF)$.

      Le repère est orthonormé, donc :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{HM}&=&2\times1{,}5+6\times0+3\times(-1)\\
      &=&3-3=0\end{array}$$

      et

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{HF}&=&2\times3+6\times(-1)+3\times0\\
      &=&6-6=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(HMF)\,:$ c'est un vecteur normal à ce plan.
   2. Le plan $(HMF)$ a pour vecteur normal $\vec{n}$, donc il a une équation de la forme :

      $$2x+6y+3z+d=0$$

      Le point $F(3\,;\,0\,;\,1)$ appartient au plan, donc $6+0+3+d=0$, d'où $d=-9$. Une équation cartésienne du plan $(HMF)$ est bien :

      $$2x+6y+3z-9=0.$$
   3. Le plan $\mathcal{P}$ a pour vecteur normal $\vec{m}\,(5\,;\,15\,;\,-3)$. Deux plans sont parallèles si, et seulement si, leurs vecteurs normaux sont colinéaires.

      Si $\vec{m}=k\,\vec{n}$, alors la première coordonnée donne $k=\dfrac{5}{2}$, et la troisième donne $k=-1$. C'est impossible : $\vec{m}$ et $\vec{n}$ ne sont pas colinéaires.

      Le plan $\mathcal{P}$ n'est donc pas parallèle au plan $(HMF)$.
3. On a $D(0\,;\,1\,;\,0)$ et $G(3\,;\,1\,;\,1)$, donc la droite $(DG)$ a pour vecteur directeur $\overrightarrow{DG}\,(3\,;\,0\,;\,1)$. Elle passe par $D$. Une représentation paramétrique de $(DG)$ est donc :

   $$\begin{cases}x=3t\\
   y=1\\
   z=t\end{cases}\quad\text{où }t\in\mathbb{R}.$$
4. Le point $N$ appartient à $(DG)$, donc il a pour coordonnées $(3t\,;\,1\,;\,t)$ pour un certain réel $t$. Il appartient aussi au plan $(HMF)$, donc :

   $$\begin{array}{rcl}2\times3t+6\times1+3t-9=0&\iff&9t-3=0\\
   &\iff&t=\dfrac{1}{3}\end{array}$$

   On remplace $t$ par $\dfrac{1}{3}$ dans la représentation paramétrique : $N\left(1\,;\,1\,;\,\dfrac{1}{3}\right)$.
5. Le point $R$ est le projeté orthogonal de $G$ sur le plan $(HMF)$ lorsque deux conditions sont réunies : $R$ appartient au plan, et le vecteur $\overrightarrow{GR}$ est colinéaire au vecteur normal $\vec{n}$.

   **Première condition.** On remplace $x$, $y$ et $z$ par les coordonnées de $R$ dans $2x+6y+3z-9$ :

   $$2\times3+6\times\dfrac{1}{4}+3\times\dfrac{1}{2}-9$$

   Ce nombre vaut $6+1{,}5+1{,}5-9=0$. Le point $R$ appartient bien au plan $(HMF)$.

   **Seconde condition.** Avec $G(3\,;\,1\,;\,1)$, on obtient $\overrightarrow{GR}\,\left(0\,;\,-\dfrac{3}{4}\,;\,-\dfrac{1}{2}\right)$. La première coordonnée de $\overrightarrow{GR}$ est nulle, pas celle de $\vec{n}\,(2\,;\,6\,;\,3)$, et $\overrightarrow{GR}$ n'est pas nul. Les deux vecteurs ne sont donc pas colinéaires.

   Le point $R$ n'est pas le projeté orthogonal de $G$ sur le plan $(HMF)$.
