Sur le graphique ci-dessous, on a représenté dans un repère orthonormé :

- la courbe représentative $\mathcal{C}_f$ d'une fonction $f$ définie et dérivable sur $]0\,;\,+\infty[$ ;
- la tangente $\mathcal{T}_A$ à la courbe $\mathcal{C}_f$ au point $A$ de coordonnées $\left(\dfrac{1}{\mathrm{e}}\,;\,\mathrm{e}\right)$ ;
- la tangente $\mathcal{T}_B$ à la courbe $\mathcal{C}_f$ au point $B$ de coordonnées $(1\,;\,2)$.

La droite $\mathcal{T}_A$ est parallèle à l'axe des abscisses. La droite $\mathcal{T}_B$ coupe l'axe des abscisses au point de coordonnées $(3\,;\,0)$ et l'axe des ordonnées au point de coordonnées $(0\,;\,3)$.

```figure
fenetre: -0.5 ; 7.6 ; -0.6 ; 3.7
taille: grande
axes: oui
grille: 0.5 ; 0.5
graduations: non
description: Courbe de f et ses tangentes en A et en B. La courbe monte de très bas, tout près de l'axe des ordonnées, coupe l'axe des abscisses un peu après 0, atteint son point le plus haut A(1/e ; e), puis descend en passant par B(1 ; 2) et se rapproche de l'axe des abscisses sans l'atteindre. La tangente en A est horizontale. La tangente en B passe par les points (0 ; 3) et (3 ; 0).
---
pour k de 0 a 9:
    a = 0.12 + 0.01 * k
    b = a + 0.01
    U = point(a, (2 + ln(a)) / a, visible=faux)
    V = point(b, (2 + ln(b)) / b, visible=faux)
    c = segment(U, V, couleur="bleu")
pour k de 0 a 31:
    a = 0.22 + 0.025 * k
    b = a + 0.025
    U = point(a, (2 + ln(a)) / a, visible=faux)
    V = point(b, (2 + ln(b)) / b, visible=faux)
    c = segment(U, V, couleur="bleu")
pour k de 0 a 33:
    a = 1.02 + 0.2 * k
    b = a + 0.2
    U = point(a, (2 + ln(a)) / a, visible=faux)
    V = point(b, (2 + ln(b)) / b, visible=faux)
    c = segment(U, V, couleur="bleu")
A = point(0.367879, 2.71828, etiquette="haut-droite")
B = point(1, 2, etiquette="haut-droite")
P = point(3, 0, visible=faux)
Q = point(5, 2.71828, visible=faux)
tA = segment(point(-0.5, 2.71828, visible=faux), point(7.6, 2.71828, visible=faux), couleur="vert")
tB = droite(B, P, couleur="vert")
texte(1, -0.28, "1")
texte(2, -0.28, "2")
texte(2.9, -0.28, "3")
texte(4, -0.28, "4")
texte(5, -0.28, "5")
texte(6, -0.28, "6")
texte(7, -0.28, "7")
texte(-0.25, 1, "1")
texte(-0.25, 2, "2")
texte(-0.25, 2.95, "3")
texte(6.35, 2.4, "𝒯", couleur="vert")
texte(6.6, 2.28, "A", couleur="vert")
texte(1.8, 0.7, "𝒯", couleur="vert")
texte(2.05, 0.58, "B", couleur="vert")
texte(5.1, 1.12, "𝒞", couleur="bleu")
texte(5.35, 1, "f", couleur="bleu")
```

On note $f'$ la fonction dérivée de $f$.

**Partie I**

1. Déterminer graphiquement les valeurs de $f'\left(\dfrac{1}{\mathrm{e}}\right)$ et de $f'(1)$.
2. En déduire une équation de la droite $\mathcal{T}_B$.

**Partie II**

On suppose maintenant que la fonction $f$ est définie sur $]0\,;\,+\infty[$ par :

$$f(x)=\dfrac{2+\ln(x)}{x}.$$

1. Par le calcul, montrer que la courbe $\mathcal{C}_f$ passe par les points $A$ et $B$ et qu'elle coupe l'axe des abscisses en un point unique que l'on précisera.
2. Déterminer la limite de $f(x)$ quand $x$ tend vers $0$ par valeurs supérieures, et la limite de $f(x)$ quand $x$ tend vers $+\infty$.
3. Montrer que, pour tout $x\in\,]0\,;\,+\infty[$,

   $$f'(x)=\dfrac{-1-\ln(x)}{x^2}.$$
4. Dresser le tableau de variations de $f$ sur $]0\,;\,+\infty[$.
5. On note $f''$ la fonction dérivée seconde de $f$.

   On admet que, pour tout $x\in\,]0\,;\,+\infty[$,

   $$f''(x)=\dfrac{1+2\ln(x)}{x^3}.$$

   Déterminer le plus grand intervalle sur lequel $f$ est convexe.
