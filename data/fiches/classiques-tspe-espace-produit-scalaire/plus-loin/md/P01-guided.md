Dans un plan, un seul cercle passe par trois points non alignés. Dans l'espace, combien de sphères passent par les quatre sommets d'un tétraèdre ? On va démontrer qu'il y en a toujours une et une seule, puis la trouver sur des exemples.

**Rappels.** La **sphère** de centre $\Omega$ et de rayon $r$ est l'ensemble des points situés à la distance $r$ de $\Omega$. Le plan passant par un point $K$ et de vecteur normal $\vec{n}$ est l'ensemble des points $M$ tels que $\overrightarrow{KM}\cdot\vec{n}=0$.

**Définition.** Le **plan médiateur** d'un segment $[AB]$ est le plan passant par le milieu $I$ de $[AB]$ et de vecteur normal $\overrightarrow{AB}$.

```figure
fenetre: -2.716 ; 2.716 ; -2.046 ; 2.046
taille: moyenne
description: Un segment [AB] de milieu I et, vue en perspective, une partie du plan passant par I et perpendiculaire à (AB). Un point M de ce plan est relié à A et à B. Les parties des segments situées derrière le plan sont en tirets.
---
polygone(point(-1.261, -1.073, visible=faux), point(1.261, -1.746, visible=faux), point(1.261, 1.073, visible=faux), point(-1.261, 1.746, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
segment(point(0, 0, visible=faux), point(-2.216, -0.97, visible=faux), couleur="noir", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.261, 0.552, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
segment(point(1.261, 0.552, visible=faux), point(2.216, 0.97, visible=faux), couleur="noir", epaisseur=2)
segment(point(0.394, 0.834, visible=faux), point(-2.216, -0.97, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.394, 0.834, visible=faux), point(1.261, 0.899, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
segment(point(1.261, 0.899, visible=faux), point(2.216, 0.97, visible=faux), couleur="orange", epaisseur=2)
A = point(2.216, 0.97, couleur="noir", etiquette="aucune")
texte(2.333, 1.29, "A")
B = point(-2.216, -0.97, couleur="noir", etiquette="aucune")
texte(-2.457, -0.73, "B")
I = point(0, 0, couleur="noir", etiquette="aucune")
texte(0.144, -0.308, "I")
M = point(0.394, 0.834, couleur="noir", etiquette="aucune")
texte(0.115, 1.029, "M")
```

Dans tout l'exercice, $ABCD$ est un tétraèdre : ses quatre sommets ne sont pas dans un même plan. En particulier, trois d'entre eux ne sont jamais alignés.

1. **Le plan médiateur.** Soit $M$ un point de l'espace.
   a. Démontrer que $MB^2-MA^2=-2\,\overrightarrow{IM}\cdot\overrightarrow{AB}$. En déduire que le plan médiateur de $[AB]$ est l'ensemble des points $M$ tels que $MA=MB$.
   b. Démontrer que $MA=MB$ équivaut aussi à $\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$.
2. **Une sphère et une seule.**
   a. Démontrer que les plans médiateurs de $[AB]$ et de $[AC]$ se coupent selon une droite. On la note $\Delta$. Que peut-on dire des distances d'un point de $\Delta$ aux points $A$, $B$ et $C$ ?
   b. Soit $\vec{d}$ un vecteur directeur de $\Delta$. Démontrer que $\vec{d}$ est un vecteur normal au plan $(ABC)$.
   c. On suppose que $\Delta$ est parallèle au plan médiateur de $[AD]$, ou contenue dans ce plan. Démontrer que $D$ serait alors dans le plan $(ABC)$. Conclure.
   d. En déduire qu'il existe un unique point $\Omega$ à égale distance de $A$, $B$, $C$ et $D$, puis qu'une seule sphère passe par ces quatre points. On l'appelle la **sphère circonscrite** au tétraèdre.
3. **Un exemple.** Dans un repère orthonormé, on donne $A(0\,;0\,;0)$, $B(4\,;0\,;0)$, $C(6\,;6\,;0)$ et $D(0\,;2\,;6)$.
   a. Vérifier que le vecteur $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$ est normal au plan $(ABC)$, puis que $D$ n'est pas dans ce plan.
   b. À l'aide de la question 1) b), calculer les coordonnées de $\Omega$.
   c. Calculer le rayon de la sphère circonscrite, puis vérifier que $\Omega D$ a la même valeur.
4. **Pavé et tétraèdre régulier.** On change de tétraèdre, toujours dans un repère orthonormé.
   a. Soit $p$, $q$ et $s$ trois nombres strictement positifs. On donne $A(0\,;0\,;0)$, $B(p\,;0\,;0)$, $C(0\,;q\,;0)$ et $D(0\,;0\,;s)$ : ce sont quatre sommets d'un pavé droit. Déterminer le centre et le rayon de la sphère circonscrite à $ABCD$, puis démontrer qu'elle passe par les huit sommets du pavé.
   b. Un tétraèdre est **régulier** quand ses six arêtes ont la même longueur. Soit un cube d'arête $c$. On choisit quatre de ses sommets : $A(0\,;0\,;0)$, $B(c\,;c\,;0)$, $C(c\,;0\,;c)$ et $D(0\,;c\,;c)$. Démontrer que $ABCD$ est un tétraèdre régulier, d'arête $a=c\sqrt{2}$. Pour vérifier que $D$ n'est pas dans le plan $(ABC)$, on pourra utiliser le vecteur $\vec{n}\begin{pmatrix}1\\-1\\-1\end{pmatrix}$.
   c. En déduire que le rayon de la sphère circonscrite à un tétraèdre régulier d'arête $a$ est $\dfrac{a\sqrt{6}}{4}$.
5. **Le point de Monge.** Ce point porte le nom de Gaspard Monge, fondateur de la géométrie descriptive. $ABCD$ est de nouveau un tétraèdre quelconque et $\Omega$ est le centre de sa sphère circonscrite. On définit le point $N$ par :

   $$\overrightarrow{\Omega N}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}+\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right)$$

   a. Soit $I$ le milieu de $[AB]$. Démontrer que $\overrightarrow{IN}=\dfrac{1}{2}\left(\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right)$.
   b. Démontrer que $\overrightarrow{IN}\cdot\overrightarrow{CD}=0$. Que peut-on en déduire pour le plan passant par $I$ et orthogonal à la droite $(CD)$ ?
   c. À chaque arête, on associe le plan qui passe par son milieu et qui est orthogonal à l'arête opposée, celle qui n'a aucun sommet en commun avec elle. Démontrer que ces six plans ont un point commun.
   d. Calculer les coordonnées de $N$ pour le tétraèdre de la question 3), puis vérifier par le calcul le résultat de la question 5) b).
