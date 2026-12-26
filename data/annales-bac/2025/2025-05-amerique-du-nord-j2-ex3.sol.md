**Partie A**

**Affirmation 1 : vraie.**

On transforme chaque vecteur du membre de droite :

- $I$ est le milieu de $[AB]$, donc $2\overrightarrow{BI}=\overrightarrow{BA}$ ;
- $M$ est le milieu de $[DH]$ et $J$ celui de $[BF]$, avec $\overrightarrow{DH}=\overrightarrow{BF}$, donc $\overrightarrow{DM}=\overrightarrow{JF}$ ;
- $-\overrightarrow{CB}=\overrightarrow{BC}$.

Dans le cube, $\overrightarrow{BA}=\overrightarrow{FE}$ et $\overrightarrow{BC}=\overrightarrow{EH}$. Avec la relation de Chasles :

$$\begin{array}{rcl}2\overrightarrow{BI}+\overrightarrow{DM}-\overrightarrow{CB}&=&\overrightarrow{FE}+\overrightarrow{JF}+\overrightarrow{EH}\\
&=&\overrightarrow{JF}+\overrightarrow{FE}+\overrightarrow{EH}\\
&=&\overrightarrow{JH}.\end{array}$$

**Affirmation 2 : fausse.**

D'après la relation de Chasles, $\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{BG}$. Or $ABGH$ est un parallélogramme, car $\overrightarrow{AB}=\overrightarrow{HG}$. Donc $\overrightarrow{BG}=\overrightarrow{AH}$ et :

$$\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AH}$$

Le vecteur $\overrightarrow{AG}$ est une combinaison linéaire de $\overrightarrow{AB}$ et $\overrightarrow{AH}$ : ces trois vecteurs sont coplanaires. Ils ne forment pas une base de l'espace.

**Affirmation 3 : vraie.**

On exprime les deux vecteurs avec $\overrightarrow{AB}$ et $\overrightarrow{AE}$. D'une part, $\overrightarrow{IB}=\dfrac{1}{2}\overrightarrow{AB}$. D'autre part :

$$\overrightarrow{LM}=\overrightarrow{LD}+\overrightarrow{DM}=-\dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{AE}$$

En développant le produit scalaire :

$$\overrightarrow{IB}\cdot\overrightarrow{LM}=-\dfrac{1}{4}AB^2+\dfrac{1}{4}\overrightarrow{AB}\cdot\overrightarrow{AE}$$

Or $AB=1$, et $\overrightarrow{AB}\cdot\overrightarrow{AE}=0$ car les arêtes $[AB]$ et $[AE]$ sont perpendiculaires. Donc $\overrightarrow{IB}\cdot\overrightarrow{LM}=-\dfrac{1}{4}$.

**Partie B**

**Affirmation 4 : fausse.**

Le plan $\mathcal{P}$ a pour vecteur normal $\vec{n}\,(2\,;\,-1\,;\,3)$, et la droite $(AB)$ a pour vecteur directeur $\overrightarrow{AB}(3\,;\,-3\,;\,8)$. On calcule :

$$\vec{n}\cdot\overrightarrow{AB}=2\times3+(-1)\times(-3)+3\times8=33$$

Ce produit scalaire n'est pas nul : $\vec{n}$ et $\overrightarrow{AB}$ ne sont pas orthogonaux. La droite $(AB)$ n'est donc pas parallèle au plan $\mathcal{P}$.

**Affirmation 5 : vraie.**

Le plan d'équation $-2x+y-3z+34=0$ a pour vecteur normal $(-2\,;\,1\,;\,-3)$, c'est-à-dire $-\vec{n}$. Ce vecteur est colinéaire à $\vec{n}$ : ce plan est parallèle à $\mathcal{P}$.

De plus, avec les coordonnées de $B(5\,;\,-3\,;\,7)$ :

$$-2\times5+(-3)-3\times7+34=0$$

Le point $B$ appartient à ce plan. Il n'y a qu'un plan parallèle à $\mathcal{P}$ passant par $B$ : c'est bien $\mathcal{P}'$.

**Affirmation 6 : vraie.**

On note $R$ le projeté orthogonal de $A$ sur $\mathcal{P}$ : la distance de $A$ à $\mathcal{P}$ est $AR$. La droite $(AR)$ passe par $A(2\,;\,0\,;\,-1)$ et a pour vecteur directeur $\vec{n}$. Elle a donc pour représentation paramétrique :

$$\begin{cases}x=2+2t\\
y=-t\\
z=-1+3t\end{cases}\quad\text{où }t\in\mathbb{R}$$

Le point $R$ est l'intersection de cette droite et de $\mathcal{P}$. Son paramètre $t$ vérifie :

$$2(2+2t)-(-t)+3(-1+3t)+6=0$$

c'est-à-dire $14t+7=0$, donc $t=-\dfrac{1}{2}$. Ainsi $\overrightarrow{AR}=-\dfrac{1}{2}\vec{n}$.

Comme $\lVert\vec{n}\rVert=\sqrt{2^2+(-1)^2+3^2}=\sqrt{14}$ :

$$AR=\dfrac{1}{2}\lVert\vec{n}\rVert=\dfrac{\sqrt{14}}{2}.$$

**Affirmation 7 : fausse.**

La droite $(AB)$ passe par $A$ et a pour vecteur directeur $\overrightarrow{AB}(3\,;\,-3\,;\,8)$ :

$$\begin{cases}x=2+3s\\
y=-3s\\
z=-1+8s\end{cases}\quad\text{où }s\in\mathbb{R}$$

On cherche un point commun à $(AB)$ et à $(d)$, c'est-à-dire des réels $s$ et $k$ tels que :

$$\begin{cases}2+3s=-12+2k\\
-3s=6\\
-1+8s=3-5k\end{cases}$$

La deuxième équation donne $s=-2$. La première devient $-4=-12+2k$, donc $k=4$. On vérifie la troisième : $-1+8\times(-2)=-17$ et $3-5\times4=-17$.

Les droites $(AB)$ et $(d)$ ont un point commun, de coordonnées $(-4\,;\,6\,;\,-17)$. Elles sont donc coplanaires.
