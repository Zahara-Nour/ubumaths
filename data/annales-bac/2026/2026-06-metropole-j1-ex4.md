On considère la fonction $f$ définie sur l'intervalle $]{-}1\,;\,+\infty[$ par :

$$f(x)=a+\dfrac{b\ln(x+1)}{x+1},$$

où $a$ et $b$ sont des réels, et $\ln$ désigne la fonction logarithme népérien.

On admet que la fonction $f$ est deux fois dérivable sur $]{-}1\,;\,+\infty[$. On note $f'$ sa fonction dérivée et $f''$ sa fonction dérivée seconde.

**Partie A**

L'objectif de cette partie est de déterminer les valeurs de $a$ et $b$ de sorte que la courbe représentative de la fonction $f$ sur $[0\,;\,+\infty[$ corresponde à celle tracée dans le repère orthonormé ci-dessous :

```figure
fenetre: -0.5 ; 7.2 ; -0.8 ; 5.7
grille: 1 ; 1
axes: non
graduations: non
taille: grande
description: Une courbe et une droite en pointillés, notée T indice A. La courbe monte vite en passant par A(0 ; 1), atteint un maximum d'environ 2,5 pour une abscisse comprise entre 1 et 2, puis redescend lentement ; elle est encore au-dessus de 2 pour x = 7. La droite T_A touche la courbe en A et passe par le point de coordonnées (1 ; 5).
---
p0 = point(-0.29, -0.93, visible=faux)
p1 = point(-0.226, -0.328, visible=faux)
p2 = point(-0.163, 0.151, visible=faux)
p3 = point(-0.099, 0.536, visible=faux)
p4 = point(-0.036, 0.849, visible=faux)
p5 = point(0.028, 1.107, visible=faux)
p6 = point(0.091, 1.321, visible=faux)
p7 = point(0.155, 1.499, visible=faux)
p8 = point(0.219, 1.649, visible=faux)
p9 = point(0.282, 1.775, visible=faux)
p10 = point(0.346, 1.883, visible=faux)
p11 = point(0.409, 1.974, visible=faux)
p12 = point(0.473, 2.052, visible=faux)
p13 = point(0.536, 2.118, visible=faux)
p14 = point(0.6, 2.175, visible=faux)
p15 = point(0.7, 2.249, visible=faux)
p16 = point(0.83, 2.321, visible=faux)
p17 = point(0.96, 2.373, visible=faux)
p18 = point(1.09, 2.411, visible=faux)
p19 = point(1.22, 2.437, visible=faux)
p20 = point(1.35, 2.454, visible=faux)
p21 = point(1.48, 2.465, visible=faux)
p22 = point(1.61, 2.47, visible=faux)
p23 = point(1.74, 2.471, visible=faux)
p24 = point(1.87, 2.469, visible=faux)
p25 = point(2.0, 2.465, visible=faux)
p26 = point(2.3, 2.447, visible=faux)
p27 = point(2.6, 2.423, visible=faux)
p28 = point(2.9, 2.396, visible=faux)
p29 = point(3.2, 2.367, visible=faux)
p30 = point(3.5, 2.337, visible=faux)
p31 = point(3.8, 2.307, visible=faux)
p32 = point(4.1, 2.278, visible=faux)
p33 = point(4.4, 2.249, visible=faux)
p34 = point(4.7, 2.221, visible=faux)
p35 = point(5.0, 2.195, visible=faux)
p36 = point(5.3, 2.169, visible=faux)
p37 = point(5.6, 2.144, visible=faux)
p38 = point(5.9, 2.12, visible=faux)
p39 = point(6.2, 2.097, visible=faux)
p40 = point(6.5, 2.075, visible=faux)
p41 = point(6.8, 2.053, visible=faux)
p42 = point(7.1, 2.033, visible=faux)
p43 = point(7.4, 2.013, visible=faux)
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
ax = vecteur(point(-0.5, 0, visible=faux), point(7.2, 0, visible=faux), couleur="noir", epaisseur=1)
ay = vecteur(point(0, -0.8, visible=faux), point(0, 5.7, visible=faux), couleur="noir", epaisseur=1)
t = segment(point(-0.45, -0.8, visible=faux), point(1.175, 5.7, visible=faux), couleur="bleu", trait="tirets")
A = point(0, 1, etiquette="bas-droite")
texte(1, -0.28, "1")
texte(0.2, -0.28, "O")
texte(-0.2, 1.1, "1")
texte(0.35, 3.6, "T", couleur="bleu")
texte(0.5, 3.48, "A", couleur="bleu")
```

On précise que la droite $T_A$ est la tangente à la courbe représentative de la fonction $f$ au point $A(0\,;\,1)$.

1. Justifier que $a=1$.
2. En utilisant le graphique :
   1. Donner la valeur de $f'(0)$. Justifier.
   2. Donner le signe de $f''(1)$. Justifier.
3.
   1. Montrer que pour tout réel $x$ appartenant à $]{-}1\,;\,+\infty[$, on a :

      $$f'(x)=\dfrac{b\left(1-\ln(x+1)\right)}{(x+1)^2}.$$
   2. En déduire la valeur de $b$.

**Partie B**

On admet dans la suite de l'exercice que la fonction $f$ est définie sur $]{-}1\,;\,+\infty[$ par :

$$f(x)=1+\dfrac{4\ln(x+1)}{x+1}.$$

1. Justifier que la droite d'équation $y=1$ est asymptote à la courbe représentative de la fonction $f$.
2. Résoudre l'inéquation $1-\ln(x+1)>0$ sur $]{-}1\,;\,+\infty[$.
3. On admet que $\lim\limits_{x\to-1}f(x)=-\infty$.

   Dresser le tableau de variation complet de la fonction $f$ en indiquant la valeur exacte de son extremum. Justifier.
4. Montrer que l'équation $f(x)=1{,}5$ admet une unique solution dans l'intervalle $[2\,;\,+\infty[$. En donner une valeur arrondie à $10^{-1}$.
5.
   1. Montrer que :

      $$\int_0^2\dfrac{\ln(x+1)}{x+1}\,\mathrm{d}x=\dfrac{1}{2}(\ln3)^2.$$
   2. En déduire l'aire, en unité d'aire, du domaine délimité par l'axe des abscisses, la courbe représentative de la fonction $f$, l'axe des ordonnées et la droite d'équation $x=2$.
