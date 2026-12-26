Soit $a$ un réel strictement positif.

On considère la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par $f(x)=a\ln(x)$.

On note $\mathcal{C}$ sa courbe représentative dans un repère orthonormé.

Soit $x_0$ un réel strictement supérieur à $1$.

1. Déterminer l'abscisse du point d'intersection de la courbe $\mathcal{C}$ et de l'axe des abscisses.
2. Vérifier que la fonction $F$ définie par $F(x)=a\left(x\ln(x)-x\right)$ est une primitive de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
3. En déduire l'aire du domaine grisé en fonction de $a$ et de $x_0$.

```figure
fenetre: -1.3 ; 4.8 ; -1.05 ; 2.05
taille: grande
axes: oui
graduations: non
description: La courbe C de f monte et coupe l'axe des abscisses en 1. Le point M est sur la courbe, à l'abscisse x0, plus grande que 1. Le domaine grisé est compris entre l'axe des abscisses et la courbe, de l'abscisse 1 à l'abscisse x0.
---
d = polygone(point(1, 0, visible=faux), point(1.05, ln(1.05), visible=faux), point(1.10, ln(1.10), visible=faux), point(1.15, ln(1.15), visible=faux), point(1.20, ln(1.20), visible=faux), point(1.25, ln(1.25), visible=faux), point(1.30, ln(1.30), visible=faux), point(1.35, ln(1.35), visible=faux), point(1.40, ln(1.40), visible=faux), point(1.45, ln(1.45), visible=faux), point(1.50, ln(1.50), visible=faux), point(1.55, ln(1.55), visible=faux), point(1.60, ln(1.60), visible=faux), point(1.65, ln(1.65), visible=faux), point(1.70, ln(1.70), visible=faux), point(1.75, ln(1.75), visible=faux), point(1.80, ln(1.80), visible=faux), point(1.85, ln(1.85), visible=faux), point(1.90, ln(1.90), visible=faux), point(1.9, 0, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.6)
pour k de 0 a 87:
    a = 0.4 + 0.05 * k
    b = a + 0.05
    U = point(a, ln(a), visible=faux)
    V = point(b, ln(b), visible=faux)
    c = segment(U, V, couleur="bleu")
M = point(1.9, ln(1.9), etiquette="haut-gauche", forme="croix")
p = segment(M, point(1.9, 0, visible=faux), trait="tirets")
texte(1.08, -0.2, "1")
texte(1.95, -0.2, "x₀")
texte(4.5, -0.2, "x")
texte(-0.18, 1.85, "y")
texte(4.2, 1.15, "𝒞", couleur="bleu")
```

On note $T$ la tangente à la courbe $\mathcal{C}$ au point $M$ d'abscisse $x_0$.

On appelle $A$ le point d'intersection de la tangente $T$ avec l'axe des ordonnées et $B$ le projeté orthogonal de $M$ sur l'axe des ordonnées.

```figure
fenetre: -2.1 ; 4.6 ; -1.3 ; 2.05
taille: grande
axes: oui
graduations: non
description: La même courbe C et le même point M d'abscisse x0. La tangente T en M coupe l'axe des ordonnées en A, sous l'origine. La droite horizontale passant par M coupe l'axe des ordonnées en B, au-dessus de l'origine, avec un angle droit codé en B.
---
pour k de 0 a 87:
    a = 0.4 + 0.05 * k
    b = a + 0.05
    U = point(a, ln(a), visible=faux)
    V = point(b, ln(b), visible=faux)
    c = segment(U, V, couleur="bleu")
M = point(1.9, ln(1.9), etiquette="haut-gauche", forme="croix")
A = point(0, ln(1.9) - 1, etiquette="bas-droite", forme="croix")
B = point(0, ln(1.9), etiquette="haut-gauche", forme="croix")
O = point(0, 0, visible=faux)
t = droite(A, M, couleur="rouge")
h = droite(B, M)
r = angle(O, B, M, marque="carre")
p = segment(M, point(1.9, 0, visible=faux), trait="tirets")
texte(1.1, -0.2, "1")
texte(1.98, -0.2, "x₀")
texte(4.4, -0.2, "x")
texte(-0.18, 1.85, "y")
texte(4.2, 1.15, "𝒞", couleur="bleu")
texte(-1.4, -0.8, "T", couleur="rouge")
```

4. Démontrer que la longueur $AB$ est égale à une constante (c'est-à-dire à un nombre qui ne dépend pas de $x_0$) que l'on déterminera. *Le candidat prendra soin d'expliciter sa démarche.*
