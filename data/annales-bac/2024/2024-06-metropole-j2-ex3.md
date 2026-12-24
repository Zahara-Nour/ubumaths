On considère une fonction $f$ définie et deux fois dérivable sur $]-2\,;\,+\infty[$. On note $\mathcal{C}_f$ sa courbe représentative dans un repère orthogonal du plan, $f'$ sa dérivée et $f''$ sa dérivée seconde.

On a tracé ci-dessous la courbe $\mathcal{C}_f$ et sa tangente $T$ au point $B$ d'abscisse $-1$.

On précise que la droite $T$ passe par le point $A(0\,;\,-1)$.

```figure
fenetre: -1.95 ; 1.36 ; -1.72 ; 0.64
taille: grande
description: La courbe de f monte sur toute la fenêtre. Elle coupe l'axe des ordonnées vers -0,3 et l'axe des abscisses entre 0 et 0,2, plus près de 0,1. La droite T la touche au point B d'abscisse -1 et d'ordonnée -2, et passe par A de coordonnées (0 ; -1). La courbe est au-dessus de T à droite de B ; tout à gauche, avant -1,7 environ, elle passe en dessous de T.
---
pour k de 0 a 15:
    v = segment(point(-1.8 + k / 5, -1.7, visible=faux), point(-1.8 + k / 5, 0.6, visible=faux), couleur="gris", epaisseur=0.6, trait="tirets")
pour k de 0 a 8:
    w = segment(point(-1.92, -1.5 + k / 4, visible=faux), point(1.32, -1.5 + k / 4, visible=faux), couleur="gris", epaisseur=0.6, trait="tirets")
ax = vecteur(point(-1.92, 0, visible=faux), point(1.35, 0, visible=faux), couleur="noir", epaisseur=1.2)
ay = vecteur(point(0, -1.7, visible=faux), point(0, 0.63, visible=faux), couleur="noir", epaisseur=1.2)
t = segment(point(-1.92, -1.46, visible=faux), point(1.32, 0.16, visible=faux), couleur="bleu", epaisseur=2)
pour k de 0 a 59:
    a = -1.885 + 0.04 * k
    b = a + 0.04
    c = segment(point(a, (a^2 + 2 * a - 1 + ln(a + 2)) / 2, visible=faux), point(b, (b^2 + 2 * b - 1 + ln(b + 2)) / 2, visible=faux), couleur="rouge", epaisseur=2)
A = point(0, -0.5, etiquette="bas-droite")
B = point(-1, -1, etiquette="bas-droite")
texte(-0.07, -0.07, "O")
texte(0.2, -0.07, "0,2")
texte(1.02, -0.07, "1")
texte(-0.1, 0.25, "0,5")
texte(-0.06, 0.5, "1")
texte(0.27, 0.42, "C", couleur="rouge")
texte(0.325, 0.385, "f", couleur="rouge")
texte(1.12, 0.17, "T", couleur="bleu")
```

**Partie A : exploitation du graphique**

À l'aide du graphique, répondre aux questions ci-dessous.

1. Préciser $f(-1)$ et $f'(-1)$.
2. La fonction $f$ est-elle convexe sur son ensemble de définition ? Justifier.
3. Conjecturer le nombre de solutions de l'équation $f(x)=0$ et donner une valeur arrondie à $10^{-1}$ près d'une solution.

**Partie B : étude de la fonction $f$**

On considère que la fonction $f$ est définie sur $]-2\,;\,+\infty[$ par :

$$f(x)=x^2+2x-1+\ln(x+2),$$

où $\ln$ désigne la fonction logarithme népérien.

1. Déterminer par le calcul la limite de la fonction $f$ en $-2$. Interpréter graphiquement ce résultat.

   On admet que $\lim\limits_{x\to+\infty}f(x)=+\infty$.
2. Montrer que pour tout $x>-2$, $f'(x)=\dfrac{2x^2+6x+5}{x+2}$.
3. Étudier les variations de la fonction $f$ sur $]-2\,;\,+\infty[$ puis dresser son tableau de variations complet.
4. Montrer que l'équation $f(x)=0$ admet une unique solution $\alpha$ sur $]-2\,;\,+\infty[$ et donner une valeur arrondie de $\alpha$ à $10^{-2}$ près.
5. En déduire le signe de $f(x)$ sur $]-2\,;\,+\infty[$.
6. Montrer que $\mathcal{C}_f$ admet un unique point d'inflexion et déterminer son abscisse.

**Partie C : une distance minimale**

Soit $g$ la fonction définie sur $]-2\,;\,+\infty[$ par $g(x)=\ln(x+2)$.

On note $\mathcal{C}_g$ sa courbe représentative dans un repère orthonormé $(O\,;I,J)$, représentée ci-dessous.

Soit $M$ un point de $\mathcal{C}_g$ d'abscisse $x$.

Le but de cette partie est de déterminer pour quelle valeur de $x$ la distance $JM$ est minimale.

On considère la fonction $h$ définie sur $]-2\,;\,+\infty[$ par $h(x)=JM^2$.

```figure
fenetre: -0.36 ; 1.1 ; -0.13 ; 1.12
taille: grande
description: La courbe de g monte lentement ; elle coupe l'axe des ordonnées vers 0,7. Le point J est sur l'axe des ordonnées à la hauteur 1, le point I sur l'axe des abscisses en 1. Le point M est sur la courbe, à l'abscisse x, ici 0,3. Le segment [JM] est tracé ; un segment en tirets relie M à l'axe des abscisses, en x.
---
pour k de 0 a 6:
    v = segment(point(-0.2 + k / 5, -0.12, visible=faux), point(-0.2 + k / 5, 1.1, visible=faux), couleur="gris", epaisseur=0.6, trait="tirets")
pour k de 1 a 5:
    w = segment(point(-0.36, k / 5, visible=faux), point(1.09, k / 5, visible=faux), couleur="gris", epaisseur=0.6, trait="tirets")
ax = vecteur(point(-0.36, 0, visible=faux), point(1.095, 0, visible=faux), couleur="noir", epaisseur=1.2)
ay = vecteur(point(0, -0.12, visible=faux), point(0, 1.11, visible=faux), couleur="noir", epaisseur=1.2)
pour k de 0 a 27:
    a = -0.36 + k / 20
    b = a + 1 / 20
    c = segment(point(a, ln(a + 2), visible=faux), point(b, ln(b + 2), visible=faux), couleur="rouge", epaisseur=2)
I = point(1, 0, etiquette="haut-droite")
J = point(0, 1, etiquette="haut-droite")
M = point(0.3, 0.833, etiquette="aucune")
texte(0.3, 0.91, "M")
N = point(0.3, 0, etiquette="aucune")
s = segment(J, M, couleur="bleu", epaisseur=2)
d = segment(M, N, couleur="bleu", epaisseur=1.5, trait="tirets")
texte(0.3, -0.055, "x", couleur="bleu")
texte(-0.05, -0.055, "O")
texte(-0.2, -0.055, "−0,2")
texte(0.18, -0.055, "0,2")
texte(0.42, -0.055, "0,4")
texte(0.6, -0.055, "0,6")
texte(0.8, -0.055, "0,8")
texte(1, -0.055, "1")
texte(-0.065, 0.2, "0,2")
texte(-0.065, 0.4, "0,4")
texte(-0.065, 0.6, "0,6")
texte(-0.065, 0.8, "0,8")
texte(-0.05, 1, "1")
texte(-0.25, 0.48, "C", couleur="rouge")
texte(-0.217, 0.462, "g", couleur="rouge")
```

1. Justifier que pour tout $x>-2$, on a : $h(x)=x^2+\left[\ln(x+2)-1\right]^2$.
2. On admet que la fonction $h$ est dérivable sur $]-2\,;\,+\infty[$ et on note $h'$ sa fonction dérivée.

   On admet également que pour tout réel $x>-2$,

   $$h'(x)=\dfrac{2f(x)}{x+2}$$

   où $f$ est la fonction étudiée en **partie B**.

   1. Dresser le tableau de variations de $h$ sur $]-2\,;\,+\infty[$.

      *Les limites ne sont pas demandées.*
   2. En déduire que la valeur de $x$ pour laquelle la distance $JM$ est minimale est $\alpha$ où $\alpha$ est le nombre réel défini à la question **4** de la **partie B**.
3. On notera $M_{\alpha}$ le point de $\mathcal{C}_g$ d'abscisse $\alpha$.
   1. Montrer que $\ln(\alpha+2)=1-2\alpha-\alpha^2$.
   2. En déduire que la tangente à $\mathcal{C}_g$ au point $M_{\alpha}$ et la droite $(JM_{\alpha})$ sont perpendiculaires.

      On pourra utiliser le fait que, dans un repère orthonormé, deux droites sont perpendiculaires lorsque le produit de leurs coefficients directeurs est égal à $-1$.
