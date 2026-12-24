On considère la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par $f(x)=\dfrac{\ln(x)}{x^2}$.

On note $\mathcal{C}_f$ sa courbe représentative dans un repère orthonormé du plan.

On admet que la fonction $f$ est deux fois dérivable sur l'intervalle $]0\,;\,+\infty[$. On note $f'$ sa fonction dérivée et $f''$ sa fonction dérivée seconde.

**Partie A**

1.
   1. Déterminer les limites de la fonction $f$ aux bornes de l'intervalle $]0\,;\,+\infty[$.
   2. Interpréter graphiquement les résultats obtenus.
2. Pour tout réel strictement positif $x$, démontrer que $f'(x)=\dfrac{1-2\ln(x)}{x^3}$.
3. Dresser le tableau de variation de la fonction $f$ en précisant les limites et les valeurs exactes des éventuels extremums de la fonction.
4. Déterminer l'équation réduite de la droite $\Delta$, tangente à la courbe $\mathcal{C}_f$ au point $A$ d'abscisse $1$.
5. Vérifier que pour tout réel strictement positif $x$, on a $f''(x)=\dfrac{-5+6\ln(x)}{x^4}$.
6.
   1. Étudier la convexité de la fonction $f$ en précisant les coordonnées des éventuels points d'inflexion.
   2. En déduire que, pour tout réel $x$ appartenant à $\left]0\,;\,\mathrm{e}^{\frac{5}{6}}\right]$, on a $x-1\geqslant\dfrac{\ln(x)}{x^2}.$
7. Justifier que, pour tout réel $x$ appartenant à $\left[\mathrm{e}^{\frac{5}{6}}\,;\,+\infty\right[$, on a aussi $x-1\geqslant\dfrac{\ln(x)}{x^2}$.

**Partie B**

On considère la suite $(I_n)$ définie, pour tout entier naturel non nul $n$, par :

$$I_n=\displaystyle\int_1^n\dfrac{\ln(x)}{x^2}\,\mathrm{d}x.$$

1. Donner une interprétation graphique de $I_n$ pour $n$ un entier naturel non nul.
2. Démontrer que la suite $(I_n)$ est croissante.
3. On souhaite calculer une approximation de $\displaystyle\int_1^{10}f(x)\,\mathrm{d}x$ en déterminant la somme des aires des rectangles tracés dans le graphique ci-dessous.

   ```figure
   fenetre: -1.7 ; 11.9 ; -1.2 ; 7.9
   taille: grande
   axes: oui
   grille: 1 ; 1.5
   graduations: non
   description: Repère gradué de 1 en 1 en abscisse, de 0 à 11, et de 0,05 en 0,05 en ordonnée, jusqu'à 0,25. La courbe de f coupe l'axe des abscisses en 1, monte jusqu'à son point le plus haut, marqué par une croix entre les abscisses 1 et 2, puis redescend lentement vers l'axe. Neuf rectangles de largeur 1 sont posés sur l'axe entre les abscisses 1 et 10. Le premier, de 1 à 2, a la hauteur du point le plus haut de la courbe. Chacun des suivants a son coin supérieur gauche sur la courbe.
   ---
   r1 = polygone(point(1, 0, visible=faux), point(2, 0, visible=faux), point(2, 5.5182, visible=faux), point(1, 5.5182, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=1.5)
   pour k de 2 a 9:
     polygone(point(k, 0, visible=faux), point(k + 1, 0, visible=faux), point(k + 1, 30*ln(k)/k^2, visible=faux), point(k, 30*ln(k)/k^2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=1.5)
   pour k de 0 a 25:
     a = 0.963 + 0.04*k
     b = a + 0.04
     segment(point(a, 30*ln(a)/a^2, visible=faux), point(b, 30*ln(b)/b^2, visible=faux), couleur="vert", epaisseur=2)
   pour k de 0 a 14:
     a = 2.003 + 0.2*k
     b = a + 0.2
     segment(point(a, 30*ln(a)/a^2, visible=faux), point(b, 30*ln(b)/b^2, visible=faux), couleur="vert", epaisseur=2)
   pour k de 0 a 13:
     a = 5.003 + 0.5*k
     b = a + 0.5
     segment(point(a, 30*ln(a)/a^2, visible=faux), point(b, 30*ln(b)/b^2, visible=faux), couleur="vert", epaisseur=2)
   c1 = segment(point(1.45, 5.32, visible=faux), point(1.85, 5.72, visible=faux), couleur="bleu", epaisseur=2)
   c2 = segment(point(1.45, 5.72, visible=faux), point(1.85, 5.32, visible=faux), couleur="bleu", epaisseur=2)
   texte(1, -0.15, "1", ancre="haut")
   texte(2, -0.15, "2", ancre="haut")
   texte(3, -0.15, "3", ancre="haut")
   texte(4, -0.15, "4", ancre="haut")
   texte(5, -0.15, "5", ancre="haut")
   texte(6, -0.15, "6", ancre="haut")
   texte(7, -0.15, "7", ancre="haut")
   texte(8, -0.15, "8", ancre="haut")
   texte(9, -0.15, "9", ancre="haut")
   texte(10, -0.15, "10", ancre="haut")
   texte(11, -0.15, "11", ancre="haut")
   texte(-0.12, 1.5, "0,05", ancre="droite")
   texte(-0.12, 3.0, "0,1", ancre="droite")
   texte(-0.12, 4.5, "0,15", ancre="droite")
   texte(-0.12, 6.0, "0,2", ancre="droite")
   texte(-0.12, 7.5, "0,25", ancre="droite")
   texte(10.6, 1.45, "𝒞", couleur="vert")
   texte(11.05, 1.2, "f", couleur="vert")
   ```

   Pour cela, on utilise le script suivant, écrit en langage Python.

   ```python
   from math import *

   S=1/(2*exp(1))
   for i in range (2,10):
       S = ...
   print(S)
   ```

   Recopier et compléter ce script afin qu'il réponde au problème posé.
4. À l'aide d'une intégration par parties, démontrer que pour tout entier naturel non nul $n$,

   $$I_n=\dfrac{n-1-\ln(n)}{n}$$
5. Calculer la limite de la suite $(I_n)$ quand $n$ tend vers $+\infty$.
