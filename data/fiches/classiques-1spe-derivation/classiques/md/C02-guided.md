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
angle(M, T, F, couleur="noir", marque="arcs2")
angle(F, M, T, couleur="noir")
texte(2.95, 2.82, "α")
texte(0.3, -0.8, "β")
texte(1.55, 1.03, "γ")
texte(2.05, 3.5, "rayon")
```

1. Un exemple : ~a=4~.
   a. Calculer l'ordonnée de ~M~ et déterminer une équation de la tangente en ~M~.
   b. En déduire les coordonnées de ~T~.
   c. Calculer les longueurs ~FM~ et ~FT~. Que remarque-t-on ?
2. Le cas général : ~a~ est un nombre non nul quelconque.
   a. Montrer que la tangente en ~M~ a pour équation $y=\dfrac{a}{2}x-\dfrac{a^2}{4}$.
   b. En déduire les coordonnées de ~T~, puis montrer que $FT=1+\dfrac{a^2}{4}$.
   c. Montrer que $FM^2=\left(\dfrac{a^2}{4}+1\right)^2$. Quelle est la nature du triangle ~FMT~ ?
3. Le trajet du rayon. Un rayon arrive en ~M~ parallèlement à l'axe des ordonnées. **Loi de la réflexion** : le rayon arrivant et le rayon réfléchi sont du même côté de la tangente et font le même angle avec elle, de part et d'autre de ~M~. Sur la figure, $\alpha$ est l'angle entre le rayon arrivant et la tangente.
   a. Pourquoi les angles $\alpha$ et $\beta$ sont-ils égaux ?
   b. Pourquoi les angles $\beta$ et $\gamma$ sont-ils égaux ?
   c. En déduire que le rayon réfléchi passe par ~F~. Ce résultat dépend-il de la position de ~M~ ?
   d. Que se passe-t-il pour un rayon qui arrive en ~O~ ?
4. Toutes les paraboles. Soit ~k>0~. On considère maintenant la parabole d'équation ~y=kx^2~ et le point $F\left(0\,;\dfrac{1}{4k}\right)$.
   a. Montrer que la tangente au point ~M~ d'abscisse ~a~ non nulle coupe l'axe des ordonnées au point $T(0\,;-ka^2)$, puis calculer ~FT~.
   b. Montrer que ~FM=FT~. Que peut-on en conclure ?
5. Une antenne parabolique a un diamètre de ~80~ cm et une profondeur de ~10~ cm. On place l'origine au fond de l'antenne, l'unité est le centimètre. Déterminer ~k~, puis la distance entre le fond de l'antenne et la tête de réception, placée au foyer.
