On considère un cube $ABCDEFGH$ et l'espace est rapporté au repère orthonormal $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$.

Pour tout réel $m$ appartenant à l'intervalle $[0\,;\,1]$, on considère les points $K$ et $L$ de coordonnées :

$$K(m\,;\,0\,;\,0)\quad\text{et}\quad L(1-m\,;\,1\,;\,1).$$

```figure
fenetre: -0.2 ; 7.2 ; -0.2 ; 6.9
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. K est sur l'arête [AB], au tiers à partir de A environ. L est sur l'arête [HG], plus près de G. Les segments [EK] et [EL] sont en trait plein ; les segments [CK] et [CL] et les arêtes cachées [AD], [DC] et [DH] sont en tirets.
---
A = point(0.4, 1, etiquette="bas-gauche")
B = point(4.2, 0.5, etiquette="bas")
C = point(6.6, 1.4, etiquette="bas-droite")
D = point(2.8, 1.9, etiquette="haut-gauche")
E = point(0.4, 5.3, etiquette="haut-gauche")
F = point(4.2, 4.8, etiquette="bas-droite")
G = point(6.6, 5.7, etiquette="haut-droite")
H = point(2.8, 6.2, etiquette="haut")
K = point(1.6, 0.842, etiquette="bas-gauche")
L = point(5, 5.91, etiquette="haut")
s1 = segment(A, B)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(B, C)
s6 = segment(C, G)
s7 = segment(G, F)
s8 = segment(G, H)
s9 = segment(H, E)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
t1 = segment(E, L)
t2 = segment(E, K)
t3 = segment(L, C, trait="tirets")
t4 = segment(C, K, trait="tirets")
```

1. Donner les coordonnées des points $E$ et $C$ dans ce repère.
2. Dans cette question, $m=0$. Ainsi, le point $L(1\,;\,1\,;\,1)$ est confondu avec le point $G$, le point $K(0\,;\,0\,;\,0)$ est confondu avec le point $A$ et le plan $(LEK)$ est donc le plan $(GEA)$.
   1. Justifier que le vecteur $\overrightarrow{DB}\begin{pmatrix}1\\-1\\0\end{pmatrix}$ est normal au plan $(GEA)$.
   2. Déterminer une équation cartésienne du plan $(GEA)$.

On s'intéresse désormais à la nature de $CKEL$ en fonction du paramètre $m$.

3. Dans cette question, $m$ est un réel quelconque de l'intervalle $[0\,;\,1]$.
   1. Démontrer que $CKEL$ est un parallélogramme.
   2. Justifier que $\overrightarrow{KC}\,\cdot\,\overrightarrow{KE}\,=m(m-1)$.
   3. Démontrer que $CKEL$ est un rectangle si, et seulement si, $m=0$ ou $m=1$.
4. Dans cette question, $m=\dfrac{1}{2}$. Ainsi, $L$ a pour coordonnées $\left(\tfrac{1}{2}\,;\,1\,;\,1\right)$ et $K$ a pour coordonnées $\left(\tfrac{1}{2}\,;\,0\,;\,0\right)$.
   1. Démontrer que le parallélogramme $CKEL$ est alors un losange.
   2. À l'aide de la question **3. b)**, déterminer une valeur approchée au degré près de la mesure de l'angle $\widehat{CKE}$.
