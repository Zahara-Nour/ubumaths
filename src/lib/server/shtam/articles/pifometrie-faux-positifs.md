---
title: Un bilan très positif
date: 2027-03-08
author: giron
lede: Le test repère 99 % des Conjurés. Le Capitaine Bordure a fait arrêter tous les suspects. Il y avait surtout des grand-mères.
---

Pour démasquer les Conjurés qui menacent le trône, le Cabinet a acquis un test révolutionnaire. Son fabricant est formel : il repère 99 % des Conjurés, et ne se trompe qu'une fois sur cent avec un honnête Polonais. « Fiable à 99 % », annonce la brochure. Le Capitaine Bordure a fait tester les 100 000 habitants de Bonneteau-sur-Vistule.

Le test a désigné 1 098 suspects. Ils ont tous été arrêtés et interrogés. Au bout d'une semaine d'enquête, la Garde a dû se rendre à l'évidence : seuls 99 étaient de vrais Conjurés. Les 999 autres étaient des boulangers, des cochers, des grand-mères et un Palotin en congé. « Le test est truqué ! », s'est emporté le Capitaine.

Le fabricant a défendu son produit. « Il a trouvé 99 Conjurés sur 100. Il ne s'est trompé que sur 1 % des innocents. Mais vous avez 99 900 innocents. Un pour cent, ça fait 999 erreurs. » Le Capitaine n'a retenu qu'une chose de l'explication : il y avait 100 Conjurés, et le test en avait laissé passer un. Il le cherche encore.

Les 999 innocents ont été relâchés avec des excuses et un bon pour une tarte. Mère Ubu a fait payer la tarte.

## Le vrai du faux

Un test « fiable à 99 % » peut donner surtout des **faux positifs** quand ce qu'on cherche est **rare**.

- À Bonneteau-sur-Vistule, 100 Conjurés sur 100 000 habitants. Le test détecte 99 des 100 Conjurés. Mais il se trompe aussi sur 1 % des $99\,900$ innocents, soit $999$ faux positifs.
- Parmi les $99 + 999 = 1\,098$ suspects, seuls 99 sont coupables : $\frac{99}{1\,098} \approx 9\,\%$. Un suspect a donc environ **9 chances sur 100** d'être un Conjuré.

![L'arbre des effectifs : 100 000 habitants, dont 100 Conjurés (99 repérés, 1 manqué) et 99 900 innocents (999 accusés à tort, 98 901 laissés en paix) ; parmi les 1 098 suspects, 99 sont coupables.](/shtam/faux-positifs-arbre.svg){size=large}

![Les 1 098 suspects arrêtés, un point chacun : seuls 99 points rouges sont de vrais Conjurés, noyés parmi 999 innocents.](/shtam/faux-positifs-suspects.svg){size=large}

- **Deux questions différentes** : le fabricant annonce $P_C(S) = 0{,}99$, la probabilité d'être déclaré suspect **sachant** qu'on est un Conjuré. Le Capitaine, lui, a besoin de $P_S(C)$, la probabilité d'être un Conjuré **sachant** qu'on a été déclaré suspect. Ce n'est pas du tout la même chose : 99 % d'un côté, 9 % de l'autre. Les confondre est une erreur très répandue.
- **La formule de Bayes** permet de passer de l'une à l'autre : on dit qu'elle **inverse le conditionnement**. Elle s'écrit $P_S(C) = \frac{P(C) \times P_C(S)}{P(S)}$. Ici, un habitant devient suspect de deux façons, en Conjuré repéré ou en innocent accusé à tort : $P(S) = 0{,}001 \times 0{,}99 + 0{,}999 \times 0{,}01 = 0{,}01098$. D'où $P_S(C) = \frac{0{,}001 \times 0{,}99}{0{,}01098} \approx 0{,}09$, soit les 9 % trouvés en comptant.
- **Au tribunal, cette confusion porte un nom : le sophisme du procureur.** Un procureur déclare : « Si l'accusé était innocent, il n'y aurait qu'une chance sur un million que son ADN corresponde à celui retrouvé sur les lieux. Il n'y a donc qu'une chance sur un million qu'il soit innocent. » Il confond la probabilité de l'indice sachant que l'accusé est innocent avec la probabilité que l'accusé soit innocent sachant l'indice. Or, dans un pays de 10 millions d'habitants, une dizaine d'innocents auraient aussi un ADN qui correspond. Sans autre preuve, l'accusé n'est que l'un d'une dizaine de suspects possibles.
- **A priori, a posteriori** : avant le test, la probabilité qu'un habitant soit un Conjuré est $P(C) = 0{,}001$, une chance sur mille. C'est la probabilité **a priori**. Après un test positif, elle passe à $0{,}09$ : c'est la probabilité **a posteriori**. Le test l'a multipliée par 90, mais elle reste faible, parce qu'elle partait de très bas. C'est pourquoi, en médecine, un test positif pour une maladie rare doit être confirmé par un second examen.
- **L'histoire** : le pasteur anglais **Thomas Bayes** a laissé à sa mort la formule qui porte son nom. Elle a été publiée en 1763 par son ami Richard Price.
- **Le piège trompe même les médecins** : en 1978, on a posé un problème du même type à des médecins et à des étudiants en médecine d'un grand hôpital américain. La maladie touchait une personne sur 1 000, et le test se trompait 5 fois sur 100 avec une personne saine. La bonne réponse était environ 2 %. La plupart ont répondu 95 %.
