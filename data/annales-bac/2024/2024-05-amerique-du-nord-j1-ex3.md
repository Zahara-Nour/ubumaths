Le but de cet exercice est d'étudier la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par :

$$f(x)=x\ln\left(x^2\right)-\dfrac{1}{x}.$$

**Partie A : lectures graphiques**

On a tracé ci-dessous la courbe représentative $(\mathcal{C}_f)$ de la fonction $f$, ainsi que la droite $(T)$, tangente à la courbe $(\mathcal{C}_f)$ au point $A$ de coordonnées $(1\,;\,-1)$. Cette tangente passe également par le point $B(0\,;\,-4)$.

```figure
fenetre: -0.4 ; 3.8 ; -2.04 ; 2.1
taille: grande
axes: oui
grille: 1 ; 0.3
graduations: non
description: Repère gradué de 1 en 1 sur chaque axe, jusqu'à 3 en abscisse et de −6 à 6 en ordonnée. La courbe de f monte de très bas, tout près de l'axe des ordonnées, jusqu'en haut du cadre. La droite T, qui passe par A(1 ; −1) et B(0 ; −4), touche la courbe en A : la courbe est sous T avant A et au-dessus de T après A.
---
pour k de 0 a 9:
    a = 0.15 + 0.025 * k
    b = a + 0.025
    U = point(a, 0.3 * (2 * a * ln(a) - 1 / a), visible=faux)
    V = point(b, 0.3 * (2 * b * ln(b) - 1 / b), visible=faux)
    c = segment(U, V, couleur="rouge")
pour k de 0 a 56:
    a = 0.4 + 0.05 * k
    b = a + 0.05
    U = point(a, 0.3 * (2 * a * ln(a) - 1 / a), visible=faux)
    V = point(b, 0.3 * (2 * b * ln(b) - 1 / b), visible=faux)
    c = segment(U, V, couleur="rouge")
A = point(1, -0.3, etiquette="haut-gauche", forme="croix")
B = point(0, -1.2, etiquette="bas-droite", forme="croix")
t = droite(A, B, couleur="bleu")
texte(1.07, -0.09, "1", ancre="haut")
texte(2, -0.09, "2", ancre="haut")
texte(3, -0.09, "3", ancre="haut")
texte(-0.06, -1.8, "−6", ancre="droite")
texte(-0.06, -1.5, "−5", ancre="droite")
texte(-0.06, -1.2, "−4", ancre="droite")
texte(-0.06, -0.9, "−3", ancre="droite")
texte(-0.06, -0.6, "−2", ancre="droite")
texte(-0.06, -0.3, "−1", ancre="droite")
texte(-0.06, 0.3, "1", ancre="droite")
texte(-0.06, 0.6, "2", ancre="droite")
texte(-0.06, 0.9, "3", ancre="droite")
texte(-0.06, 1.2, "4", ancre="droite")
texte(-0.06, 1.5, "5", ancre="droite")
texte(-0.06, 1.8, "6", ancre="droite")
texte(2.15, 1.3, "(𝒞", couleur="rouge")
texte(2.3, 1.25, "f", couleur="rouge")
texte(2.37, 1.3, ")", couleur="rouge")
texte(2.85, 0.95, "(T)", couleur="bleu")
```

1. Lire graphiquement $f'(1)$ et donner l'équation réduite de la tangente $(T)$.
2. Donner les intervalles sur lesquels la fonction $f$ semble convexe ou concave.

   Que semble représenter le point $A$ pour la courbe $(\mathcal{C}_f)$ ?

**Partie B : étude analytique**

1. Déterminer, en justifiant, la limite de $f$ en $+\infty$, puis sa limite en $0$.
2. On admet que la fonction $f$ est deux fois dérivable sur l'intervalle $]0\,;\,+\infty[$.
   1. Déterminer $f'(x)$ pour $x$ appartenant à l'intervalle $]0\,;\,+\infty[$.
   2. Montrer que pour tout $x$ appartenant à l'intervalle $]0\,;\,+\infty[$,

      $$f''(x)=\dfrac{2(x+1)(x-1)}{x^3}.$$
3.
   1. Étudier la convexité de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
   2. Étudier les variations de la fonction $f'$, puis le signe de $f'(x)$ pour $x$ appartenant à l'intervalle $]0\,;\,+\infty[$.

      En déduire le sens de variation de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
4.
   1. Montrer que l'équation $f(x)=0$ admet une unique solution $\alpha$ sur l'intervalle $]0\,;\,+\infty[$.
   2. Donner la valeur arrondie au centième de $\alpha$ et montrer que $\alpha$ vérifie :

      $$\alpha^2=\exp\left(\dfrac{1}{\alpha^2}\right).$$
