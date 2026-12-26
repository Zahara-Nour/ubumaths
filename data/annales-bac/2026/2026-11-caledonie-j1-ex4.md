On considère la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par

$$f(x)=1+\dfrac{\ln(x)}{x}.$$

On admet que la fonction $f$ est deux fois dérivable sur l'intervalle $]0\,;\,+\infty[$.

On note $f'$ sa fonction dérivée et $f''$ sa fonction dérivée seconde.

On note $\mathcal{C}_f$ la courbe de la fonction $f$ dans un repère orthonormé.

**Partie A**

1.
   1. Calculer la valeur exacte de $f(1)$ et de $f(\mathrm{e})$.
   2. Déterminer la limite de la fonction $f$ en $0$.
   3. Justifier que la courbe $\mathcal{C}_f$ admet une asymptote horizontale dont on donnera une équation.
2.
   1. Montrer que, pour tout réel $x$ de l'intervalle $]0\,;\,+\infty[$, on a

      $$f'(x)=\dfrac{1-\ln(x)}{x^2}.$$
   2. Dresser le tableau de variations de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
3.
   1. Montrer que, pour tout réel $x$ de l'intervalle $]0\,;\,+\infty[$ on a

      $$f''(x)=\dfrac{2\ln(x)-3}{x^3}.$$

      En déduire que, sur l'intervalle $]0\,;\,2]$, la fonction $f$ est concave.
   2. On note $T$ la tangente à la courbe $\mathcal{C}_f$ au point d'abscisse $1$.

      Montrer qu'une équation de la tangente $T$ est $y=x$.
   3. En déduire que, pour tout réel $x$ de l'intervalle $]0\,;\,2]$, on a $f(x)\leqslant x$.

**Partie B**

On note $\mathcal{A}$ l'aire, en unités d'aire, de la surface située entre la droite $\Delta$ d'équation $y=x$, la courbe $\mathcal{C}_f$, et les droites d'équation $x=1$ et $x=2$.

La figure ci-dessous représente la situation.

```figure
fenetre: -0.3 ; 3.4 ; -0.3 ; 2.8
taille: moyenne
axes: oui
grille: 1 ; 1
graduations: non
description: Repère orthonormé gradué de 1 en 1. La droite Δ passe par l'origine et par le point (1 ; 1), où elle touche la courbe de f. La courbe est sous la droite et devient presque horizontale à droite. Le domaine hachuré, noté A, est entre la droite, au-dessus, et la courbe, en dessous, de x = 1 à x = 2.
---
h1 = segment(point(1.257, 1.182, visible=faux), point(2, 1.925, visible=faux), couleur="orange", epaisseur=1)
h2 = segment(point(1.385, 1.235, visible=faux), point(2, 1.850, visible=faux), couleur="orange", epaisseur=1)
h3 = segment(point(1.494, 1.269, visible=faux), point(2, 1.775, visible=faux), couleur="orange", epaisseur=1)
h4 = segment(point(1.592, 1.292, visible=faux), point(2, 1.700, visible=faux), couleur="orange", epaisseur=1)
h5 = segment(point(1.685, 1.310, visible=faux), point(2, 1.625, visible=faux), couleur="orange", epaisseur=1)
h6 = segment(point(1.773, 1.323, visible=faux), point(2, 1.550, visible=faux), couleur="orange", epaisseur=1)
h7 = segment(point(1.858, 1.333, visible=faux), point(2, 1.475, visible=faux), couleur="orange", epaisseur=1)
h8 = segment(point(1.942, 1.342, visible=faux), point(2, 1.400, visible=faux), couleur="orange", epaisseur=1)
v1 = segment(point(1, 0, visible=faux), point(1, 1, visible=faux), couleur="noir")
v2 = segment(point(2, 1.3466, visible=faux), point(2, 2, visible=faux), couleur="noir")
pour k de 0 a 49:
    a = 0.62 + 0.05 * k
    b = a + 0.05
    U = point(a, 1 + ln(a) / a, visible=faux)
    V = point(b, 1 + ln(b) / b, visible=faux)
    c = segment(U, V, couleur="rouge")
d = segment(point(0, 0, visible=faux), point(2.7, 2.7, visible=faux), couleur="bleu")
texte(2.2, 2.42, "Δ", couleur="bleu")
texte(2.75, 1.62, "𝒞", couleur="rouge")
texte(2.86, 1.55, "f", couleur="rouge")
texte(2.17, 1.62, "𝒜", couleur="orange")
texte(1, -0.08, "1", ancre="haut")
texte(2, -0.08, "2", ancre="haut")
texte(3, -0.08, "3", ancre="haut")
texte(-0.08, 1, "1", ancre="droite")
texte(-0.08, 2, "2", ancre="droite")
```

1. On considère l'intégrale

   $$I=\displaystyle\int_1^2\dfrac{\ln(x)}{x}\,\mathrm{d}x.$$

   Montrer que $I=\dfrac{1}{2}\left(\ln(2)\right)^2$.
2. En déduire la valeur exacte de l'aire $\mathcal{A}$.
