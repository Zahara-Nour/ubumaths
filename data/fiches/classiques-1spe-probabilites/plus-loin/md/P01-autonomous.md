Une planche de Galton est une planche verticale plantée de clous. On lâche une bille en haut. À chaque rangée, elle heurte un clou, puis rebondit à gauche ou à droite, avec la probabilité $\dfrac{1}{2}$ de chaque côté, indépendamment des rebonds précédents. Après ~n~ rangées, elle tombe dans l'une des cases, numérotées de ~0~ à ~n~ de gauche à droite. Où la bille a-t-elle le plus de chances de tomber ?

```figure
fenetre: -3 ; 3 ; -0.5 ; 5.1
description: Planche de Galton à 4 rangées de clous : 1 clou en haut, puis 2, 3 et 4 clous. En bas, 5 cases numérotées de 0 à 4, de gauche à droite. Un trajet orange rebondit à droite, à gauche, à droite, puis à droite, et finit dans la case 3.
---
C1 = point(0, 4, etiquette="aucune", couleur="noir")
C2 = point(-0.5, 3.2, etiquette="aucune", couleur="noir")
C3 = point(0.5, 3.2, etiquette="aucune", couleur="noir")
C4 = point(-1, 2.4, etiquette="aucune", couleur="noir")
C5 = point(0, 2.4, etiquette="aucune", couleur="noir")
C6 = point(1, 2.4, etiquette="aucune", couleur="noir")
C7 = point(-1.5, 1.6, etiquette="aucune", couleur="noir")
C8 = point(-0.5, 1.6, etiquette="aucune", couleur="noir")
C9 = point(0.5, 1.6, etiquette="aucune", couleur="noir")
C10 = point(1.5, 1.6, etiquette="aucune", couleur="noir")
segment(point(-2.5, 0, visible=faux), point(2.5, 0, visible=faux), couleur="noir")
segment(point(-2.5, 0, visible=faux), point(-2.5, 1.1, visible=faux), couleur="noir")
segment(point(-1.5, 0, visible=faux), point(-1.5, 1.1, visible=faux), couleur="noir")
segment(point(-0.5, 0, visible=faux), point(-0.5, 1.1, visible=faux), couleur="noir")
segment(point(0.5, 0, visible=faux), point(0.5, 1.1, visible=faux), couleur="noir")
segment(point(1.5, 0, visible=faux), point(1.5, 1.1, visible=faux), couleur="noir")
segment(point(2.5, 0, visible=faux), point(2.5, 1.1, visible=faux), couleur="noir")
segment(point(0, 4.9, visible=faux), point(0, 4.14, visible=faux), couleur="orange", epaisseur=2)
segment(point(0, 4.14, visible=faux), point(0.5, 3.34, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.5, 3.34, visible=faux), point(0, 2.54, visible=faux), couleur="orange", epaisseur=2)
segment(point(0, 2.54, visible=faux), point(0.5, 1.74, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.5, 1.74, visible=faux), point(1, 0.9, visible=faux), couleur="orange", epaisseur=2)
segment(point(1, 0.9, visible=faux), point(1, 0.3, visible=faux), couleur="orange", epaisseur=2)
texte(-2, -0.25, "0", couleur="noir")
texte(-1, -0.25, "1", couleur="noir")
texte(0, -0.25, "2", couleur="noir")
texte(1, -0.25, "3", couleur="noir")
texte(2, -0.25, "4", couleur="noir")
```

On note ~X~ le nombre de rebonds à droite. Le trajet orange, « droite, gauche, droite, droite », se note DGDD : il a ~3~ rebonds à droite et finit dans la case ~3~. De même, ~X~ est toujours le numéro de la case, car chaque rebond à droite fait avancer d'une case de plus vers la droite.

**Un outil nouveau.** Le nombre de trajets de ~n~ rebonds, dont exactement ~k~ à droite, se note $\dbinom{n}{k}$ et se lit « ~k~ parmi ~n~ ». *Exemple.* Les trajets de ~2~ rebonds sont GG, GD, DG et DD. Deux d'entre eux ont exactement un rebond à droite, donc $\dbinom{2}{1}=2$. De même, $\dbinom{2}{0}=1$ (GG) et $\dbinom{2}{2}=1$ (DD).

On range ces nombres dans un tableau, le **triangle de Pascal** : $\dbinom{n}{k}$ est écrit sur la ligne ~n~, dans la colonne ~k~.

| $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ |
| --- | --- | --- | --- | --- |
| $1$ | $1$ | $1$ | | |
| $2$ | $1$ | $2$ | $1$ | |
| $3$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

1. Entraînement. Écrire la liste des trajets de ~3~ rebonds et compléter la ligne ~3~ du triangle. Donner, pour tout entier ~n>=1~, les valeurs de $\dbinom{n}{0}$ et de $\dbinom{n}{n}$.
2. En distinguant les trajets selon leur dernier rebond, démontrer que, pour $n\geqslant2$ et $1\leqslant k\leqslant n-1$ :

   $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   En déduire les lignes ~4~ à ~8~ du triangle.
3. On rappelle que, pour des épreuves indépendantes, on multiplie les probabilités le long d'un chemin. Exprimer $P(X=k)$ en fonction de ~n~ et de ~k~. Pour ~n=8~, calculer $P(X=4)$ et $P(3\leqslant X\leqslant5)$, représenter la loi de ~X~ par un diagramme en barres, et prévoir le nombre de billes dans la case du milieu quand on en lâche ~1000~. En écrivant ~X~ comme une somme de variables aléatoires égales à ~0~ ou à ~1~, exprimer $E(X)$ en fonction de ~n~.
4. On penche la planche : la bille rebondit maintenant à droite avec la probabilité ~p~, où ~0<p<1~. Démontrer que :

   $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

   On dit que ~X~ suit la **loi binomiale** de paramètres ~n~ et ~p~ ; on l'étudie en Terminale. Donner cette loi et son espérance pour ~n=4~ et ~p=0.6~. Écrire une fonction Python `planche(n, p, b)` qui simule la chute de ~b~ billes et renvoie la liste des nombres de billes dans chaque case. On rappelle que `random()` renvoie un nombre au hasard entre ~0~ et ~1~, et que `[0] * (n + 1)` crée une liste de ~n+1~ zéros.
