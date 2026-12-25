Un triangle découpé dans du carton tient en équilibre sur la pointe d'un crayon si on la place en son **centre de gravité**. Dans un triangle ~ABC~, on cherche un point ~G~ tel que :

$$\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$$

```figure
fenetre: -1.2 ; 8.8 ; -1 ; 6.4
taille: moyenne
description: Un triangle ABC et ses trois médianes. A' est le milieu du côté BC.
---
A = point(2, 5.4, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(7.6, 1, etiquette="droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
I = point(3.8, 0.5, etiquette="aucune")
J = point(4.8, 3.2, etiquette="aucune")
K = point(1, 2.7, etiquette="aucune")
segment(A, I, couleur="orange", epaisseur=2)
segment(B, J, couleur="orange", epaisseur=2)
segment(C, K, couleur="orange", epaisseur=2)
texte(3.9, -0.1, "A'")
marque_segment(B, I)
marque_segment(I, C)
marque_segment(C, J, traits=2)
marque_segment(J, A, traits=2)
marque_segment(A, K, traits=3)
marque_segment(K, B, traits=3)
```

1. Le point ~G~.
   a. À l'aide de la relation de Chasles, montrer que cette égalité équivaut à $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$.
   b. En déduire qu'il existe un point ~G~ et un seul qui convient.
2. Les médianes. Soit $A'$ le milieu de $[BC]$.
   a. Montrer que $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AA'}$.
   b. En déduire que $\overrightarrow{AG}=\dfrac{2}{3}\overrightarrow{AA'}$. Où se trouve le point ~G~ ?
   c. Montrer que les trois médianes du triangle se coupent en ~G~.
3. La somme des carrés des distances. Soit ~M~ un point quelconque du plan.
   a. En écrivant $\overrightarrow{MA}=\overrightarrow{MG}+\overrightarrow{GA}$, montrer que $MA^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GA}+GA^2$.
   b. Écrire de même ~MB^2~ et ~MC^2~. En déduire que :

      $$\begin{align*} &MA^2+MB^2+MC^2 \\ &= 3MG^2+GA^2+GB^2+GC^2 \end{align*}$$

   c. Pour quel point ~M~ la somme ~MA^2+MB^2+MC^2~ est-elle la plus petite possible ?
4. Le minimum en fonction des côtés.
   a. En écrivant $\overrightarrow{AB}=\overrightarrow{GB}-\overrightarrow{GA}$, montrer que $AB^2=GA^2+GB^2-2\,\overrightarrow{GA}\cdot\overrightarrow{GB}$. Écrire de même ~BC^2~ et ~CA^2~.
   b. On pose $s=\overrightarrow{GA}\cdot\overrightarrow{GB}+\overrightarrow{GB}\cdot\overrightarrow{GC}+\overrightarrow{GC}\cdot\overrightarrow{GA}$. En développant $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2$, montrer que ~2s=-(GA^2+GB^2+GC^2)~.
   c. En déduire que :

      $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

5. Trois villages sont placés en $A(0\,;0)$, $B(6\,;0)$ et $C(0\,;9)$ dans un repère orthonormé d'unité ~1~ km. On veut installer un relais ~M~ de sorte que ~MA^2+MB^2+MC^2~ soit le plus petit possible.
   a. Où faut-il placer le relais ? Que vaut alors cette somme ?
   b. Déterminer l'ensemble des points ~M~ tels que ~MA^2+MB^2+MC^2=90~.
   c. Même question en remplaçant ~90~ par ~78~, puis par ~60~.
