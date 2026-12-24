**Partie A**

Soit $f$ une fonction définie et dérivable sur l'intervalle $[0\,;\,+\infty[$ dont on donne ci-dessous une partie de la courbe représentative $\mathcal{C}_f$ dans un repère orthogonal. On note $f'$ sa fonction dérivée.

On précise que :

- la courbe $\mathcal{C}_f$ admet une tangente parallèle à l'axe des abscisses au point $C$ d'abscisse $1\;;$
- la tangente $T_A$ à la courbe $\mathcal{C}_f$ au point $A\left(\dfrac{1}{2}\,;\,0\right)$ passe par le point $B\left(1\,;\,\mathrm{e}^2\right)$.

```figure
fenetre: -0.4 ; 4.7 ; -1.7 ; 4.35
grille: 1 ; 0.5
axes: oui
graduations: non
taille: grande
description: La courbe de f monte très vite, coupe l'axe des abscisses en A(1/2 ; 0), atteint son maximum au point C d'abscisse 1 et d'ordonnée un peu moins de 3, puis redescend et se rapproche de l'axe des abscisses. La droite T_A touche la courbe en A et passe par le point B d'abscisse 1 et d'ordonnée comprise entre 7 et 8.
---
p0 = point(0.32, -1.906, visible=faux)
p1 = point(0.36, -1.369, visible=faux)
p2 = point(0.4, -0.903, visible=faux)
p3 = point(0.44, -0.5, visible=faux)
p4 = point(0.48, -0.154, visible=faux)
p5 = point(0.52, 0.142, visible=faux)
p6 = point(0.56, 0.393, visible=faux)
p7 = point(0.6, 0.605, visible=faux)
p8 = point(0.64, 0.782, visible=faux)
p9 = point(0.68, 0.928, visible=faux)
p10 = point(0.72, 1.047, visible=faux)
p11 = point(0.76, 1.142, visible=faux)
p12 = point(0.8, 1.217, visible=faux)
p13 = point(0.84, 1.273, visible=faux)
p14 = point(0.88, 1.313, visible=faux)
p15 = point(0.92, 1.34, visible=faux)
p16 = point(0.96, 1.355, visible=faux)
p17 = point(1.0, 1.359, visible=faux)
p18 = point(1.08, 1.343, visible=faux)
p19 = point(1.16, 1.303, visible=faux)
p20 = point(1.24, 1.245, visible=faux)
p21 = point(1.32, 1.175, visible=faux)
p22 = point(1.4, 1.099, visible=faux)
p23 = point(1.48, 1.02, visible=faux)
p24 = point(1.56, 0.94, visible=faux)
p25 = point(1.64, 0.862, visible=faux)
p26 = point(1.72, 0.786, visible=faux)
p27 = point(1.8, 0.713, visible=faux)
p28 = point(1.88, 0.645, visible=faux)
p29 = point(1.96, 0.582, visible=faux)
p30 = point(2.04, 0.523, visible=faux)
p31 = point(2.12, 0.469, visible=faux)
p32 = point(2.2, 0.419, visible=faux)
p33 = point(2.4, 0.314, visible=faux)
p34 = point(2.63, 0.222, visible=faux)
p35 = point(2.86, 0.155, visible=faux)
p36 = point(3.09, 0.108, visible=faux)
p37 = point(3.32, 0.074, visible=faux)
p38 = point(3.55, 0.051, visible=faux)
p39 = point(3.78, 0.034, visible=faux)
p40 = point(4.01, 0.023, visible=faux)
p41 = point(4.24, 0.016, visible=faux)
p42 = point(4.47, 0.01, visible=faux)
p43 = point(4.7, 0.007, visible=faux)
ps0 = segment(p0, p1, couleur="rouge")
ps1 = segment(p1, p2, couleur="rouge")
ps2 = segment(p2, p3, couleur="rouge")
ps3 = segment(p3, p4, couleur="rouge")
ps4 = segment(p4, p5, couleur="rouge")
ps5 = segment(p5, p6, couleur="rouge")
ps6 = segment(p6, p7, couleur="rouge")
ps7 = segment(p7, p8, couleur="rouge")
ps8 = segment(p8, p9, couleur="rouge")
ps9 = segment(p9, p10, couleur="rouge")
ps10 = segment(p10, p11, couleur="rouge")
ps11 = segment(p11, p12, couleur="rouge")
ps12 = segment(p12, p13, couleur="rouge")
ps13 = segment(p13, p14, couleur="rouge")
ps14 = segment(p14, p15, couleur="rouge")
ps15 = segment(p15, p16, couleur="rouge")
ps16 = segment(p16, p17, couleur="rouge")
ps17 = segment(p17, p18, couleur="rouge")
ps18 = segment(p18, p19, couleur="rouge")
ps19 = segment(p19, p20, couleur="rouge")
ps20 = segment(p20, p21, couleur="rouge")
ps21 = segment(p21, p22, couleur="rouge")
ps22 = segment(p22, p23, couleur="rouge")
ps23 = segment(p23, p24, couleur="rouge")
ps24 = segment(p24, p25, couleur="rouge")
ps25 = segment(p25, p26, couleur="rouge")
ps26 = segment(p26, p27, couleur="rouge")
ps27 = segment(p27, p28, couleur="rouge")
ps28 = segment(p28, p29, couleur="rouge")
ps29 = segment(p29, p30, couleur="rouge")
ps30 = segment(p30, p31, couleur="rouge")
ps31 = segment(p31, p32, couleur="rouge")
ps32 = segment(p32, p33, couleur="rouge")
ps33 = segment(p33, p34, couleur="rouge")
ps34 = segment(p34, p35, couleur="rouge")
ps35 = segment(p35, p36, couleur="rouge")
ps36 = segment(p36, p37, couleur="rouge")
ps37 = segment(p37, p38, couleur="rouge")
ps38 = segment(p38, p39, couleur="rouge")
ps39 = segment(p39, p40, couleur="rouge")
ps40 = segment(p40, p41, couleur="rouge")
ps41 = segment(p41, p42, couleur="rouge")
ps42 = segment(p42, p43, couleur="rouge")
t = segment(point(0.27, -1.7, visible=faux), point(1.089, 4.35, visible=faux), couleur="bleu")
A = point(0.5, 0, etiquette="haut-gauche")
B = point(1, 3.695, etiquette="gauche")
C = point(1, 1.359, etiquette="haut-droite")
texte(1.05, -0.22, "1")
texte(-0.17, 0.5, "1")
texte(1.25, 4.1, "T", couleur="bleu")
texte(1.36, 4.02, "A", couleur="bleu")
texte(3.1, 0.38, "𝒞", couleur="rouge")
texte(3.24, 0.3, "f", couleur="rouge")
```

1. À l'aide du graphique ci-dessus :
   1. Donner $f'(1)$.
   2. Donner la solution de l'équation $f(x)=0$ sur l'intervalle $[0\,;\,3]$.
2. Déterminer $f'\left(\dfrac{1}{2}\right)$.
3. Parmi les trois courbes $\mathcal{C}_1$, $\mathcal{C}_2$ et $\mathcal{C}_3$ ci-dessous, deux représentent des primitives de la fonction $f$. Indiquer lesquelles et justifier.

   ```figure
   fenetre: -0.4 ; 4.5 ; -1.35 ; 2.95
   grille: 1 ; 0.55
   axes: oui
   graduations: non
   taille: grande
   description: Trois courbes de même allure : chacune descend, atteint un minimum, puis remonte et se rapproche d'une horizontale. C1 a son minimum pour x = 0,5, à une ordonnée proche de 0. C2 a son minimum pour x = 0,5, à une ordonnée proche de −2. C3, en tirets, a son minimum pour x = 0,9 environ, à une ordonnée proche de −2 ; à droite, elle rejoint C2.
   ---
   p0 = point(0.0, 2.045, visible=faux)
   p1 = point(0.062, 1.436, visible=faux)
   p2 = point(0.125, 0.97, visible=faux)
   p3 = point(0.188, 0.621, visible=faux)
   p4 = point(0.25, 0.37, visible=faux)
   p5 = point(0.312, 0.197, visible=faux)
   p6 = point(0.375, 0.088, visible=faux)
   p7 = point(0.438, 0.03, visible=faux)
   p8 = point(0.5, 0.013, visible=faux)
   p9 = point(0.62, 0.063, visible=faux)
   p10 = point(0.728, 0.17, visible=faux)
   p11 = point(0.836, 0.31, visible=faux)
   p12 = point(0.944, 0.466, visible=faux)
   p13 = point(1.052, 0.628, visible=faux)
   p14 = point(1.16, 0.786, visible=faux)
   p15 = point(1.268, 0.936, visible=faux)
   p16 = point(1.376, 1.075, visible=faux)
   p17 = point(1.484, 1.202, visible=faux)
   p18 = point(1.592, 1.317, visible=faux)
   p19 = point(1.7, 1.418, visible=faux)
   p20 = point(1.95, 1.609, visible=faux)
   p21 = point(2.205, 1.749, visible=faux)
   p22 = point(2.46, 1.847, visible=faux)
   p23 = point(2.715, 1.914, visible=faux)
   p24 = point(2.97, 1.959, visible=faux)
   p25 = point(3.225, 1.989, visible=faux)
   p26 = point(3.48, 2.009, visible=faux)
   p27 = point(3.735, 2.022, visible=faux)
   p28 = point(3.99, 2.03, visible=faux)
   p29 = point(4.245, 2.035, visible=faux)
   p30 = point(4.5, 2.039, visible=faux)
   ps0 = segment(p0, p1, couleur="rouge")
   ps1 = segment(p1, p2, couleur="rouge")
   ps2 = segment(p2, p3, couleur="rouge")
   ps3 = segment(p3, p4, couleur="rouge")
   ps4 = segment(p4, p5, couleur="rouge")
   ps5 = segment(p5, p6, couleur="rouge")
   ps6 = segment(p6, p7, couleur="rouge")
   ps7 = segment(p7, p8, couleur="rouge")
   ps8 = segment(p8, p9, couleur="rouge")
   ps9 = segment(p9, p10, couleur="rouge")
   ps10 = segment(p10, p11, couleur="rouge")
   ps11 = segment(p11, p12, couleur="rouge")
   ps12 = segment(p12, p13, couleur="rouge")
   ps13 = segment(p13, p14, couleur="rouge")
   ps14 = segment(p14, p15, couleur="rouge")
   ps15 = segment(p15, p16, couleur="rouge")
   ps16 = segment(p16, p17, couleur="rouge")
   ps17 = segment(p17, p18, couleur="rouge")
   ps18 = segment(p18, p19, couleur="rouge")
   ps19 = segment(p19, p20, couleur="rouge")
   ps20 = segment(p20, p21, couleur="rouge")
   ps21 = segment(p21, p22, couleur="rouge")
   ps22 = segment(p22, p23, couleur="rouge")
   ps23 = segment(p23, p24, couleur="rouge")
   ps24 = segment(p24, p25, couleur="rouge")
   ps25 = segment(p25, p26, couleur="rouge")
   ps26 = segment(p26, p27, couleur="rouge")
   ps27 = segment(p27, p28, couleur="rouge")
   ps28 = segment(p28, p29, couleur="rouge")
   ps29 = segment(p29, p30, couleur="rouge")
   q0 = point(0.0, 0.945, visible=faux)
   q1 = point(0.062, 0.336, visible=faux)
   q2 = point(0.125, -0.13, visible=faux)
   q3 = point(0.188, -0.479, visible=faux)
   q4 = point(0.25, -0.73, visible=faux)
   q5 = point(0.312, -0.903, visible=faux)
   q6 = point(0.375, -1.012, visible=faux)
   q7 = point(0.438, -1.07, visible=faux)
   q8 = point(0.5, -1.087, visible=faux)
   q9 = point(0.62, -1.037, visible=faux)
   q10 = point(0.728, -0.93, visible=faux)
   q11 = point(0.836, -0.79, visible=faux)
   q12 = point(0.944, -0.634, visible=faux)
   q13 = point(1.052, -0.472, visible=faux)
   q14 = point(1.16, -0.314, visible=faux)
   q15 = point(1.268, -0.164, visible=faux)
   q16 = point(1.376, -0.025, visible=faux)
   q17 = point(1.484, 0.102, visible=faux)
   q18 = point(1.592, 0.217, visible=faux)
   q19 = point(1.7, 0.318, visible=faux)
   q20 = point(1.95, 0.509, visible=faux)
   q21 = point(2.205, 0.649, visible=faux)
   q22 = point(2.46, 0.747, visible=faux)
   q23 = point(2.715, 0.814, visible=faux)
   q24 = point(2.97, 0.859, visible=faux)
   q25 = point(3.225, 0.889, visible=faux)
   q26 = point(3.48, 0.909, visible=faux)
   q27 = point(3.735, 0.922, visible=faux)
   q28 = point(3.99, 0.93, visible=faux)
   q29 = point(4.245, 0.935, visible=faux)
   q30 = point(4.5, 0.939, visible=faux)
   qs0 = segment(q0, q1, couleur="vert")
   qs1 = segment(q1, q2, couleur="vert")
   qs2 = segment(q2, q3, couleur="vert")
   qs3 = segment(q3, q4, couleur="vert")
   qs4 = segment(q4, q5, couleur="vert")
   qs5 = segment(q5, q6, couleur="vert")
   qs6 = segment(q6, q7, couleur="vert")
   qs7 = segment(q7, q8, couleur="vert")
   qs8 = segment(q8, q9, couleur="vert")
   qs9 = segment(q9, q10, couleur="vert")
   qs10 = segment(q10, q11, couleur="vert")
   qs11 = segment(q11, q12, couleur="vert")
   qs12 = segment(q12, q13, couleur="vert")
   qs13 = segment(q13, q14, couleur="vert")
   qs14 = segment(q14, q15, couleur="vert")
   qs15 = segment(q15, q16, couleur="vert")
   qs16 = segment(q16, q17, couleur="vert")
   qs17 = segment(q17, q18, couleur="vert")
   qs18 = segment(q18, q19, couleur="vert")
   qs19 = segment(q19, q20, couleur="vert")
   qs20 = segment(q20, q21, couleur="vert")
   qs21 = segment(q21, q22, couleur="vert")
   qs22 = segment(q22, q23, couleur="vert")
   qs23 = segment(q23, q24, couleur="vert")
   qs24 = segment(q24, q25, couleur="vert")
   qs25 = segment(q25, q26, couleur="vert")
   qs26 = segment(q26, q27, couleur="vert")
   qs27 = segment(q27, q28, couleur="vert")
   qs28 = segment(q28, q29, couleur="vert")
   qs29 = segment(q29, q30, couleur="vert")
   r0 = segment(point(0.262, 2.954, visible=faux), point(0.269, 2.818, visible=faux), couleur="bleu")
   r1 = segment(point(0.275, 2.723, visible=faux), point(0.282, 2.593, visible=faux), couleur="bleu")
   r2 = segment(point(0.287, 2.503, visible=faux), point(0.295, 2.37, visible=faux), couleur="bleu")
   r3 = segment(point(0.301, 2.275, visible=faux), point(0.31, 2.14, visible=faux), couleur="bleu")
   r4 = segment(point(0.316, 2.05, visible=faux), point(0.325, 1.915, visible=faux), couleur="bleu")
   r5 = segment(point(0.331, 1.822, visible=faux), point(0.34, 1.687, visible=faux), couleur="bleu")
   r6 = segment(point(0.347, 1.592, visible=faux), point(0.357, 1.458, visible=faux), couleur="bleu")
   r7 = segment(point(0.365, 1.363, visible=faux), point(0.375, 1.231, visible=faux), couleur="bleu")
   r8 = segment(point(0.383, 1.136, visible=faux), point(0.395, 1.001, visible=faux), couleur="bleu")
   r9 = segment(point(0.403, 0.907, visible=faux), point(0.416, 0.778, visible=faux), couleur="bleu")
   r10 = segment(point(0.425, 0.686, visible=faux), point(0.438, 0.552, visible=faux), couleur="bleu")
   r11 = segment(point(0.448, 0.459, visible=faux), point(0.463, 0.329, visible=faux), couleur="bleu")
   r12 = segment(point(0.474, 0.237, visible=faux), point(0.491, 0.104, visible=faux), couleur="bleu")
   r13 = segment(point(0.504, 0.015, visible=faux), point(0.523, -0.115, visible=faux), couleur="bleu")
   r14 = segment(point(0.537, -0.205, visible=faux), point(0.559, -0.334, visible=faux), couleur="bleu")
   r15 = segment(point(0.576, -0.423, visible=faux), point(0.604, -0.552, visible=faux), couleur="bleu")
   r16 = segment(point(0.625, -0.641, visible=faux), point(0.661, -0.767, visible=faux), couleur="bleu")
   r17 = segment(point(0.692, -0.853, visible=faux), point(0.747, -0.97, visible=faux), couleur="bleu")
   r18 = segment(point(0.802, -1.042, visible=faux), point(0.919, -1.085, visible=faux), couleur="bleu")
   r19 = segment(point(1.002, -1.05, visible=faux), point(1.098, -0.964, visible=faux), couleur="bleu")
   r20 = segment(point(1.157, -0.895, visible=faux), point(1.236, -0.79, visible=faux), couleur="bleu")
   r21 = segment(point(1.288, -0.716, visible=faux), point(1.361, -0.609, visible=faux), couleur="bleu")
   r22 = segment(point(1.411, -0.534, visible=faux), point(1.484, -0.426, visible=faux), couleur="bleu")
   r23 = segment(point(1.534, -0.351, visible=faux), point(1.61, -0.244, visible=faux), couleur="bleu")
   r24 = segment(point(1.663, -0.171, visible=faux), point(1.742, -0.067, visible=faux), couleur="bleu")
   r25 = segment(point(1.799, 0.003, visible=faux), point(1.884, 0.102, visible=faux), couleur="bleu")
   r26 = segment(point(1.945, 0.168, visible=faux), point(2.037, 0.261, visible=faux), couleur="bleu")
   r27 = segment(point(2.104, 0.322, visible=faux), point(2.204, 0.405, visible=faux), couleur="bleu")
   r28 = segment(point(2.277, 0.459, visible=faux), point(2.385, 0.531, visible=faux), couleur="bleu")
   r29 = segment(point(2.463, 0.577, visible=faux), point(2.579, 0.637, visible=faux), couleur="bleu")
   r30 = segment(point(2.662, 0.674, visible=faux), point(2.783, 0.721, visible=faux), couleur="bleu")
   r31 = segment(point(2.869, 0.749, visible=faux), point(2.994, 0.785, visible=faux), couleur="bleu")
   r32 = segment(point(3.082, 0.806, visible=faux), point(3.21, 0.833, visible=faux), couleur="bleu")
   r33 = segment(point(3.299, 0.848, visible=faux), point(3.428, 0.867, visible=faux), couleur="bleu")
   r34 = segment(point(3.517, 0.878, visible=faux), point(3.647, 0.891, visible=faux), couleur="bleu")
   r35 = segment(point(3.737, 0.898, visible=faux), point(3.867, 0.908, visible=faux), couleur="bleu")
   r36 = segment(point(3.957, 0.913, visible=faux), point(4.087, 0.92, visible=faux), couleur="bleu")
   r37 = segment(point(4.177, 0.923, visible=faux), point(4.308, 0.928, visible=faux), couleur="bleu")
   texte(1.12, -0.2, "1")
   texte(-0.17, 0.55, "1")
   texte(2.08, 2.04, "𝒞", couleur="rouge")
   texte(2.22, 1.97, "1", couleur="rouge")
   texte(2.08, 0.94, "𝒞", couleur="vert")
   texte(2.22, 0.87, "2", couleur="vert")
   texte(2.42, 0.18, "𝒞", couleur="bleu")
   texte(2.56, 0.11, "3", couleur="bleu")
   ```

**Partie B**

Un industriel doit créer un logo représentant la forme ci-dessous (Fig. 1). La dimension de $0{,}3~\text{cm}$ indiquée sur la figure est une contrainte imposée par le client.

```figure
fenetre: 0.1 ; 5 ; -3.3 ; 2.9
taille: moyenne
description: Fig. 1. Contour d'un logo, symétrique par rapport à un axe horizontal. La forme est haute et arrondie à gauche, puis s'amincit vers la droite, où elle se termine par un petit côté vertical de 0,3 cm.
---
c = polygone(point(0.5, 0.0, visible=faux), point(0.53, 0.418, visible=faux), point(0.56, 0.786, visible=faux), point(0.6, 1.21, visible=faux), point(0.64, 1.564, visible=faux), point(0.68, 1.856, visible=faux), point(0.73, 2.146, visible=faux), point(0.78, 2.364, visible=faux), point(0.84, 2.546, visible=faux), point(0.9, 2.656, visible=faux), point(0.95, 2.704, visible=faux), point(1, 2.718, visible=faux), point(1.05, 2.706, visible=faux), point(1.1, 2.671, visible=faux), point(1.17, 2.593, visible=faux), point(1.25, 2.473, visible=faux), point(1.35, 2.295, visible=faux), point(1.45, 2.1, visible=faux), point(1.55, 1.9, visible=faux), point(1.65, 1.704, visible=faux), point(1.75, 1.516, visible=faux), point(1.85, 1.341, visible=faux), point(1.95, 1.179, visible=faux), point(2.05, 1.032, visible=faux), point(2.15, 0.899, visible=faux), point(2.25, 0.781, visible=faux), point(2.35, 0.676, visible=faux), point(2.5, 0.541, visible=faux), point(2.65, 0.431, visible=faux), point(2.8, 0.342, visible=faux), point(2.95, 0.27, visible=faux), point(3.1, 0.212, visible=faux), point(3.2, 0.18, visible=faux), point(3.312, 0.15, visible=faux), point(3.312, -0.15, visible=faux), point(3.2, -0.18, visible=faux), point(3.1, -0.212, visible=faux), point(2.95, -0.27, visible=faux), point(2.8, -0.342, visible=faux), point(2.65, -0.431, visible=faux), point(2.5, -0.541, visible=faux), point(2.35, -0.676, visible=faux), point(2.25, -0.781, visible=faux), point(2.15, -0.899, visible=faux), point(2.05, -1.032, visible=faux), point(1.95, -1.179, visible=faux), point(1.85, -1.341, visible=faux), point(1.75, -1.516, visible=faux), point(1.65, -1.704, visible=faux), point(1.55, -1.9, visible=faux), point(1.45, -2.1, visible=faux), point(1.35, -2.295, visible=faux), point(1.25, -2.473, visible=faux), point(1.17, -2.593, visible=faux), point(1.1, -2.671, visible=faux), point(1.05, -2.706, visible=faux), point(1, -2.718, visible=faux), point(0.95, -2.704, visible=faux), point(0.9, -2.656, visible=faux), point(0.84, -2.546, visible=faux), point(0.78, -2.364, visible=faux), point(0.73, -2.146, visible=faux), point(0.68, -1.856, visible=faux), point(0.64, -1.564, visible=faux), point(0.6, -1.21, visible=faux), point(0.56, -0.786, visible=faux), point(0.53, -0.418, visible=faux), couleur="noir", epaisseur=2)
h = vecteur(point(3.52, 0, visible=faux), point(3.52, 0.17, visible=faux), couleur="noir", epaisseur=1)
b = vecteur(point(3.52, 0, visible=faux), point(3.52, -0.17, visible=faux), couleur="noir", epaisseur=1)
texte(4.2, 0, "0,3 cm")
texte(2.3, -2.95, "Fig. 1")
```

L'industriel choisit de modéliser le contour de ce logo à l'aide d'une portion de la courbe de la fonction $f$ vue en **partie A**, et de l'image de cette portion par la symétrie par rapport à l'axe des abscisses, sur un intervalle $[0{,}5\,;\,\alpha]$.

Le nombre $\alpha$ est un réel supérieur à $1$ que l'on déterminera dans cette partie.

L'ensemble est représenté graphiquement dans un repère orthonormé (Fig. 2) d'unité $1~\text{cm}$.

```figure
fenetre: -0.7 ; 3.9 ; -3.7 ; 3.2
taille: grande
axes: oui
grille: 1 ; 1
graduations: non
description: Fig. 2. Dans un repère orthonormé, la courbe de f, en trait plein, part de l'axe des abscisses au point d'abscisse 0,5, monte jusqu'à un maximum d'environ 2,7 pour x = 1, puis redescend et se rapproche de l'axe jusqu'à l'abscisse alpha, un peu plus grande que 3. Son image par la symétrie par rapport à l'axe des abscisses est en tirets. La surface entre les deux courbes est grisée.
---
g = polygone(point(0.5, 0.0, visible=faux), point(0.53, 0.418, visible=faux), point(0.56, 0.786, visible=faux), point(0.6, 1.21, visible=faux), point(0.64, 1.564, visible=faux), point(0.68, 1.856, visible=faux), point(0.73, 2.146, visible=faux), point(0.78, 2.364, visible=faux), point(0.84, 2.546, visible=faux), point(0.9, 2.656, visible=faux), point(0.95, 2.704, visible=faux), point(1, 2.718, visible=faux), point(1.05, 2.706, visible=faux), point(1.1, 2.671, visible=faux), point(1.17, 2.593, visible=faux), point(1.25, 2.473, visible=faux), point(1.35, 2.295, visible=faux), point(1.45, 2.1, visible=faux), point(1.55, 1.9, visible=faux), point(1.65, 1.704, visible=faux), point(1.75, 1.516, visible=faux), point(1.85, 1.341, visible=faux), point(1.95, 1.179, visible=faux), point(2.05, 1.032, visible=faux), point(2.15, 0.899, visible=faux), point(2.25, 0.781, visible=faux), point(2.35, 0.676, visible=faux), point(2.5, 0.541, visible=faux), point(2.65, 0.431, visible=faux), point(2.8, 0.342, visible=faux), point(2.95, 0.27, visible=faux), point(3.1, 0.212, visible=faux), point(3.2, 0.18, visible=faux), point(3.312, 0.15, visible=faux), point(3.312, -0.15, visible=faux), point(3.2, -0.18, visible=faux), point(3.1, -0.212, visible=faux), point(2.95, -0.27, visible=faux), point(2.8, -0.342, visible=faux), point(2.65, -0.431, visible=faux), point(2.5, -0.541, visible=faux), point(2.35, -0.676, visible=faux), point(2.25, -0.781, visible=faux), point(2.15, -0.899, visible=faux), point(2.05, -1.032, visible=faux), point(1.95, -1.179, visible=faux), point(1.85, -1.341, visible=faux), point(1.75, -1.516, visible=faux), point(1.65, -1.704, visible=faux), point(1.55, -1.9, visible=faux), point(1.45, -2.1, visible=faux), point(1.35, -2.295, visible=faux), point(1.25, -2.473, visible=faux), point(1.17, -2.593, visible=faux), point(1.1, -2.671, visible=faux), point(1.05, -2.706, visible=faux), point(1, -2.718, visible=faux), point(0.95, -2.704, visible=faux), point(0.9, -2.656, visible=faux), point(0.84, -2.546, visible=faux), point(0.78, -2.364, visible=faux), point(0.73, -2.146, visible=faux), point(0.68, -1.856, visible=faux), point(0.64, -1.564, visible=faux), point(0.6, -1.21, visible=faux), point(0.56, -0.786, visible=faux), point(0.53, -0.418, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.3, epaisseur=0)
u0 = segment(point(0.5, 0.0, visible=faux), point(0.53, 0.418, visible=faux), couleur="rouge")
u1 = segment(point(0.53, 0.418, visible=faux), point(0.56, 0.786, visible=faux), couleur="rouge")
u2 = segment(point(0.56, 0.786, visible=faux), point(0.6, 1.21, visible=faux), couleur="rouge")
u3 = segment(point(0.6, 1.21, visible=faux), point(0.64, 1.564, visible=faux), couleur="rouge")
u4 = segment(point(0.64, 1.564, visible=faux), point(0.68, 1.856, visible=faux), couleur="rouge")
u5 = segment(point(0.68, 1.856, visible=faux), point(0.73, 2.146, visible=faux), couleur="rouge")
u6 = segment(point(0.73, 2.146, visible=faux), point(0.78, 2.364, visible=faux), couleur="rouge")
u7 = segment(point(0.78, 2.364, visible=faux), point(0.84, 2.546, visible=faux), couleur="rouge")
u8 = segment(point(0.84, 2.546, visible=faux), point(0.9, 2.656, visible=faux), couleur="rouge")
u9 = segment(point(0.9, 2.656, visible=faux), point(0.95, 2.704, visible=faux), couleur="rouge")
u10 = segment(point(0.95, 2.704, visible=faux), point(1, 2.718, visible=faux), couleur="rouge")
u11 = segment(point(1, 2.718, visible=faux), point(1.05, 2.706, visible=faux), couleur="rouge")
u12 = segment(point(1.05, 2.706, visible=faux), point(1.1, 2.671, visible=faux), couleur="rouge")
u13 = segment(point(1.1, 2.671, visible=faux), point(1.17, 2.593, visible=faux), couleur="rouge")
u14 = segment(point(1.17, 2.593, visible=faux), point(1.25, 2.473, visible=faux), couleur="rouge")
u15 = segment(point(1.25, 2.473, visible=faux), point(1.35, 2.295, visible=faux), couleur="rouge")
u16 = segment(point(1.35, 2.295, visible=faux), point(1.45, 2.1, visible=faux), couleur="rouge")
u17 = segment(point(1.45, 2.1, visible=faux), point(1.55, 1.9, visible=faux), couleur="rouge")
u18 = segment(point(1.55, 1.9, visible=faux), point(1.65, 1.704, visible=faux), couleur="rouge")
u19 = segment(point(1.65, 1.704, visible=faux), point(1.75, 1.516, visible=faux), couleur="rouge")
u20 = segment(point(1.75, 1.516, visible=faux), point(1.85, 1.341, visible=faux), couleur="rouge")
u21 = segment(point(1.85, 1.341, visible=faux), point(1.95, 1.179, visible=faux), couleur="rouge")
u22 = segment(point(1.95, 1.179, visible=faux), point(2.05, 1.032, visible=faux), couleur="rouge")
u23 = segment(point(2.05, 1.032, visible=faux), point(2.15, 0.899, visible=faux), couleur="rouge")
u24 = segment(point(2.15, 0.899, visible=faux), point(2.25, 0.781, visible=faux), couleur="rouge")
u25 = segment(point(2.25, 0.781, visible=faux), point(2.35, 0.676, visible=faux), couleur="rouge")
u26 = segment(point(2.35, 0.676, visible=faux), point(2.5, 0.541, visible=faux), couleur="rouge")
u27 = segment(point(2.5, 0.541, visible=faux), point(2.65, 0.431, visible=faux), couleur="rouge")
u28 = segment(point(2.65, 0.431, visible=faux), point(2.8, 0.342, visible=faux), couleur="rouge")
u29 = segment(point(2.8, 0.342, visible=faux), point(2.95, 0.27, visible=faux), couleur="rouge")
u30 = segment(point(2.95, 0.27, visible=faux), point(3.1, 0.212, visible=faux), couleur="rouge")
u31 = segment(point(3.1, 0.212, visible=faux), point(3.2, 0.18, visible=faux), couleur="rouge")
u32 = segment(point(3.2, 0.18, visible=faux), point(3.312, 0.15, visible=faux), couleur="rouge")
d0 = segment(point(0.5, 0.0, visible=faux), point(0.508, -0.116, visible=faux), couleur="rouge")
d1 = segment(point(0.514, -0.202, visible=faux), point(0.522, -0.318, visible=faux), couleur="rouge")
d2 = segment(point(0.529, -0.399, visible=faux), point(0.537, -0.514, visible=faux), couleur="rouge")
d3 = segment(point(0.544, -0.596, visible=faux), point(0.553, -0.71, visible=faux), couleur="rouge")
d4 = segment(point(0.56, -0.792, visible=faux), point(0.57, -0.903, visible=faux), couleur="rouge")
d5 = segment(point(0.578, -0.984, visible=faux), point(0.589, -1.096, visible=faux), couleur="rouge")
d6 = segment(point(0.597, -1.176, visible=faux), point(0.608, -1.288, visible=faux), couleur="rouge")
d7 = segment(point(0.617, -1.37, visible=faux), point(0.63, -1.48, visible=faux), couleur="rouge")
d8 = segment(point(0.64, -1.561, visible=faux), point(0.654, -1.67, visible=faux), couleur="rouge")
d9 = segment(point(0.665, -1.753, visible=faux), point(0.681, -1.862, visible=faux), couleur="rouge")
d10 = segment(point(0.694, -1.942, visible=faux), point(0.712, -2.052, visible=faux), couleur="rouge")
d11 = segment(point(0.727, -2.132, visible=faux), point(0.75, -2.24, visible=faux), couleur="rouge")
d12 = segment(point(0.769, -2.319, visible=faux), point(0.798, -2.427, visible=faux), couleur="rouge")
d13 = segment(point(0.823, -2.503, visible=faux), point(0.867, -2.604, visible=faux), couleur="rouge")
d14 = segment(point(0.912, -2.671, visible=faux), point(1.007, -2.718, visible=faux), couleur="rouge")
d15 = segment(point(1.08, -2.687, visible=faux), point(1.158, -2.609, visible=faux), couleur="rouge")
d16 = segment(point(1.205, -2.544, visible=faux), point(1.263, -2.451, visible=faux), couleur="rouge")
d17 = segment(point(1.303, -2.381, visible=faux), point(1.356, -2.284, visible=faux), couleur="rouge")
d18 = segment(point(1.393, -2.213, visible=faux), point(1.443, -2.114, visible=faux), couleur="rouge")
d19 = segment(point(1.479, -2.042, visible=faux), point(1.529, -1.943, visible=faux), couleur="rouge")
d20 = segment(point(1.565, -1.871, visible=faux), point(1.615, -1.772, visible=faux), couleur="rouge")
d21 = segment(point(1.652, -1.7, visible=faux), point(1.704, -1.602, visible=faux), couleur="rouge")
d22 = segment(point(1.742, -1.531, visible=faux), point(1.796, -1.434, visible=faux), couleur="rouge")
d23 = segment(point(1.836, -1.364, visible=faux), point(1.893, -1.27, visible=faux), couleur="rouge")
d24 = segment(point(1.936, -1.202, visible=faux), point(1.996, -1.11, visible=faux), couleur="rouge")
d25 = segment(point(2.042, -1.043, visible=faux), point(2.107, -0.955, visible=faux), couleur="rouge")
d26 = segment(point(2.157, -0.891, visible=faux), point(2.228, -0.806, visible=faux), couleur="rouge")
d27 = segment(point(2.281, -0.747, visible=faux), point(2.358, -0.668, visible=faux), couleur="rouge")
d28 = segment(point(2.417, -0.613, visible=faux), point(2.501, -0.541, visible=faux), couleur="rouge")
d29 = segment(point(2.564, -0.492, visible=faux), point(2.654, -0.428, visible=faux), couleur="rouge")
d30 = segment(point(2.722, -0.386, visible=faux), point(2.818, -0.332, visible=faux), couleur="rouge")
d31 = segment(point(2.891, -0.296, visible=faux), point(2.992, -0.252, visible=faux), couleur="rouge")
d32 = segment(point(3.067, -0.224, visible=faux), point(3.171, -0.189, visible=faux), couleur="rouge")
d33 = segment(point(3.248, -0.167, visible=faux), point(3.312, -0.15, visible=faux), couleur="rouge")
texte(1.12, -0.25, "1")
texte(-0.2, 1, "1")
texte(3.5, -0.25, "α")
texte(2.6, 0.95, "𝒞", couleur="rouge")
texte(2.77, 0.87, "f", couleur="rouge")
texte(2, -3.4, "Fig. 2")
```

On admet que la fonction $f$ est définie sur l'intervalle $[0\,;\,+\infty[$ par :

$$f(x)=(2x-1)\,\mathrm{e}^{-2x+3}.$$

1.
   1. Vérifier que pour tout réel $x$ appartenant à l'intervalle $[0\,;\,+\infty[$ :

      $$f(x)=\mathrm{e}^2\times\dfrac{2x-1}{\mathrm{e}^{2x-1}}.$$
   2. En déduire la limite de $f$ en $+\infty$. (On pourra poser $X=2x-1$.)
2.
   1. Montrer que, pour tout $x$ de l'intervalle $[0\,;\,+\infty[$, $f'(x)=(-4x+4)\,\mathrm{e}^{-2x+3}$.
   2. Construire le tableau complet des variations de la fonction $f$ sur l'intervalle $[0\,;\,+\infty[$.
3. Justifier que la contrainte imposée par le client se traduit par l'égalité $f(\alpha)=0{,}15$.

   Montrer qu'il existe une unique valeur de $\alpha$ dans l'intervalle $[1\,;\,+\infty[$ qui permette de vérifier cette égalité. En donner une valeur arrondie au dixième.

**Partie C**

On fabrique un porte-clé en découpant une plaque d'acier suivant la forme du logo représenté par la surface grisée en figure 2 de la **partie B**. On précise que cette plaque a une épaisseur de $0{,}2~\text{cm}$.

1. On considère :

   $$I=\int_{0{,}5}^{3{,}3}f(x)\,\mathrm{d}x.$$

   À l'aide d'une intégration par parties, montrer que l'intégrale $I$ arrondie au dixième est égale à $3{,}6$.
2. On précise que le volume du porte-clé est égal à :

   $$\text{Aire du logo}\;\times\;\text{épaisseur de la plaque}.$$

   Déterminer le volume du porte-clé en $\text{cm}^3$, arrondi au dixième.
