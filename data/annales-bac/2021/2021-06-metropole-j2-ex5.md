**Partie I**

On donne ci-dessous, dans le plan rapporté à un repère orthonormé, la courbe représentant la **fonction dérivée** $f'$ d'une fonction $f$ dérivable sur $\mathbb{R}$.

À l'aide de cette courbe, conjecturer, en justifiant les réponses :

1. Le sens de variation de la fonction $f$ sur $\mathbb{R}$.
2. La convexité de la fonction $f$ sur $\mathbb{R}$.

```figure
fenetre: -2 ; 4.1 ; -1.2 ; 4.6
taille: grande
axes: oui
grille: 1
graduations: non
description: Courbe représentant la dérivée f' de la fonction f, dans un repère orthonormé. Elle descend depuis le haut du cadre, coupe l'axe des abscisses au point (−1 ; 0), atteint son point le plus bas (0 ; −1), puis remonte lentement vers l'axe des abscisses en restant en dessous.
---
pour k de 0 a 119:
    a = -1.85 + 0.05 * k
    b = a + 0.05
    U = point(a, 0 - (a + 1) * exp(0 - a), visible=faux)
    V = point(b, 0 - (b + 1) * exp(0 - b), visible=faux)
    c = segment(U, V, couleur="noir")
P = point(-1, 0, etiquette="aucune", couleur="noir")
Q = point(0, -1, etiquette="aucune", couleur="noir")
texte(-1.22, -0.08, "−1", ancre="haut")
texte(1, -0.08, "1", ancre="haut")
texte(2, 0.08, "2", ancre="bas")
texte(3, 0.08, "3", ancre="bas")
texte(0.1, -0.78, "−1", ancre="gauche")
texte(-0.1, 1, "1", ancre="droite")
texte(-0.1, 2, "2", ancre="droite")
texte(-0.1, 3, "3", ancre="droite")
texte(-0.1, 4, "4", ancre="droite")
texte(2.3, 3.75, "Courbe représentant la")
texte(2.3, 3.35, "dérivée f′ de la fonction f")
```

**Partie II**

On admet que la fonction $f$ mentionnée dans la **partie I** est définie sur $\mathbb{R}$ par :

$$f(x)=(x+2)\,\mathrm{e}^{-x}.$$

On note $\mathcal{C}$ la courbe représentative de $f$ dans un repère orthonormé $(O\,;\vec{i},\vec{j})$.

On admet que la fonction $f$ est deux fois dérivable sur $\mathbb{R}$, et on note $f'$ et $f''$ les fonctions dérivées première et seconde de $f$ respectivement.

1. Montrer que, pour tout nombre réel $x$,

   $$f(x)=\dfrac{x}{\mathrm{e}^{x}}+2\,\mathrm{e}^{-x}.$$

   En déduire la limite de $f$ en $+\infty$.

   Justifier que la courbe $\mathcal{C}$ admet une asymptote que l'on précisera.

   On admet que $\lim\limits_{x\to-\infty}f(x)=-\infty$.
2.
   1. Montrer que, pour tout nombre réel $x$, $f'(x)=(-x-1)\,\mathrm{e}^{-x}$.
   2. Étudier les variations sur $\mathbb{R}$ de la fonction $f$ et dresser son tableau de variations.
   3. Montrer que l'équation $f(x)=2$ admet une unique solution $\alpha$ sur l'intervalle $[-2\,;\,-1]$ dont on donnera une valeur approchée à $10^{-1}$ près.
3. Déterminer, pour tout nombre réel $x$, l'expression de $f''(x)$ et étudier la convexité de la fonction $f$. Que représente pour la courbe $\mathcal{C}$ son point $A$ d'abscisse $0$ ?
