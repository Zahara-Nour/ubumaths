*Cet exercice est un questionnaire à choix multiples. Pour chacune des questions suivantes, une seule des quatre réponses proposées est exacte. Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée. Une réponse fausse, une absence de réponse, ou une réponse multiple, ne rapporte ni n'enlève de point.*

**L'énoncé ci-dessous est commun aux questions 1 et 2.**

Les $200$ adhérents d'un club sont des filles ou des garçons. Ces adhérents pratiquent l'aviron ou le basket selon la répartition figurant dans le tableau ci-dessous.

| | Aviron | Basket | Total |
|---|:---:|:---:|:---:|
| **Filles** | $25$ | $80$ | $105$ |
| **Garçons** | $50$ | $45$ | $95$ |
| **Total** | $75$ | $125$ | $200$ |

On choisit un adhérent au hasard et on considère les évènements suivants :

- $F$ : l'adhérent est une fille ;
- $A$ : l'adhérent pratique l'aviron.

1. La probabilité de $F$ sachant $A$ est égale à :
   1. $\dfrac{25}{100}$
   2. $\dfrac{25}{75}$
   3. $\dfrac{25}{105}$
   4. $\dfrac{75}{105}$
2. La probabilité de l'évènement $A\cup F$ est égale à :
   1. $\dfrac{9}{10}$
   2. $\dfrac{1}{8}$
   3. $\dfrac{31}{40}$
   4. $\dfrac{5}{36}$

**L'énoncé ci-dessous est commun aux questions 3 et 4.**

Pour se rendre à son travail, Albert peut utiliser au choix le bus ou le train.

```figure
fenetre: -4.6 ; 4.6 ; -2.1 ; 2.1
taille: moyenne
description: Schéma des deux trajets possibles. À gauche, une case Maison ; à droite, une case Travail. Un chemin fléché passe par la case BUS, en haut, et un autre par la case TRAIN, en bas.
---
b1 = polygone(point(-4.3, -0.4, visible=faux), point(-1.9, -0.4, visible=faux), point(-1.9, 0.4, visible=faux), point(-4.3, 0.4, visible=faux))
texte(-3.1, 0, "Maison")
b2 = polygone(point(1.9, -0.4, visible=faux), point(4.3, -0.4, visible=faux), point(4.3, 0.4, visible=faux), point(1.9, 0.4, visible=faux))
texte(3.1, 0, "Travail")
b3 = polygone(point(-0.9, 1.1, visible=faux), point(0.9, 1.1, visible=faux), point(0.9, 1.9, visible=faux), point(-0.9, 1.9, visible=faux))
texte(0, 1.5, "BUS")
b4 = polygone(point(-0.9, -1.9, visible=faux), point(0.9, -1.9, visible=faux), point(0.9, -1.1, visible=faux), point(-0.9, -1.1, visible=faux))
texte(0, -1.5, "TRAIN")
pour k de 0 a 14:
    u = k / 15
    v = (k + 1) / 15
    c0 = segment(point(-3 + 2.1 * u^2, 0.4 + 1.1 * (2 * u - u^2), visible=faux), point(-3 + 2.1 * v^2, 0.4 + 1.1 * (2 * v - v^2), visible=faux), epaisseur=3)
    c1 = segment(point(3 - 2.1 * u^2, 0.4 + 1.1 * (2 * u - u^2), visible=faux), point(3 - 2.1 * v^2, 0.4 + 1.1 * (2 * v - v^2), visible=faux), epaisseur=3)
    c2 = segment(point(-3 + 2.1 * u^2, -0.4 - 1.1 * (2 * u - u^2), visible=faux), point(-3 + 2.1 * v^2, -0.4 - 1.1 * (2 * v - v^2), visible=faux), epaisseur=3)
    c3 = segment(point(3 - 2.1 * u^2, -0.4 - 1.1 * (2 * u - u^2), visible=faux), point(3 - 2.1 * v^2, -0.4 - 1.1 * (2 * v - v^2), visible=faux), epaisseur=3)
p1 = polygone(point(3, 0.4, visible=faux), point(2.72, 0.85, visible=faux), point(3.24, 0.85, visible=faux), couleur="noir", remplissage="noir", opacite_fond=1)
p2 = polygone(point(3, -0.4, visible=faux), point(2.72, -0.85, visible=faux), point(3.24, -0.85, visible=faux), couleur="noir", remplissage="noir", opacite_fond=1)
```

La probabilité que le bus soit en panne est égale à $b$.

La probabilité que le train soit en panne est égale à $t$.

Les pannes de bus et de train surviennent de façon indépendante.

3. La probabilité $p_1$ que le bus ou le train soient en panne est égale à :
   1. $p_1=bt$
   2. $p_1=1-bt$
   3. $p_1=b+t$
   4. $p_1=b+t-bt$
4. La probabilité $p_2$ que Albert puisse se rendre à son travail est égale à :
   1. $p_2=bt$
   2. $p_2=1-bt$
   3. $p_2=b+t$
   4. $p_2=b+t-bt$
5. On considère une pièce de monnaie pour laquelle la probabilité d'obtenir FACE est égale à $x$. On lance la pièce $n$ fois. Les lancers sont indépendants.

   La probabilité $p$ d'obtenir au moins une fois FACE sur les $n$ lancers est égale à :
   1. $p=x^n$
   2. $p=(1-x)^n$
   3. $p=1-x^n$
   4. $p=1-(1-x)^n$
