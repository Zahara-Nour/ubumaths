On considère la fonction $f$ définie sur $\mathbb{R}$ par

$$f(x)=\ln\left(1+\mathrm{e}^{-x}\right),$$

où $\ln$ désigne la fonction logarithme népérien.

On note $\mathcal{C}$ sa courbe représentative dans un repère orthonormé $(O\,;\vec{i},\vec{j})$.

La courbe $\mathcal{C}$ est tracée ci-dessous.

```figure
fenetre: -2.6 ; 3.1 ; -0.6 ; 2.7
taille: grande
axes: oui
graduations: non
description: La courbe C de f descend de gauche à droite et se rapproche de l'axe des abscisses. La droite T0, en tirets, touche la courbe au point d'abscisse 0 et reste sous la courbe. La droite passant par les points Ma et Na de la courbe, d'abscisses −2 et 2, est en tirets elle aussi et semble parallèle à T0.
---
pour k de 0 a 56:
    a = -2.6 + 0.1 * k
    b = a + 0.1
    U = point(a, ln(1 + exp(-a)), visible=faux)
    V = point(b, ln(1 + exp(-b)), visible=faux)
    c = segment(U, V, couleur="rouge")
P = point(0, 0.6931, etiquette="aucune")
M = point(-2, 2.1269, etiquette="aucune")
N = point(2, 0.1269, etiquette="aucune")
t = segment(point(-2.6, 1.9931, visible=faux), point(2.5, -0.5569, visible=faux), trait="tirets")
m = segment(point(-2.6, 2.4269, visible=faux), point(3.1, -0.4231, visible=faux), trait="tirets")
g1 = segment(point(1, -0.05, visible=faux), point(1, 0.05, visible=faux))
g2 = segment(point(-0.05, 1, visible=faux), point(0.05, 1, visible=faux))
texte(1, -0.1, "1", ancre="haut")
texte(-0.1, 1, "1", ancre="droite")
texte(-1.87, 2.33, "Mₐ")
texte(2.15, 0.36, "Nₐ")
texte(1.85, -0.42, "T₀")
texte(2.85, 0.25, "𝒞", couleur="rouge")
```

1.
   1. Déterminer la limite de la fonction $f$ en $-\infty$.
   2. Déterminer la limite de la fonction $f$ en $+\infty$. Interpréter graphiquement ce résultat.
   3. On admet que la fonction $f$ est dérivable sur $\mathbb{R}$ et on note $f'$ sa fonction dérivée.

      Calculer $f'(x)$ puis montrer que, pour tout nombre réel $x$, $f'(x)=\dfrac{-1}{1+\mathrm{e}^x}$.
   4. Dresser le tableau de variations complet de la fonction $f$ sur $\mathbb{R}$.
2. On note $T_0$ la tangente à la courbe $\mathcal{C}$ en son point d'abscisse $0$.
   1. Déterminer une équation de la tangente $T_0$.
   2. Montrer que la fonction $f$ est convexe sur $\mathbb{R}$.
   3. En déduire que, pour tout nombre réel $x$, on a :

      $$f(x)\geqslant-\dfrac{1}{2}x+\ln(2).$$
3. Pour tout nombre réel $a$ différent de $0$, on note $M_a$ et $N_a$ les points de la courbe $\mathcal{C}$ d'abscisses respectives $-a$ et $a$. On a donc : $M_a\left(-a\,;\,f(-a)\right)$ et $N_a\left(a\,;\,f(a)\right)$.
   1. Montrer que, pour tout nombre réel $x$, on a : $f(x)-f(-x)=-x$.
   2. En déduire que les droites $T_0$ et $(M_aN_a)$ sont parallèles.
