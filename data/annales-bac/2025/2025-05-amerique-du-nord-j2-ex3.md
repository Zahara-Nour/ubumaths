*Pour chacune des affirmations suivantes, indiquer si elle est vraie ou fausse. Chaque réponse doit être justifiée. Une réponse non justifiée ne rapporte aucun point.*

**Partie A**

$ABCDEFGH$ est un cube d'arête de longueur $1$.

Les points $I$, $J$, $K$, $L$ et $M$ sont les milieux respectifs des arêtes $[AB]$, $[BF]$, $[AE]$, $[CD]$ et $[DH]$.

```figure
fenetre: -0.4 ; 5.9 ; -0.1 ; 6.1
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [DC], [CB] et [CG] sont en tirets. I est le milieu de [AB], J celui de [BF], K celui de [AE], L celui de [CD] et M celui de [DH].
---
A = point(1.5, 0.6, etiquette="bas-gauche")
B = point(5, 0.9, etiquette="bas-droite")
C = point(4, 1.9, etiquette="droite")
D = point(0.5, 1.6, etiquette="gauche")
E = point(1.5, 4.1, etiquette="gauche")
F = point(5, 4.4, etiquette="droite")
G = point(4, 5.4, etiquette="haut")
H = point(0.5, 5.1, etiquette="haut")
I = point(3.25, 0.75, etiquette="bas")
J = point(5, 2.65, etiquette="droite")
K = point(1.5, 2.35, etiquette="gauche")
L = point(2.25, 1.75, etiquette="haut")
M = point(0.5, 3.35, etiquette="gauche")
s1 = segment(A, B)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(F, G)
s6 = segment(G, H)
s7 = segment(H, E)
s8 = segment(H, D)
s9 = segment(D, A)
s10 = segment(D, C, trait="tirets")
s11 = segment(C, G, trait="tirets")
s12 = segment(C, B, trait="tirets")
```

**Affirmation 1**

« $\overrightarrow{JH}=2\overrightarrow{BI}+\overrightarrow{DM}-\overrightarrow{CB}$ »

**Affirmation 2**

« Le triplet de vecteurs $\left(\overrightarrow{AB},\,\overrightarrow{AH},\,\overrightarrow{AG}\right)$ est une base de l'espace. »

**Affirmation 3**

« $\overrightarrow{IB}\cdot\overrightarrow{LM}=-\dfrac{1}{4}$. »

**Partie B**

Dans l'espace muni d'un repère orthonormé, on considère :

- le plan $\mathcal{P}$ d'équation cartésienne $2x-y+3z+6=0$ ;
- les points $A(2\,;\,0\,;\,-1)$ et $B(5\,;\,-3\,;\,7)$.

**Affirmation 4**

« Le plan $\mathcal{P}$ et la droite $(AB)$ sont parallèles. »

**Affirmation 5**

« Le plan $\mathcal{P}'$ parallèle à $\mathcal{P}$ passant par $B$ a pour équation cartésienne $-2x+y-3z+34=0$. »

**Affirmation 6**

« La distance du point $A$ au plan $\mathcal{P}$ est égale à $\dfrac{\sqrt{14}}{2}$. »

On note $(d)$ la droite de représentation paramétrique

$$\begin{cases}x=-12+2k\\
y=6\\
z=3-5k\end{cases}\quad\text{où }k\in\mathbb{R}$$

**Affirmation 7**

« Les droites $(AB)$ et $(d)$ ne sont pas coplanaires. »
