*Pour chacune des quatre affirmations suivantes, indiquer si elle est vraie ou fausse, en justifiant la réponse. Une réponse non justifiée n'est pas prise en compte. Une absence de réponse n'est pas pénalisée.*

On considère un cube $ABCDEFGH$ d'arête $1$ et le point $I$ défini par $\overrightarrow{FI}\,=\dfrac{1}{3}\overrightarrow{FB}$.

On pourra se placer dans le repère orthonormé de l'espace $\left(A\,;\,\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE}\right)$.

```figure
fenetre: -0.4 ; 4.9 ; -0.4 ; 4.4
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [DA], [DC] et [DH] sont en tirets. Le point I est sur l'arête [FB], au tiers à partir de F.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(3, 0, etiquette="bas-droite")
C = point(4.5, 1, etiquette="droite")
D = point(1.5, 1, etiquette="haut-gauche")
E = point(0, 3, etiquette="haut-gauche")
F = point(3, 3, etiquette="haut-gauche")
G = point(4.5, 4, etiquette="haut")
H = point(1.5, 4, etiquette="haut")
I = point(3, 2, etiquette="droite")
s1 = segment(A, B)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(B, C)
s6 = segment(C, G)
s7 = segment(G, F)
s8 = segment(G, H)
s9 = segment(H, E)
s10 = segment(D, A, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
```

1. On considère le triangle $HAC$.

   **Affirmation 1 :** Le triangle $HAC$ est un triangle rectangle.
2. On considère les droites $(HF)$ et $(DI)$.

   **Affirmation 2 :** Les droites $(HF)$ et $(DI)$ sont sécantes.
3. On considère un réel $\alpha$ appartenant à l'intervalle $]0\,;\,\pi[$.

   On considère le vecteur $\vec{u}$ de coordonnées $\begin{pmatrix}\sin(\alpha)\\ \sin(\pi-\alpha)\\ \sin(-\alpha)\end{pmatrix}$.

   **Affirmation 3 :** Le vecteur $\vec{u}$ est un vecteur normal au plan $(FAC)$.
4. Le cube $ABCDEFGH$ possède 8 sommets. On s'intéresse au nombre $N$ de segments que l'on peut construire en reliant 2 sommets distincts quelconques du cube.

   **Affirmation 4 :** $N=\dfrac{8^2}{2}$.
