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

1. **Orthogonalité et aire.** Soit $\vec{u}$ et $\vec{v}$ deux vecteurs. Démontrer que $\vec{u}\wedge\vec{v}$ est orthogonal à $\vec{u}$ et à $\vec{v}$, puis que :

   $$\|\vec{u}\wedge\vec{v}\|^2+(\vec{u}\cdot\vec{v})^2=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

   En déduire que $\vec{u}\wedge\vec{v}=\vec{0}$ si et seulement si $\vec{u}$ et $\vec{v}$ sont colinéaires et que, dans le cas contraire, $\|\vec{u}\wedge\vec{v}\|$ est l'aire du parallélogramme construit sur $\vec{u}$ et $\vec{v}$.
2. **Un plan.** On donne $A(1\,;0\,;0)$, $B(0\,;2\,;0)$ et $C(0\,;0\,;3)$. À l'aide d'un produit vectoriel, déterminer une équation cartésienne du plan $(ABC)$ et l'aire du triangle $ABC$. Calculer la distance de $O$ au plan $(ABC)$, puis, de deux façons, le volume du tétraèdre $OABC$.
3. **Un volume.** Soit $SIJK$ un tétraèdre. Démontrer que son volume est :

   $$\dfrac{1}{6}\left|\left(\overrightarrow{SI}\wedge\overrightarrow{SJ}\right)\cdot\overrightarrow{SK}\right|$$

   On pourra utiliser le projeté orthogonal $L$ de $K$ sur le plan $(SIJ)$. Avec les points de la question 2), calculer le volume du tétraèdre $ABCD$, où $D(1\,;2\,;3)$. Le point $E(2\,;-2\,;0)$ est-il dans le plan $(ABC)$ ?
4. **La distance entre deux droites.** On reprend les vecteurs $\vec{u}\begin{pmatrix}1\\2\\2\end{pmatrix}$ et $\vec{v}\begin{pmatrix}2\\1\\-2\end{pmatrix}$ de l'exemple. La droite $d_1$ passe par $O$ et est dirigée par $\vec{u}$. La droite $d_2$ passe par $G(1\,;3\,;1)$ et est dirigée par $\vec{v}$. Soit $M$ un point de $d_1$ et $N$ un point de $d_2$. Démontrer que $\overrightarrow{MN}\cdot(\vec{u}\wedge\vec{v})$ ne dépend pas de $M$ et $N$. En déduire la plus courte distance entre un point de $d_1$ et un point de $d_2$, et les points $M$ et $N$ pour lesquels elle est atteinte.
