---
title: Ça ne tombe pas pile
date: 2027-03-01
author: cotice
lede: Le Cheval à Phynances soupçonnait la pièce officielle de préférer Face. Il l'a fait lancer 10 000 fois. Elle n'a rien avoué.
---

Le gouverneur de Pifométrie, le Cheval à Phynances, en était certain : la pièce officielle de la Province avait une préférence pour Face. Pour le prouver, il a ordonné une expérience solennelle : 10 000 lancers, sous contrôle d'huissier, au Grand Tripot de Bonneteau-sur-Vistule.

L'expérience a duré une semaine. Un Palotin lançait, un autre notait, un troisième remplaçait les deux premiers quand ils s'endormaient. Au bout de 10 000 lancers, l'huissier a lu le résultat : 4 987 Pile et 5 013 Face. Une fréquence de Face de 50,13 %. « Presque exactement une chance sur deux », a conclu l'huissier.

Le Cheval à Phynances a frappé le sol de son sabot. « Vingt-six Face de plus que de Pile ! La preuve est faite. » Les statisticiens de l'Académie ont tenté de lui expliquer qu'un tel écart était parfaitement normal, et qu'il aurait été plus suspect de trouver exactement 5 000. Le Cheval a henni, ce qui a été interprété comme une demande de 10 000 lancers supplémentaires.

L'expérience a repris. Les Palotins ont demandé une prime. La pièce, elle, a demandé une pause.

## Le vrai du faux

C'est la **loi des grands nombres** : plus on répète une expérience aléatoire, plus la **fréquence** observée se rapproche de la **probabilité**.

- Sur 10 lancers, on peut facilement obtenir 7 Face (70 %). Sur 10 000 lancers d'une pièce équilibrée, la fréquence de Face est **dans 95 % des cas** entre 49 % et 51 %.
- **L'intervalle de fluctuation** : quand on connaît la probabilité ~p~, on sait où tombera la fréquence dans 95 % des cas, entre $p - \frac{1}{\sqrt{n}}$ et $p + \frac{1}{\sqrt{n}}$, où ~n~ est le nombre de lancers. Pour $n = 10\,000$, on a $\frac{1}{\sqrt{n}} = 0{,}01$ : la fréquence tombe entre 49 % et 51 %.

![La fréquence de Face au fil de 10 000 lancers simulés : elle s'écarte beaucoup de 50 % au début, puis reste dans l'intervalle de fluctuation, qui se resserre, et finit à 50,13 %.](/shtam/pile-face-frequence.svg){size=large}

- **L'intervalle de confiance** fait le chemin inverse : à partir de la fréquence observée, il estime la probabilité inconnue. Avec 50,13 % de Face sur 10 000 lancers, la probabilité de Face se situe, avec un niveau de confiance de 95 %, entre 49,13 % et 51,13 %. Cet intervalle contient 50 % : l'expérience ne prouve pas que la pièce triche.
- Mais l'**écart** entre le nombre de Pile et de Face, lui, ne disparaît pas : 26 d'écart sur 10 000 lancers, c'est tout à fait normal. Il grandit même en moyenne comme la racine carrée du nombre de lancers : sur un million de lancers, la fréquence reste presque toujours entre 49,9 % et 50,1 %, mais l'écart se compte souvent en centaines, voire en milliers. Quant à obtenir exactement 5 000 Pile et 5 000 Face, il n'y a qu'environ **0,8 %** de chances.

![Le nombre de Face moins le nombre de Pile au fil des mêmes lancers : la zone habituelle s'élargit avec le nombre de lancers, et l'écart finit à +26.](/shtam/pile-face-ecart.svg){size=large}

- **L'histoire** : **Jacques Bernoulli** démontre la loi, publiée en 1713 après sa mort. **Buffon** lance une pièce 4 040 fois et obtient 2 048 Face (50,7 %). **Karl Pearson** la lance 24 000 fois et obtient 12 012 Face (50,05 %). Pendant la Seconde Guerre mondiale, **John Kerrich**, prisonnier, fait exactement l'expérience du Cheval : 10 000 lancers, et 5 067 Face.
- C'est grâce à cette loi qu'on peut **estimer** une probabilité inconnue par l'expérience, en répétant un grand nombre de fois.
