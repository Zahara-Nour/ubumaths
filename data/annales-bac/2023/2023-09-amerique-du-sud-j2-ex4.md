Soit la fonction $f$ définie sur $\mathbb{R}$ par

$$f(x)=\ln\left(1+\mathrm{e}^{-x}\right)+\dfrac{1}{4}x.$$

On note $\mathcal{C}_f$ la courbe représentative de la fonction $f$ dans un repère orthonormé $(O\,;\vec{i},\vec{j})$ du plan.

**Partie A**

1. Déterminer la limite de $f$ en $+\infty.$
2. On admet que la fonction $f$ est dérivable sur $\mathbb{R}$ et on note $f'$ sa fonction dérivée.
   1. Montrer que, pour tout réel $x$, $f'(x)=\dfrac{\mathrm{e}^{x}-3}{4\left(\mathrm{e}^{x}+1\right)}.$
   2. En déduire les variations de la fonction $f$ sur $\mathbb{R}.$
   3. Montrer que l'équation $f(x)=1$ admet une unique solution $\alpha$ dans l'intervalle $[2\,;\,5].$

**Partie B**

On admettra que la fonction $f'$ est dérivable sur $\mathbb{R}$ et que, pour tout réel $x$,

$$f''(x)=\dfrac{\mathrm{e}^{x}}{\left(\mathrm{e}^{x}+1\right)^2}.$$

On note $\Delta$ la tangente à la courbe $\mathcal{C}_f$ au point d'abscisse $0.$

Dans le graphique ci-dessous, on a représenté la courbe $\mathcal{C}_f$, la tangente $\Delta$ et le quadrilatère $MNPQ$ tel que $M$ et $N$ sont les deux points de la courbe $\mathcal{C}_f$ d'abscisses respectives $\alpha$ et $-\alpha$, et $Q$ et $P$ sont les deux points de la droite $\Delta$ d'abscisses respectives $\alpha$ et $-\alpha.$

```figure
fenetre: -6 ; 6 ; -1 ; 5
taille: grande
axes: oui
graduations: non
description: Repère orthonormé. La courbe de f descend depuis la gauche, atteint son minimum un peu après x = 1, puis remonte lentement. La droite Δ descend et touche la courbe au point d'abscisse 0. N, à gauche, et M, à droite, sont sur la courbe ; P et Q sont sur Δ, juste en dessous de N et de M. La courbe entre N et M reste à l'intérieur du quadrilatère MNPQ. Un segment en tirets joint P à l'axe des abscisses, en −α.
---
pour k de 0 a 79:
    a = -6 + 0.15 * k
    b = a + 0.15
    U = point(a, ln(1 + exp(-a)) + a / 4, visible=faux)
    V = point(b, ln(1 + exp(-b)) + b / 4, visible=faux)
    c = segment(U, V, couleur="rouge")
d = segment(point(-5.8, 2.1431, visible=faux), point(5.8, -0.7569, visible=faux), couleur="bleu")
M = point(3.9215, 1, visible=faux)
N = point(-3.9215, 2.9608, visible=faux)
P = point(-3.9215, 1.6735, visible=faux)
Q = point(3.9215, -0.2872, visible=faux)
q1 = segment(M, N, couleur="bleu")
q2 = segment(N, P, couleur="bleu")
q3 = segment(P, Q, couleur="bleu")
q4 = segment(Q, M, couleur="bleu")
h = segment(P, point(-3.9215, 0, visible=faux), trait="tirets")
i1 = vecteur(1, 0, ancre=(0, 0), couleur="noir")
j1 = vecteur(0, 1, ancre=(0, 0), couleur="noir")
texte(3.92, 1.35, "M")
texte(-3.7, 3.3, "N")
texte(-4.2, 1.4, "P")
texte(3.92, -0.65, "Q")
texte(4.25, 0.32, "α")
texte(-3.92, -0.35, "−α")
texte(0.6, -0.55, "i⃗")
texte(-0.4, 0.25, "j⃗")
texte(-5.2, 1.65, "Δ", couleur="bleu")
texte(-5.3, 3.45, "𝒞", couleur="rouge")
texte(-5.03, 3.3, "f", couleur="rouge")
```

1.
   1. Justifier le signe de $f''(x)$ pour $x\in\mathbb{R}.$
   2. En déduire que la portion de la courbe $\mathcal{C}_f$ sur l'intervalle $[-\alpha\,;\,\alpha]$ est inscrite dans le quadrilatère $MNPQ.$
2.
   1. Montrer que $f(-\alpha)=\ln\left(\mathrm{e}^{-\alpha}+1\right)+\dfrac{3}{4}\alpha.$
   2. Démontrer que le quadrilatère $MNPQ$ est un parallélogramme.
