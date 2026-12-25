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

On note ~X~ le nombre de rebonds à droite de la bille.

1. Comprendre la planche.
   a. Le trajet orange de la figure est « droite, gauche, droite, droite », noté DGDD. Donner la valeur de ~X~ et le numéro de la case pour ce trajet, puis pour le trajet GGDG.
   b. Expliquer pourquoi ~X~ est toujours égal au numéro de la case où tombe la bille.
   c. On rappelle que, pour des épreuves indépendantes, on multiplie les probabilités le long d'un chemin. Quelle est la probabilité d'un trajet donné de ~n~ rebonds ?
2. Un outil nouveau : compter les trajets.

   Le nombre de trajets de ~n~ rebonds, dont exactement ~k~ à droite, se note $\dbinom{n}{k}$ et se lit « ~k~ parmi ~n~ » : on choisit la place des ~k~ rebonds à droite parmi les ~n~ rebonds. *Exemple.* Les trajets de ~2~ rebonds sont GG, GD, DG et DD. Deux d'entre eux ont exactement un rebond à droite, donc $\dbinom{2}{1}=2$.

   a. Entraînement. Donner $\dbinom{2}{0}$ et $\dbinom{2}{2}$. Écrire la liste des ~8~ trajets de ~3~ rebonds, puis en déduire $\dbinom{3}{0}$, $\dbinom{3}{1}$, $\dbinom{3}{2}$ et $\dbinom{3}{3}$.
   b. Expliquer pourquoi $\dbinom{n}{0}=1$ et $\dbinom{n}{n}=1$ pour tout entier ~n>=1~.
3. Compter sans faire de liste. Soit ~n~ et ~k~ deux entiers tels que $n\geqslant2$ et $1\leqslant k\leqslant n-1$. On s'intéresse aux trajets de ~n~ rebonds dont ~k~ à droite.
   a. Si le dernier rebond est à droite, combien y a-t-il de rebonds à droite parmi les ~n-1~ premiers ? Et si le dernier rebond est à gauche ?
   b. En déduire que :

      $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   c. On range ces nombres dans un tableau, le **triangle de Pascal** : $\dbinom{n}{k}$ est écrit sur la ligne ~n~, dans la colonne ~k~. D'après la question 3) b), un nombre situé à l'intérieur du triangle est la somme du nombre placé juste au-dessus et de celui qui est à gauche de ce dernier. Compléter les lignes ~3~ et ~4~.

      | $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $1$ | $1$ | | | |
      | $2$ | $1$ | $2$ | $1$ | | |
      | $3$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | |
      | $4$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

4. La loi de ~X~.
   a. Expliquer pourquoi $P(X=k)=\dfrac{1}{2^n}\dbinom{n}{k}$ pour tout entier ~k~ de ~0~ à ~n~.
   b. Donner la loi de ~X~ pour ~n=4~. Quelle est la case la plus probable ?
   c. Prolonger le triangle de Pascal jusqu'à la ligne ~8~. Pour ~n=8~, calculer $P(X=4)$ et $P(3\leqslant X\leqslant5)$.
   d. Représenter la loi de ~X~ pour ~n=8~ par un diagramme en barres. Décrire sa forme.
   e. On lâche ~1000~ billes sur une planche de ~8~ rangées. Combien de billes peut-on s'attendre à trouver dans la case du milieu ?
5. L'espérance de ~X~. Pour chaque rangée ~i~, on note $Y_i$ la variable aléatoire qui vaut ~1~ si le rebond est à droite et ~0~ sinon.
   a. Calculer $E(Y_i)$. Exprimer ~X~ à l'aide de $Y_1$, $Y_2$, …, $Y_n$, et en déduire $E(X)$ en fonction de ~n~.
   b. Vérifier ce résultat pour ~n=4~ avec la loi trouvée à la question 4) b).
6. La planche penchée. La bille rebondit maintenant à droite avec la probabilité ~p~, où ~0<p<1~, et à gauche avec la probabilité ~1-p~.
   a. Pour ~n=4~, exprimer en fonction de ~p~ la probabilité du trajet DGDD, puis celle du trajet GDDD. Que remarque-t-on ?
   b. Démontrer que, pour tout entier ~k~ de ~0~ à ~n~ :

      $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

      On dit que ~X~ suit la **loi binomiale** de paramètres ~n~ et ~p~. On l'étudie en Terminale.

   c. Donner la loi de ~X~ pour ~n=4~ et ~p=0.6~. Calculer $E(X)$ avec cette loi, puis comparer avec $4\times0.6$.
7. Simuler la planche. En Python, `random()` renvoie un nombre au hasard entre ~0~ et ~1~, inférieur à ~p~ avec la probabilité ~p~. L'instruction `[0] * (n + 1)` crée une liste de ~n+1~ zéros. La fonction `bille(n, p)` doit renvoyer le numéro de la case où tombe une bille, et `planche(n, p, b)` la liste des nombres de billes dans chaque case quand on en lâche ~b~. Compléter les pointillés, puis exécuter `planche(8, 0.5, 1000)`. Comparer avec la question 4) e).

   ```python
   from random import random

   def bille(n, p):
       x = 0
       for i in range(n):
           if random() < ......... :
               x = .........
       return x

   def planche(n, p, b):
       cases = [0] * (n + 1)
       for i in range(b):
           x = .........
           cases[x] = cases[x] + 1
       return cases
   ```
