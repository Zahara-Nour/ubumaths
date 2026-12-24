On considère un cube $ABCDEFGH$ de côté 1.

```figure
fenetre: -0.4 ; 11.6 ; -0.1 ; 12.3
taille: grande
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [DA], [DC] et [DH] sont en tirets. K est au-dessus de E, sur la droite (AE). I est le milieu de [BD]. Le triangle BDG est tracé, ainsi que les segments [KB], [KD] et [IG]. La droite Δ passe par K, entre dans le cube par la face du dessus, passe par le point L de [IG] et ressort par l'arête [CG].
---
A = point(2.98, 1.51, etiquette="bas-gauche")
B = point(8.18, 0.82, etiquette="bas-droite")
C = point(10.98, 2.09, etiquette="droite")
D = point(5.78, 2.76, etiquette="gauche")
E = point(2.98, 7.24, etiquette="gauche")
F = point(8.18, 6.56, etiquette="haut-gauche")
G = point(10.98, 7.8, etiquette="haut")
H = point(5.78, 8.49, etiquette="haut-gauche")
I = point(6.98, 1.79, etiquette="bas-gauche")
K = point(2.98, 10.82, etiquette="haut-droite")
L = point(9.98, 6.3, etiquette="bas")
s1 = segment(A, B)
s2 = segment(B, C)
s3 = segment(C, G)
s4 = segment(G, H)
s5 = segment(H, E)
s6 = segment(E, F)
s7 = segment(F, G)
s8 = segment(B, F)
s9 = segment(A, point(2.98, 12.1, visible=faux))
s10 = segment(D, A, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
s13 = segment(B, D, trait="tirets")
s14 = segment(D, G, trait="tirets")
s15 = segment(I, G, trait="tirets")
s16 = segment(B, G)
s17 = segment(K, B)
P = point(4.05, 7.72, visible=faux)
s18 = segment(K, P)
s19 = segment(P, D, trait="tirets")
U = point(7.98, 7.6, visible=faux)
V = point(10.98, 5.65, visible=faux)
s20 = segment(point(1.22, 11.96, visible=faux), U)
s21 = segment(U, V, trait="tirets")
s22 = segment(V, point(11.4, 5.38, visible=faux))
texte(1.35, 11.2, "Δ")
```

Le point $I$ est le milieu du segment $[BD]$. On définit le point $L$ tel que $\overrightarrow{IL}\,=\dfrac{3}{4}\,\overrightarrow{IG}$.

On se place dans le repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$.

1.
   1. Préciser les coordonnées des points $D$, $B$, $I$ et $G$. Aucune justification n'est attendue.
   2. Montrer que le point $L$ a pour coordonnées $\left(\dfrac{7}{8}\,;\,\dfrac{7}{8}\,;\,\dfrac{3}{4}\right)$.
2. Vérifier qu'une équation cartésienne du plan $(BDG)$ est $x+y-z-1=0$.
3. On considère la droite $\Delta$ perpendiculaire au plan $(BDG)$ passant par $L$.
   1. Justifier qu'une représentation paramétrique de la droite $\Delta$ est :

      $$\begin{cases}x=\tfrac{7}{8}+t\\
      y=\tfrac{7}{8}+t\\
      z=\tfrac{3}{4}-t\end{cases}\quad\text{où }t\in\mathbb{R}.$$
   2. Montrer que les droites $\Delta$ et $(AE)$ sont sécantes au point $K$ de coordonnées $\left(0\,;\,0\,;\,\dfrac{13}{8}\right)$.
   3. Que représente le point $L$ pour le point $K$ ? Justifier la réponse.
4.
   1. Calculer la distance $KL$.
   2. On admet que le triangle $DBG$ est équilatéral. Montrer que son aire est égale à $\dfrac{\sqrt{3}}{2}$.
   3. En déduire le volume du tétraèdre $KDBG.$

   On rappelle que :

   - le volume d'une pyramide est donné par la formule $V=\dfrac{1}{3}\times\mathcal{B}\times h$ où $\mathcal{B}$ est l'aire d'une base et $h$ la longueur de la hauteur relative à cette base ;
   - un tétraèdre est une pyramide à base triangulaire.
5. On désigne par $a$ un réel appartenant à l'intervalle $]0\,;\,+\infty[$ et on note $K_a$ le point de coordonnées $(0\,;\,0\,;\,a)$.
   1. Exprimer le volume $V_a$ de la pyramide $ABCDK_a$ en fonction de $a$.
   2. On note $\Delta_a$ la droite de représentation paramétrique :

      $$\begin{cases}x=t'\\
      y=t'\\
      z=-t'+a\end{cases}\quad\text{où }t'\in\mathbb{R}.$$

      On appelle $L_a$ le point d'intersection de la droite $\Delta_a$ avec le plan $(BDG)$. Montrer que les coordonnées du point $L_a$ sont $\left(\dfrac{a+1}{3}\,;\,\dfrac{a+1}{3}\,;\,\dfrac{2a-1}{3}\right)$.
   3. Déterminer, s'il existe, un réel strictement positif $a$ tel que le tétraèdre $GBDK_a$ et la pyramide $ABCDK_a$ soient de même volume.
