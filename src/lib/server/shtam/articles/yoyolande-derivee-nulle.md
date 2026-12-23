---
title: Mère Ubu atteint des sommets
date: 2027-02-22
author: merdranpo
lede: Mère Ubu augmente le péage du pont de Sinusborg d'une gidouille chaque semaine. Chaque semaine, la hausse rapporte un peu moins.
---

Le pont de Sinusborg est le seul passage sur la rivière. Mille passants le traversent chaque jour, pour un péage de 10 gidouilles. La recette du jour est donc de 10 000 gidouilles. Mère Ubu a trouvé que c'était peu, et elle a décidé d'augmenter le péage d'une gidouille chaque semaine.

À chaque hausse, cinquante passants renoncent au pont et prennent la barque du passeur. La première semaine, la recette est passée à 10 450 gidouilles, soit 450 de plus. La deuxième, 350 de plus. La troisième, 250, puis 150, puis 50 seulement. Mère Ubu a accusé le percepteur de paresse : « Plus le péage monte, moins tu rapportes ! »

Le Prince Bougrelas, gouverneur de la province, a tenté de lui expliquer qu'à 15 gidouilles, elle était au sommet : une gidouille de plus ou de moins n'y change presque rien. Mère Ubu a fait passer le péage à 16 gidouilles. La recette a baissé de 50.

Elle a continué jusqu'à 20 gidouilles. La recette est revenue à 10 000 gidouilles, comme au premier jour, mais avec deux fois moins de passants. Mère Ubu s'en est félicitée : « Je gagne autant, et le pont s'use deux fois moins. » Elle compte donc doubler encore le péage, pour gagner autant sans que personne ne passe.

## Le vrai du faux

La **dérivée** d'une fonction mesure sa **pente** : positive quand la fonction monte, négative quand elle descend. Au sommet d'une courbe, la pente est nulle.

- **La recette du pont** : pour un péage de ~p~ gidouilles, il passe $1\,500 - 50p$ personnes par jour, et la recette vaut $R(p) = p \times (1\,500 - 50p)$.

| Péage   | 10     | 11     | 12     | 13     | 14     | **15**     | 16     | 20     |
| ------- | ------ | ------ | ------ | ------ | ------ | ---------- | ------ | ------ |
| Recette | 10 000 | 10 450 | 10 800 | 11 050 | 11 200 | **11 250** | 11 200 | 10 000 |

![La courbe de la recette selon le péage : elle monte, atteint son sommet à 15 gidouilles (11 250 par jour), où la tangente est horizontale, puis redescend ; à 10 et à 20 gidouilles, la recette est la même.](/shtam/peage-recette.svg){size=large}

- Les gains (+450, +350, +250, +150, +50) **diminuent jusqu'à s'annuler** : c'est la pente qui tend vers zéro. Sa dérivée $R'(p) = 1\,500 - 100p$ s'annule pour $p = 15$ : c'est le péage qui rapporte le plus.

![Le gain de recette de chaque hausse d'une gidouille : +450, +350, +250, +150, +50, puis −50, −150, −250, −350, −450.](/shtam/peage-gains.svg){size=large}

- La courbe est **symétrique** autour de 15 : être 5 gidouilles en dessous ou 5 au-dessus rapporte autant. C'est pourquoi la recette à 20 gidouilles est la même qu'à 10.
- Au sommet, la courbe est **plate** : un petit pas à gauche ou à droite ne change presque rien. C'est ainsi qu'on cherche un maximum : on résout $R'(p) = 0$, puis on vérifie que la dérivée passe du positif au négatif.
- **L'histoire** : en 1613, pour ses noces, **Johannes Kepler** achète du vin en tonneaux et s'étonne de la façon dont le marchand les mesure. Il étudie alors la forme de tonneau qui contient le plus, et remarque qu'**autour du meilleur tonneau, les changements deviennent imperceptibles**. Vingt ans plus tard, **Pierre de Fermat** en fait une méthode pour trouver les maximums.
- **Attention** : une dérivée nulle ne veut pas toujours dire sommet. Pour $f(x) = x^3$, on a $f'(0) = 0$, mais la courbe continue de monter.
