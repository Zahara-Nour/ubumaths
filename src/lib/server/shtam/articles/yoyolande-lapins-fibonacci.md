---
title: Les lapins se multiplient
date: 2027-02-25
author: pile
lede: Tout a commencé par un seul couple, offert à la ville en signe d'amitié. Un an plus tard, les rues en comptent 144. Les habitants s'inquiètent pour l'année prochaine.
---

C'était un cadeau diplomatique. En janvier, un marchand venu d'Italie a offert au Prince Bougrelas un couple de jeunes lapins. Il a précisé leurs habitudes : « Un couple devient adulte en un mois. Ensuite, chaque mois, il donne naissance à un nouveau couple. Et ces lapins ne meurent jamais. » Le Prince a remercié poliment.

Le Prince a tenu un registre. Le premier mois, il y avait un jeune couple. Le deuxième mois, il était devenu adulte : toujours un couple. Le troisième mois, il a eu des petits : deux couples, un adulte et un jeune. Le quatrième mois, l'adulte a eu de nouveaux petits et le jeune est devenu adulte : trois couples. Le cinquième mois, les deux adultes ont eu chacun des petits : cinq couples. Le sixième mois, huit couples se disputaient déjà les carottes du potager royal. Au douzième mois, 144 couples occupaient les rues de Sinusborg. Le Prince a tenté de les recenser, mais chaque fois qu'il terminait, il fallait recommencer.

Un conseiller a relu le registre et compris la règle : « Chaque mois, on retrouve tous les couples du mois précédent, puisqu'aucun ne meurt. S'y ajoutent les nouveau-nés, un par couple adulte. Or les adultes, ce sont tous les couples qui existaient déjà il y a deux mois. Le nombre de couples est donc la somme des deux mois précédents. Ces lapins ne se multiplient pas, Votre Altesse : ils s'additionnent. » Le Prince a fait le calcul pour l'année suivante : 46 368 couples. Il a pâli, puis il a fait évacuer le palais.

Mère Ubu a proposé de débarrasser la ville des lapins, pour en faire des pâtés. Elle demande à être payée pour chaque couple emporté. Le marchand italien, joint par le Shtam, s'est dit « très surpris par ce succès ». Il avait aussi offert un couple de lapins au Czar Alexis. Le palais d'Hiver n'a pas répondu à nos appels.

## Le vrai du faux

Ce problème a été posé en 1202 par le mathématicien italien **Fibonacci**, dans son _Livre du calcul_. Le nombre de couples suit la **suite de Fibonacci** :

$1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34,\ 55,\ 89,\ 144,\ \ldots$

- Chaque terme est la **somme des deux précédents** : $u_{n+2} = u_{n+1} + u_n$. Au douzième terme, on trouve bien 144, et au vingt-quatrième, 46 368.

![Le registre du Prince : mois 1, un jeune couple ; mois 2, un adulte ; mois 3, un adulte et un jeune ; mois 4, deux adultes et un jeune ; mois 5, trois adultes et deux jeunes ; mois 6, cinq adultes et trois jeunes. Chaque total est la somme des deux précédents.](/shtam/lapins-registre.svg){size=large}

- La suite croît de plus en plus vite : le quotient de deux termes consécutifs se rapproche du **nombre d'or**, environ $1{,}618$.
- **Dans la nature** : une pomme de pin a souvent 8 spirales dans un sens et 13 dans l'autre, un tournesol 34 et 55. Ce sont chaque fois deux termes consécutifs de la suite.
- **Son histoire** : Fibonacci s'appelait en réalité Léonard de Pise. Son _Livre du calcul_ a surtout fait connaître en Europe les **chiffres indo-arabes**, ceux que nous utilisons aujourd'hui. La suite était pourtant connue bien avant lui en **Inde**, où des savants s'en servaient pour compter les rythmes possibles des poèmes. Elle n'a reçu le nom de Fibonacci qu'au XIXᵉ siècle, de la part du mathématicien **Édouard Lucas**.
- **Les vrais lapins** ne se reproduisent pas tout à fait ainsi, mais ils peuvent proliférer aussi vite : en 1859, vingt-quatre lapins ont été lâchés en Australie, et soixante ans plus tard, ils se comptaient par centaines de millions.
- **Ce qui arrête l'explosion** : en 1838, **Pierre-François Verhulst** propose un modèle plus réaliste, la **suite logistique**. La croissance y ralentit à mesure que la population approche du nombre maximal que le territoire peut nourrir, et la population se stabilise au lieu d'exploser. En 1976, **Robert May** a montré que ce modèle très simple, appliqué année après année, peut aussi produire des populations qui oscillent, voire varient de façon imprévisible : c'est l'une des premières découvertes du **chaos**.

![Sur 24 mois, la suite de Fibonacci explose (46 368 couples au 24ᵉ mois), tandis que la suite logistique démarre de la même façon puis se stabilise autour de 1 000 couples, ce que le territoire peut nourrir.](/shtam/lapins-croissances.svg){size=large}
