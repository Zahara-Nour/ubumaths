Une antenne parabolique renvoie vers un seul point, appelé **foyer**, tous les rayons qui arrivent parallèlement à son axe. On démontre ici cette propriété.

Dans un repère orthonormé d'origine ~O~, on considère la parabole d'équation $y=\dfrac{x^2}{4}$ et le point $F(0\,;1)$. Soit ~M~ un point de la parabole, d'abscisse ~a~ non nulle. La tangente en ~M~ coupe l'axe des ordonnées en ~T~.

```figure
fenetre: -3.4 ; 4 ; -2.3 ; 3.9
axes: oui
graduations: non
taille: grande
description: Une parabole, son point M et la tangente en M, qui coupe l'axe des ordonnées en T. Le point F est sur l'axe des ordonnées. Un rayon vertical descend jusqu'en M. Les angles à comparer sont marqués.
---
pour i de 0 a 30:
    P[i] = point(-3.75 + i/4, (-3.75 + i/4)^2/4, visible=faux)
pour i de 0 a 29:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
F = point(0, 1, etiquette="gauche")
T = point(0, -1.69, etiquette="gauche")
M = point(2.6, 1.69, etiquette="bas-droite")
D = point(3.6, 2.99, visible=faux)
S = point(2.6, 3.8, visible=faux)
R = point(2.6, 3.2, visible=faux)
droite(T, M, couleur="orange", epaisseur=2)
segment(S, M, couleur="rouge", epaisseur=2)
segment(R, point(2.5, 3.4, visible=faux), couleur="rouge", epaisseur=2)
segment(R, point(2.7, 3.4, visible=faux), couleur="rouge", epaisseur=2)
segment(F, M, couleur="noir", trait="tirets")
angle(D, M, S, couleur="rouge")
angle(F, M, T, couleur="noir")
texte(2.95, 2.82, "α")
texte(1.55, 1.03, "γ")
texte(2.05, 3.5, "rayon")
```

**Loi de la réflexion** : le rayon arrivant et le rayon réfléchi sont du même côté de la tangente et font le même angle avec elle, de part et d'autre de ~M~. Sur la figure, $\alpha$ est l'angle entre le rayon arrivant et la tangente, et $\gamma$ est l'angle $\widehat{FMT}$.

1. Déterminer les coordonnées de ~T~ en fonction de ~a~, puis démontrer que le triangle ~FMT~ est isocèle en ~F~.
2. Un rayon arrive en ~M~ parallèlement à l'axe des ordonnées. Démontrer que le rayon réfléchi passe par ~F~, quelle que soit la position de ~M~. Que se passe-t-il pour un rayon qui arrive en ~O~ ?
3. Soit ~k>0~. Démontrer que la même propriété est vraie pour la parabole d'équation ~y=kx^2~ et le point $F\left(0\,;\dfrac{1}{4k}\right)$.
4. Une antenne parabolique a un diamètre de ~80~ cm et une profondeur de ~10~ cm. À quelle distance du fond faut-il placer la tête de réception ?
