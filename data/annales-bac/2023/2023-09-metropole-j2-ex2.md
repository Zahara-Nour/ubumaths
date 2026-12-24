On considère la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par

$$f(x)=(2-\ln x)\times\ln x,$$

où $\ln$ désigne la fonction logarithme népérien.

On admet que la fonction $f$ est deux fois dérivable sur $]0\,;\,+\infty[$.

On note $C$ la courbe représentative de la fonction $f$ dans un repère orthogonal et $C'$ la courbe représentative de la fonction $f'$, fonction dérivée de la fonction $f$.

La **courbe** $C'$ est donnée ci-dessous ainsi que son unique tangente horizontale $(T)$.

```figure
fenetre: -2.1 ; 17.7 ; -3 ; 15.4
taille: grande
axes: oui
grille: 1 ; 1.4
graduations: non
description: Courbe C′ de la fonction dérivée f′, dans un repère gradué de 1 en 1 jusqu'à 17 en abscisse et de 0,2 en 0,2, de −0,2 à 2, en ordonnée. La courbe descend très vite, passe par le point (1 ; 2), coupe l'axe des abscisses entre 2 et 3, atteint son point le plus bas, d'ordonnée environ −0,27, pour une abscisse un peu supérieure à 7, puis remonte lentement en restant sous l'axe. La droite horizontale (T) touche la courbe en ce point le plus bas ; un trait en pointillés le relie à l'axe des abscisses.
---
pour k de 0 a 15:
    a = 0.96 + 0.1 * k
    b = a + 0.1
    U = point(a, 14 * (1 - ln(a)) / a, visible=faux)
    V = point(b, 14 * (1 - ln(b)) / b, visible=faux)
    c = segment(U, V, couleur="rouge")
pour k de 0 a 34:
    a = 2.56 + 0.2 * k
    b = a + 0.2
    U = point(a, 14 * (1 - ln(a)) / a, visible=faux)
    V = point(b, 14 * (1 - ln(b)) / b, visible=faux)
    c = segment(U, V, couleur="rouge")
pour k de 0 a 15:
    a = 9.56 + 0.5 * k
    b = a + 0.5
    U = point(a, 14 * (1 - ln(a)) / a, visible=faux)
    V = point(b, 14 * (1 - ln(b)) / b, visible=faux)
    c = segment(U, V, couleur="rouge")
h = segment(point(-0.4, -1.895, visible=faux), point(17.6, -1.895, visible=faux), couleur="vert")
p = segment(point(7.389, -1.895, visible=faux), point(7.389, 0, visible=faux), couleur="vert", style="pointille")
texte(1, -0.12, "1", ancre="haut")
texte(2, -0.12, "2", ancre="haut")
texte(3, -0.12, "3", ancre="haut")
texte(4, -0.12, "4", ancre="haut")
texte(5, -0.12, "5", ancre="haut")
texte(6, -0.12, "6", ancre="haut")
texte(7, -0.12, "7", ancre="haut")
texte(8, -0.12, "8", ancre="haut")
texte(9, -0.12, "9", ancre="haut")
texte(10, -0.12, "10", ancre="haut")
texte(11, -0.12, "11", ancre="haut")
texte(12, -0.12, "12", ancre="haut")
texte(13, -0.12, "13", ancre="haut")
texte(14, -0.12, "14", ancre="haut")
texte(15, -0.12, "15", ancre="haut")
texte(16, -0.12, "16", ancre="haut")
texte(17, -0.12, "17", ancre="haut")
texte(-0.15, -1.4, "−0,2", ancre="droite")
texte(-0.15, 1.4, "0,2", ancre="droite")
texte(-0.15, 2.8, "0,4", ancre="droite")
texte(-0.15, 4.2, "0,6", ancre="droite")
texte(-0.15, 5.6, "0,8", ancre="droite")
texte(-0.15, 7.0, "1", ancre="droite")
texte(-0.15, 8.4, "1,2", ancre="droite")
texte(-0.15, 9.8, "1,4", ancre="droite")
texte(-0.15, 11.2, "1,6", ancre="droite")
texte(-0.15, 12.6, "1,8", ancre="droite")
texte(-0.15, 14.0, "2", ancre="droite")
texte(2, 9.2, "C′", couleur="rouge")
texte(0.9, -2.5, "(T)", couleur="vert")
```

On rappelle que **cette courbe** $C'$ **est la courbe représentative de la fonction dérivée** $f'$.

1. Par lecture graphique, avec la précision que permet le tracé ci-dessus, donner :
   1. le coefficient directeur de la tangente à $C$ au point d'abscisse $1$.
   2. le plus grand intervalle sur lequel la fonction $f$ est convexe.
2.
   1. Calculer la limite de la fonction $f$ en $+\infty.$
   2. Calculer $\lim\limits_{x\to0}f(x)$. Interpréter graphiquement ce résultat.
3. Montrer que la courbe $C$ coupe l'axe des abscisses en deux points exactement dont on précisera les coordonnées.
4.
   1. Montrer que pour tout réel $x$ appartenant à $]0\,;\,+\infty[$, $f'(x)=\dfrac{2(1-\ln x)}{x}$.
   2. En déduire, en justifiant, le tableau de variations de la fonction $f$ sur $]0\,;\,+\infty[$.
5. On note $f''$ la dérivée seconde de $f$ et on admet que pour tout réel $x$ appartenant à $]0\,;\,+\infty[$, $f''(x)=\dfrac{2(\ln x-2)}{x^2}$.

   Déterminer par le calcul le plus grand intervalle sur lequel la fonction $f$ est convexe et préciser les coordonnées du point d'inflexion de la courbe $C$.
