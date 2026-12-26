Pendant une épidémie, on note $N(t)$ le nombre total de personnes tombées malades depuis le début de l'épidémie, ~t~ étant le temps en jours, pour ~t~ dans $[0\,;20]$. On admet que $N'(t)$ représente le nombre de nouveaux malades par jour à l'instant ~t~.

On a tracé ci-dessous la courbe de ~N~.

```courbe
x: 0 ; 20
y: 0 ; 1000
grille: 2 ; 100
N(x) = 1000/(1+exp(-0.5*(x-10)))   bleu   nom=C_N
axes: x = t (jours) ; y = N(t)
taille: grande
description: Courbe du nombre total de malades N en fonction du temps t, dans un repère quadrillé, t de 0 à 20 jours (pas 2) et N de 0 à 1000 (pas 100).
```

1. La fonction ~N~ est-elle croissante sur $[0\,;20]$ ? Pourquoi est-ce toujours le cas pour un nombre total de malades ?
2. Lire les intervalles où ~N~ est convexe, ceux où elle est concave, et les coordonnées du point d'inflexion de la courbe.
3.
   a. Que représente ce point d'inflexion pour le nombre de nouveaux malades par jour ?
   b. On admet que la tangente à la courbe de ~N~ au point d'abscisse ~10~ passe par le point de coordonnées $(6\,;0)$. En déduire $N'(10)$.
4. Au jour ~14~, un journal titre : « L'épidémie recule ! ». Discuter ce titre, puis proposer un titre exact.
5. Dans le repère ci-dessous, esquisser l'allure de la courbe de $N'$.

```courbe
x: 0 ; 20
y: 0 ; 140
grille: 2 ; 20
axes: x = t (jours) ; y = N'(t)
taille: grande
description: Repère quadrillé vide, t de 0 à 20 jours (pas 2) et de 0 à 140 (pas 20) en ordonnée, pour esquisser la courbe de N'.
```
