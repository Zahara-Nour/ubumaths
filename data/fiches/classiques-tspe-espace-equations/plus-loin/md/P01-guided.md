Comment trouver, par un seul calcul, un vecteur orthogonal à deux vecteurs donnés ? Avec le **produit vectoriel**, un outil étudié dans le supérieur. On va voir qu'il donne aussi des aires, des volumes et des distances. L'espace est muni d'un repère orthonormé.

**Définition.** Le **produit vectoriel** des vecteurs $\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$ et $\vec{v}\begin{pmatrix}a'\\b'\\c'\end{pmatrix}$ est le vecteur noté $\vec{u}\wedge\vec{v}$ (on lit « u vectoriel v »), de coordonnées :

$$\begin{pmatrix}bc'-cb'\\ca'-ac'\\ab'-ba'\end{pmatrix}$$

**Comment les retrouver.** On écrit les coordonnées des deux vecteurs côte à côte, puis on recopie dessous les deux premières lignes. Voici le tableau pour $\vec{u}\begin{pmatrix}1\\2\\2\end{pmatrix}$ et $\vec{v}\begin{pmatrix}2\\1\\-2\end{pmatrix}$ :

| Ligne | $\vec{u}$ | $\vec{v}$ |
| --- | --- | --- |
| 1 | $1$ | $2$ |
| 2 | $2$ | $1$ |
| 3 | $2$ | $-2$ |
| 4 | $1$ | $2$ |
| 5 | $2$ | $1$ |

On calcule trois « produits en croix » : nombre de gauche en haut fois nombre de droite en bas, moins nombre de gauche en bas fois nombre de droite en haut.

- Lignes 2 et 3 : $2\times(-2)-2\times1=-6$.
- Lignes 3 et 4 : $2\times2-1\times(-2)=6$.
- Lignes 4 et 5 : $1\times1-2\times2=-3$.

Donc $\vec{u}\wedge\vec{v}\begin{pmatrix}-6\\6\\-3\end{pmatrix}$.

```figure
fenetre: -1.3 ; 3.877 ; -0.946 ; 3.15
taille: moyenne
description: Vus en perspective, deux vecteurs tracés à partir du même point et le parallélogramme construit sur ces deux vecteurs. Leur produit vectoriel est tracé à partir du même point.
---
polygone(point(0, 0, visible=faux), point(2.296, -0.496, visible=faux), point(3.477, -0.199, visible=faux), point(1.181, 0.297, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15)
vecteur(point(0, 0, visible=faux), point(2.296, -0.496, visible=faux), couleur="bleu", epaisseur=3)
vecteur(point(0, 0, visible=faux), point(1.181, 0.297, visible=faux), couleur="bleu", epaisseur=3)
vecteur(point(0, 0, visible=faux), point(0, 2.85, visible=faux), couleur="orange", epaisseur=3)
texte(1.148, -0.548, "u")
texte(0.541, 0.509, "v")
texte(-0.62, 2.35, "u ∧ v")
```

1. **Un vecteur orthogonal aux deux autres.** Soit $\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$ et $\vec{v}\begin{pmatrix}a'\\b'\\c'\end{pmatrix}$ deux vecteurs.
   a. Démontrer que $\vec{u}\wedge\vec{v}$ est orthogonal à $\vec{u}$ et à $\vec{v}$.
   b. Démontrer que $\vec{v}\wedge\vec{u}=-\left(\vec{u}\wedge\vec{v}\right)$.
2. **Une aire.**
   a. En développant les deux membres, démontrer que :

      $$\|\vec{u}\wedge\vec{v}\|^2+(\vec{u}\cdot\vec{v})^2=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

   b. On suppose que $\vec{u}$ et $\vec{v}$ ne sont pas nuls, et on note $\theta$ l'angle entre ces vecteurs, avec $0^\circ\leqslant\theta\leqslant180^\circ$. Démontrer que $\|\vec{u}\wedge\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$. En déduire que, si $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires, ce nombre est l'aire du parallélogramme construit sur $\vec{u}$ et $\vec{v}$.
   c. Démontrer que $\vec{u}\wedge\vec{v}=\vec{0}$ si et seulement si $\vec{u}$ et $\vec{v}$ sont colinéaires. En déduire un vecteur normal à un plan dirigé par deux vecteurs non colinéaires $\vec{u}$ et $\vec{v}$.
3. **Un plan.** On donne $A(1\,;0\,;0)$, $B(0\,;2\,;0)$ et $C(0\,;0\,;3)$.
   a. Calculer les coordonnées et la norme de $\overrightarrow{AB}\wedge\overrightarrow{AC}$. En déduire une équation cartésienne du plan $(ABC)$ et l'aire du triangle $ABC$.
   b. Déterminer les coordonnées du projeté orthogonal $H$ de $O$ sur le plan $(ABC)$, puis la distance $OH$.
   c. Calculer de deux façons le volume du tétraèdre $OABC$.
4. **Un volume.** Soit $\vec{u}$ et $\vec{v}$ deux vecteurs non colinéaires, $\vec{w}$ un vecteur et $S$ un point. On place les points $I$, $J$ et $K$ tels que $\overrightarrow{SI}=\vec{u}$, $\overrightarrow{SJ}=\vec{v}$ et $\overrightarrow{SK}=\vec{w}$. On note $\vec{n}=\vec{u}\wedge\vec{v}$.
   a. Soit $L$ le projeté orthogonal de $K$ sur le plan $(SIJ)$. Démontrer que $KL=\dfrac{|\vec{n}\cdot\vec{w}|}{\|\vec{n}\|}$.
   b. Un **parallélépipède** est un solide dont les six faces sont des parallélogrammes ; son volume est le produit de l'aire d'une base par la hauteur correspondante. On suppose que $K$ n'est pas dans le plan $(SIJ)$. Démontrer que le volume du parallélépipède d'arêtes $[SI]$, $[SJ]$ et $[SK]$ est $|(\vec{u}\wedge\vec{v})\cdot\vec{w}|$, et que celui du tétraèdre $SIJK$ en est le sixième.
   c. À quelle condition sur $(\vec{u}\wedge\vec{v})\cdot\vec{w}$ les vecteurs $\vec{u}$, $\vec{v}$ et $\vec{w}$ sont-ils coplanaires ?
   d. Avec les points de la question 3), on donne aussi $D(1\,;2\,;3)$ et $E(2\,;-2\,;0)$. Calculer le volume du tétraèdre $ABCD$. Le point $E$ est-il dans le plan $(ABC)$ ?
5. **La distance entre deux droites.** On reprend $\vec{u}\begin{pmatrix}1\\2\\2\end{pmatrix}$, $\vec{v}\begin{pmatrix}2\\1\\-2\end{pmatrix}$ et $\vec{n}=\vec{u}\wedge\vec{v}$, calculé plus haut. La droite $d_1$ passe par $O$ et est dirigée par $\vec{u}$. La droite $d_2$ passe par $G(1\,;3\,;1)$ et est dirigée par $\vec{v}$.
   a. Calculer $\overrightarrow{OG}\cdot\vec{n}$. En déduire que $d_1$ et $d_2$ ne sont pas coplanaires.
   b. Soit $M$ un point de $d_1$ et $N$ un point de $d_2$. Démontrer que $\overrightarrow{MN}\cdot\vec{n}=9$, puis que $MN\geqslant1$.
   c. Déterminer $M$ et $N$ tels que $\overrightarrow{MN}=\dfrac{1}{9}\vec{n}$. Quelle est la plus courte distance entre un point de $d_1$ et un point de $d_2$ ?
