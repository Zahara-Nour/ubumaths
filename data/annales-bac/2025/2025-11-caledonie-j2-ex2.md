Dans le repère orthonormé $(O\,;\,I,\,J)$ ci-dessous, on a représenté :

- la droite d'équation $y=x$ ;
- la droite d'équation $y=1$ ;
- la droite d'équation $x=1$ ;
- la parabole d'équation $y=x^2$.

```figure
fenetre: -0.7 ; 5.8 ; -0.7 ; 5.6
taille: moyenne
description: Carré OIKJ de côté 1, avec O à l'origine, I sur l'axe des abscisses et J sur l'axe des ordonnées. La diagonale [OK] et la parabole d'équation y = x², qui va aussi de O à K, le partagent en trois zones. ZONE 1 : au-dessus de la diagonale. ZONE 2 : sous la parabole. ZONE 3 : entre la diagonale et la parabole.
---
X1 = point(-0.6, 0, visible=faux)
X2 = point(5.7, 0, visible=faux)
Y1 = point(0, -0.6, visible=faux)
Y2 = point(0, 5.4, visible=faux)
O = point(0, 0, visible=faux)
I = point(5, 0, visible=faux)
K = point(5, 5, visible=faux)
J = point(0, 5, visible=faux)
ax = segment(X1, X2)
ay = segment(Y1, Y2)
c1 = segment(I, K)
c2 = segment(J, K)
c3 = segment(O, K)
pour i de 0 a 24:
  P = point(i/5, i*i/125, visible=faux)
  Q = point((i+1)/5, (i+1)*(i+1)/125, visible=faux)
  p = segment(P, Q)
texte(-0.3, -0.35, "O")
texte(5, -0.35, "I")
texte(5.3, 5, "K")
texte(-0.3, 5, "J")
texte(1.4, 3.2, "ZONE 1")
texte(3.9, 0.9, "ZONE 2")
texte(2.35, 1.75, "ZONE 3")
```

On peut ainsi partager le carré $OIKJ$ en trois zones.

*Les parties **B** et **C** peuvent être traitées indépendamment l'une de l'autre.*

**Partie A**

Démontrer les résultats figurant dans le tableau ci-dessous.

| ZONE | ZONE 1 | ZONE 2 | ZONE 3 |
| --- | --- | --- | --- |
| AIRE | $\dfrac{1}{2}$ | $\dfrac{1}{3}$ | $\dfrac{1}{6}$ |

**Partie B : un premier jeu**

Un joueur lance une fléchette sur le carré ci-dessus. On admet que la probabilité qu'elle tombe sur une zone est égale à l'aire de cette zone. Ainsi, la probabilité que la fléchette tombe sur la ZONE 3 est égale à $\dfrac{1}{6}$.

- Si la fléchette tombe sur la ZONE 3, alors le joueur lance une pièce équilibrée. Si la pièce tombe sur PILE, alors le joueur gagne, sinon il perd.
- Si la fléchette tombe sur une autre zone que la ZONE 3, alors le joueur lance un dé équilibré à six faces. Si le dé tombe sur la FACE 6, alors le joueur gagne, sinon il perd.

On note les évènements suivants :

- $T$ : « la fléchette tombe sur la ZONE 3 » ;
- $G$ : « le joueur gagne ».

1. Représenter la situation par un arbre pondéré.
2. Démontrer que la probabilité de l'évènement $G$ est égale à $\dfrac{2}{9}$.
3. On sait que le joueur a gagné. Quelle est la probabilité que la fléchette soit tombée sur la ZONE 3 ?

**Partie C : un second jeu**

Un joueur, appelé joueur n°1, lance une fléchette sur le carré précédent. Comme dans la partie **B**, on admet que la probabilité que la fléchette tombe sur chacune des zones est égale à l'aire de cette zone.

Le joueur gagne une somme égale, en euros, au numéro de la zone. Par exemple, si la fléchette tombe sur la ZONE **3**, le joueur gagne **3** euros.

On note $X_1$ la variable aléatoire donnant le gain du joueur n°1.

On note respectivement $E(X_1)$ et $V(X_1)$ l'espérance et la variance de la variable aléatoire $X_1$.

1.
   1. Calculer $E(X_1)$.
   2. Montrer que $V(X_1)=\dfrac{5}{9}$.
2. Un joueur n°2 et un joueur n°3 jouent à leur tour, dans les mêmes conditions que le joueur n°1. On admet que les parties de ces trois joueurs sont indépendantes les unes des autres.

   On note $X_2$ et $X_3$ les variables aléatoires donnant les gains des joueurs n°2 et n°3. On note $Y$ la variable aléatoire définie par $Y=X_1+X_2+X_3$.

   1. Déterminer la probabilité que l'on ait $Y=9$.
   2. Calculer $E(Y)$.
   3. Justifier que $V(Y)=\dfrac{5}{3}$.
