**Partie I**

On considère la fonction $f$ définie sur $\mathbb{R}$ par :

$$f(x)=x-\mathrm{e}^{-2x}.$$

On appelle $\Gamma$ la courbe représentative de la fonction $f$ dans un repère orthonormé $(O\,;\vec{i},\vec{j}).$

1. Déterminer les limites de la fonction $f$ en $-\infty$ et en $+\infty$.
2. Étudier le sens de variation de la fonction $f$ sur $\mathbb{R}$ et dresser son tableau de variation.
3. Montrer que l'équation $f(x)=0$ admet une unique solution $\alpha$ sur $\mathbb{R}$, dont on donnera une valeur approchée à $10^{-2}$ près.
4. Déduire des questions précédentes le signe de $f(x)$ suivant les valeurs de $x$.

**Partie II**

Dans le repère orthonormé $(O\,;\vec{i},\vec{j})$, on appelle $\mathcal{C}$ la courbe représentative de la fonction $g$ définie sur $\mathbb{R}$ par :

$$g(x)=\mathrm{e}^{-x}.$$

La courbe $\mathcal{C}$ et la courbe $\Gamma$ (qui représente la fonction $f$ de la partie I) sont tracées sur le graphique ci-dessous, qui est à compléter.

```figure
fenetre: -1 ; 3.25 ; -0.75 ; 2.6
taille: grande
axes: oui
grille: 0.5 ; 0.5
graduations: oui
description: Dans un repère orthonormé gradué de 0,5 en 0,5, la courbe C, en bleu, descend, coupe l'axe des ordonnées en 1 et se rapproche de l'axe des abscisses. La courbe Γ, en rouge, monte et coupe l'axe des abscisses entre 0 et 0,5. Les deux courbes se croisent pour une abscisse proche de 0,7.
---
pour k de 0 a 39:
    a = -1 + 0.107 * k
    b = -1 + 0.107 * (k + 1)
    U = point(a, exp(-a), visible=faux)
    V = point(b, exp(-b), visible=faux)
    c = segment(U, V, couleur="bleu")
pour k de 0 a 36:
    a = 0.08 + 0.07 * k
    b = 0.08 + 0.07 * (k + 1)
    U = point(a, (a - exp(-2 * a)), visible=faux)
    V = point(b, (b - exp(-2 * b)), visible=faux)
    c = segment(U, V, couleur="rouge")
texte(-0.55, 2.05, "𝒞", couleur="bleu")
texte(1.35, 1.6, "Γ", couleur="rouge")
```

Le but de cette partie est de déterminer le point de la courbe $\mathcal{C}$ le plus proche de l'origine $O$ du repère et d'étudier la tangente à $\mathcal{C}$ en ce point.

1. Pour tout nombre réel $t$, on note $M$ le point de coordonnées $\left(t\,;\,\mathrm{e}^{-t}\right)$ de la courbe $\mathcal{C}$.

   On considère la fonction $h$ qui, au nombre réel $t$, associe la distance $OM$.

   On a donc : $h(t)=OM$, c'est-à-dire :

   $$h(t)=\sqrt{t^2+\mathrm{e}^{-2t}}$$

   1. Montrer que, pour tout nombre réel $t$,

      $$h'(t)=\dfrac{f(t)}{\sqrt{t^2+\mathrm{e}^{-2t}}}$$

      où $f$ désigne la fonction étudiée dans la **partie I**.
   2. Démontrer que le point $A$ de coordonnées $\left(\alpha\,;\,\mathrm{e}^{-\alpha}\right)$ est le point de la courbe $\mathcal{C}$ pour lequel la longueur $OM$ est minimale.

      Placer ce point sur le graphique.
2. On appelle $T$ la tangente en $A$ à la courbe $\mathcal{C}$.
   1. Exprimer en fonction de $\alpha$ le coefficient directeur de la tangente $T$.

      On rappelle que le coefficient directeur de la droite $(OA)$ est égal à $\dfrac{\mathrm{e}^{-\alpha}}{\alpha}$.

      On rappelle également le résultat suivant qui pourra être utilisé sans démonstration :

      *Dans un repère orthonormé du plan, deux droites $D$ et $D'$ de coefficients directeurs respectifs $m$ et $m'$ sont perpendiculaires si, et seulement si le produit $mm'$ est égal à $-1$.*
   2. Démontrer que la droite $(OA)$ et la tangente $T$ sont perpendiculaires.

      Tracer ces droites sur le graphique.
