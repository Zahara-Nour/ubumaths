La Terre est assimilée à une sphère de centre ~O~ et de rayon $R=6\,371$ km. Dans un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$, le vecteur $\vec{k}$ est dirigé vers le pôle Nord et $\vec{i}$ vers le point de l'équateur de longitude $0°$. Le point de latitude ~L~ (positive au nord) et de longitude $\ell$ (positive à l'est) est :

$$M(R\cos L\cos\ell\,;R\cos L\sin\ell\,;R\sin L)$$

On admet que le plus court chemin entre deux points ~A~ et ~B~ de la sphère est l'arc de **grand cercle**, le cercle de centre ~O~ qui passe par ~A~ et ~B~. Sa longueur est $R\theta$, où $\theta$ est l'angle $\widehat{AOB}$ en radians.

Sur la figure, ~A~ et ~B~ ont la même latitude. L'arc de grand cercle est en orange, leur parallèle en bleu.

```figure
fenetre: -3.3 ; 3.3 ; -3.2 ; 3.8
taille: moyenne
description: La Terre vue comme une sphère de centre O, avec l'équateur et un parallèle. Deux points A et B de ce parallèle sont aussi reliés par un arc de grand cercle. L'angle AOB est noté thêta.
---
O = point(0, 0, etiquette="bas")
A = point(-1.5, 1.48, etiquette="bas-gauche")
B = point(1.5, 1.48, etiquette="bas-droite")
cercle(O, rayon=3, couleur="noir", epaisseur=1)
segment(point(0, -1.026, visible=faux), point(0.521, -1.01, visible=faux), couleur="gris", epaisseur=2)
segment(point(0.521, -1.01, visible=faux), point(1.026, -0.964, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.026, -0.964, visible=faux), point(1.5, -0.889, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.5, -0.889, visible=faux), point(1.928, -0.786, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.928, -0.786, visible=faux), point(2.298, -0.66, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.298, -0.66, visible=faux), point(2.598, -0.513, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.598, -0.513, visible=faux), point(2.819, -0.351, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.819, -0.351, visible=faux), point(2.954, -0.178, visible=faux), couleur="gris", epaisseur=2)
segment(point(2.954, -0.178, visible=faux), point(3, 0, visible=faux), couleur="gris", epaisseur=2)
segment(point(3, 0, visible=faux), point(2.986, 0.098, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.954, 0.178, visible=faux), point(2.891, 0.274, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.819, 0.351, visible=faux), point(2.708, 0.442, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.598, 0.513, visible=faux), point(2.442, 0.596, visible=faux), couleur="gris", epaisseur=1)
segment(point(2.298, 0.66, visible=faux), point(2.103, 0.732, visible=faux), couleur="gris", epaisseur=1)
segment(point(1.928, 0.786, visible=faux), point(1.699, 0.846, visible=faux), couleur="gris", epaisseur=1)
segment(point(1.5, 0.889, visible=faux), point(1.244, 0.934, visible=faux), couleur="gris", epaisseur=1)
segment(point(1.026, 0.964, visible=faux), point(0.751, 0.993, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.521, 1.01, visible=faux), point(0.235, 1.023, visible=faux), couleur="gris", epaisseur=1)
segment(point(0, 1.026, visible=faux), point(-0.288, 1.021, visible=faux), couleur="gris", epaisseur=1)
segment(point(-0.521, 1.01, visible=faux), point(-0.802, 0.989, visible=faux), couleur="gris", epaisseur=1)
segment(point(-1.026, 0.964, visible=faux), point(-1.292, 0.926, visible=faux), couleur="gris", epaisseur=1)
segment(point(-1.5, 0.889, visible=faux), point(-1.742, 0.835, visible=faux), couleur="gris", epaisseur=1)
segment(point(-1.928, 0.786, visible=faux), point(-2.14, 0.719, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.298, 0.66, visible=faux), point(-2.472, 0.581, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.598, 0.513, visible=faux), point(-2.73, 0.426, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.819, 0.351, visible=faux), point(-2.904, 0.257, visible=faux), couleur="gris", epaisseur=1)
segment(point(-2.954, 0.178, visible=faux), point(-2.991, 0.081, visible=faux), couleur="gris", epaisseur=1)
segment(point(-3, 0, visible=faux), point(-2.954, -0.178, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.954, -0.178, visible=faux), point(-2.819, -0.351, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.819, -0.351, visible=faux), point(-2.598, -0.513, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.598, -0.513, visible=faux), point(-2.298, -0.66, visible=faux), couleur="gris", epaisseur=2)
segment(point(-2.298, -0.66, visible=faux), point(-1.928, -0.786, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.928, -0.786, visible=faux), point(-1.5, -0.889, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.5, -0.889, visible=faux), point(-1.026, -0.964, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.026, -0.964, visible=faux), point(-0.521, -1.01, visible=faux), couleur="gris", epaisseur=2)
segment(point(-0.521, -1.01, visible=faux), point(0, -1.026, visible=faux), couleur="gris", epaisseur=2)
segment(point(0, 1.268, visible=faux), point(0.441, 1.284, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.441, 1.284, visible=faux), point(0.863, 1.331, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.863, 1.331, visible=faux), point(1.247, 1.406, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.247, 1.406, visible=faux), point(1.576, 1.508, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.576, 1.508, visible=faux), point(1.837, 1.631, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.837, 1.631, visible=faux), point(2.017, 1.769, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.017, 1.769, visible=faux), point(2.11, 1.918, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.11, 1.918, visible=faux), point(2.11, 2.069, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.11, 2.069, visible=faux), point(2.017, 2.218, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.017, 2.218, visible=faux), point(1.929, 2.295, visible=faux), couleur="bleu", epaisseur=1)
segment(point(1.837, 2.356, visible=faux), point(1.703, 2.426, visible=faux), couleur="bleu", epaisseur=1)
segment(point(1.576, 2.479, visible=faux), point(1.403, 2.538, visible=faux), couleur="bleu", epaisseur=1)
segment(point(1.247, 2.58, visible=faux), point(1.041, 2.625, visible=faux), couleur="bleu", epaisseur=1)
segment(point(0.863, 2.656, visible=faux), point(0.634, 2.686, visible=faux), couleur="bleu", epaisseur=1)
segment(point(0.441, 2.703, visible=faux), point(0.2, 2.716, visible=faux), couleur="bleu", epaisseur=1)
segment(point(0, 2.719, visible=faux), point(-0.244, 2.714, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-0.441, 2.703, visible=faux), point(-0.677, 2.681, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-0.863, 2.656, visible=faux), point(-1.08, 2.618, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-1.247, 2.58, visible=faux), point(-1.436, 2.527, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-1.576, 2.479, visible=faux), point(-1.729, 2.414, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-1.837, 2.356, visible=faux), point(-1.947, 2.282, visible=faux), couleur="bleu", epaisseur=1)
segment(point(-2.017, 2.218, visible=faux), point(-2.11, 2.069, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-2.11, 2.069, visible=faux), point(-2.11, 1.918, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-2.11, 1.918, visible=faux), point(-2.017, 1.769, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-2.017, 1.769, visible=faux), point(-1.837, 1.631, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.837, 1.631, visible=faux), point(-1.576, 1.508, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.576, 1.508, visible=faux), point(-1.247, 1.406, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.247, 1.406, visible=faux), point(-0.863, 1.331, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-0.863, 1.331, visible=faux), point(-0.441, 1.284, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-0.441, 1.284, visible=faux), point(0, 1.268, visible=faux), couleur="bleu", epaisseur=2)
segment(point(-1.5, 1.48, visible=faux), point(-1.268, 1.549, visible=faux), couleur="orange", epaisseur=3)
segment(point(-1.268, 1.549, visible=faux), point(-1.026, 1.606, visible=faux), couleur="orange", epaisseur=3)
segment(point(-1.026, 1.606, visible=faux), point(-0.776, 1.651, visible=faux), couleur="orange", epaisseur=3)
segment(point(-0.776, 1.651, visible=faux), point(-0.521, 1.683, visible=faux), couleur="orange", epaisseur=3)
segment(point(-0.521, 1.683, visible=faux), point(-0.261, 1.703, visible=faux), couleur="orange", epaisseur=3)
segment(point(-0.261, 1.703, visible=faux), point(0, 1.709, visible=faux), couleur="orange", epaisseur=3)
segment(point(0, 1.709, visible=faux), point(0.261, 1.703, visible=faux), couleur="orange", epaisseur=3)
segment(point(0.261, 1.703, visible=faux), point(0.521, 1.683, visible=faux), couleur="orange", epaisseur=3)
segment(point(0.521, 1.683, visible=faux), point(0.776, 1.651, visible=faux), couleur="orange", epaisseur=3)
segment(point(0.776, 1.651, visible=faux), point(1.026, 1.606, visible=faux), couleur="orange", epaisseur=3)
segment(point(1.026, 1.606, visible=faux), point(1.268, 1.549, visible=faux), couleur="orange", epaisseur=3)
segment(point(1.268, 1.549, visible=faux), point(1.5, 1.48, visible=faux), couleur="orange", epaisseur=3)
segment(O, A, couleur="noir", trait="tirets")
segment(O, B, couleur="noir", trait="tirets")
angle(B, O, A, couleur="noir")
texte(0, 0.74, "θ")
point(0, 2.819)
texte(0, 3.2, "pôle Nord", ancre="bas")
texte(0, -1.2, "équateur", ancre="haut")
```

1. Établir la formule des distances.
   a. Vérifier que ~OM=R~.
   b. Le point ~A~ a pour latitude ~L~ et pour longitude $\ell$, le point ~B~ a pour latitude $L'$ et pour longitude $\ell'$. À l'aide de $\overrightarrow{OA}\cdot\overrightarrow{OB}$, montrer que :

      $$\cos\theta=\sin L\sin L'+\cos L\cos L'\cos(\ell-\ell')$$

2. Paris est à la latitude $48.85°$ N et à la longitude $2.35°$ E ; New York est à $40.71°$ N et $74.01°$ O.
   a. Calculer $\cos\theta$ au dix-millième, puis $\theta$ en degrés, au centième.
   b. Calculer la distance de Paris à New York, au kilomètre, puis la durée du vol à ~900~ km/h.
3. On imagine un tunnel en ligne droite de Paris à New York.
   a. Montrer que sa longueur est $2R\sin\left(\dfrac{\theta}{2}\right)$. Combien de kilomètres ferait-il gagner ?
   b. À quelle profondeur passerait-il en son milieu ?
4. Faut-il suivre le parallèle ? Les points ~A~ et ~B~ sont à la latitude $45°$ N, aux longitudes $0°$ et $90°$ E.
   a. Calculer la longueur du trajet de ~A~ à ~B~ le long du parallèle.
   b. Calculer la longueur du plus court chemin. Comparer.
5. Pourquoi les avions montent-ils vers le nord ? On garde les points ~A~ et ~B~ de la question 4). On note ~I~ le milieu de $[AB]$. La demi-droite $[OI)$ coupe la sphère en ~N~, milieu de l'arc de grand cercle.
   a. Calculer la norme de $\overrightarrow{OA}+\overrightarrow{OB}$. En déduire les coordonnées de ~N~.
   b. Calculer la latitude de ~N~, au dixième de degré. Conclure.
