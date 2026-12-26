Au IXe siècle, à Bagdad, le savant Al-Khwârizmî résout l'équation ~x^2+10x=39~ à l'aide d'une figure. Il part d'un carré de côté ~x~, avec ~x>0~, et lui accole deux rectangles de côtés ~x~ et ~5~. La figure n'est pas à l'échelle.

Source : Al-Khwârizmî, Abrégé du calcul par la restauration et la comparaison, IXe siècle.

```figure
fenetre: -0.8 ; 6.8 ; -0.8 ; 6.6
taille: petite
description: Un carré de côté x ; à sa droite et au-dessus, deux rectangles de côtés x et 5. Le coin manquant, en haut à droite, est dessiné en pointillés.
---
A = point(0, 0, visible=faux)
B = point(4, 0, visible=faux)
C = point(4, 4, visible=faux)
D = point(0, 4, visible=faux)
E = point(6.4, 0, visible=faux)
F = point(6.4, 4, visible=faux)
G = point(4, 6.4, visible=faux)
H = point(0, 6.4, visible=faux)
K = point(6.4, 6.4, visible=faux)
polygone(A, B, C, D, couleur="bleu", remplissage="bleu", opacite_fond=0.3)
polygone(B, E, F, C, couleur="orange", remplissage="orange", opacite_fond=0.3)
polygone(D, C, G, H, couleur="orange", remplissage="orange", opacite_fond=0.3)
segment(G, K, couleur="gris", trait="pointilles")
segment(K, F, couleur="gris", trait="pointilles")
texte(2, -0.45, "x")
texte(5.2, -0.45, "5")
texte(-0.45, 2, "x")
texte(-0.45, 5.2, "5")
```

1. L'équation ~x^2+10x=39~.
   a. Exprimer l'aire de la partie colorée en fonction de ~x~. Pourquoi vaut-elle ~39~ ?
   b. Calculer l'aire du coin manquant, en pointillés.
   c. En déduire l'aire du grand carré obtenu en ajoutant ce coin, puis la valeur de ~x~.
   d. Al-Khwârizmî ne retenait que les solutions positives. Retrouver par le calcul toutes les solutions réelles de l'équation.
2. Avec la même méthode, trouver la solution positive de ~x^2+6x=55~. Quelle est l'autre solution ?
3. Le cas général. Soit ~b~ et ~c~ deux réels strictement positifs, et l'équation ~x^2+bx=c~.
   a. Montrer que cette équation équivaut à $\left(x+\dfrac{b}{2}\right)^2=c+\dfrac{b^2}{4}$.
   b. En déduire qu'elle a une seule solution positive et l'exprimer en fonction de ~b~ et ~c~.
   c. Vérifier que cette solution est égale à $\dfrac{-b+\sqrt{\Delta}}{2}$, où $\Delta$ est le discriminant de ~x^2+bx-c~.
4. Al-Khwârizmî étudie à part les équations du type ~x^2+21=10x~.
   a. Écrire ~x^2-10x+21~ sous forme canonique.
   b. Résoudre l'équation. Qu'est-ce qui change par rapport à la question 3) ?
