Ce problème vient d'un livre chinois du Ve siècle, écrit par Zhang Qiujian. Un coq vaut ~5~ pièces, une poule ~3~ pièces, et trois poussins ~1~ pièce. Les poussins se vendent par trois. Avec exactement ~100~ pièces, on achète exactement ~100~ volailles. Combien de coqs, de poules et de poussins achète-t-on ? Un de ces nombres peut être nul.

**Une idée nouvelle.** Il y a trois inconnues, mais seulement deux équations. On élimine une inconnue, puis on se sert du fait que les nombres cherchés sont **entiers**.

*Exemple.* On achète ~10~ fruits pour ~22~ pièces : ~a~ mangues à ~4~ pièces l'une, ~b~ pommes à ~3~ pièces l'une et ~c~ prunes à ~1~ pièce l'une. Les nombres ~a~, ~b~ et ~c~ sont des entiers naturels, avec ~a+b+c=10~ et ~4a+3b+c=22~.

**Étape 1 : éliminer une inconnue.** La première équation donne ~c=10-a-b~. On remplace ~c~ dans la seconde :

$$\begin{align*} 4a+3b+(10-a-b) &= 22 \\ 3a+2b &= 12 \end{align*}$$

**Étape 2 : se servir des entiers.** On a ~3a=12-2b=2(6-b)~, donc ~3a~ est un multiple de ~2~. Le nombre ~2a~ aussi, et il ne diffère de ~3a~ que de ~a~. Or ~a=3a-2a~ : c'est la différence de deux multiples de ~2~, donc ~a~ est un multiple de ~2~.

**Étape 3 : essayer les valeurs possibles.** Comme $b\geqslant0$, on a $3a\leqslant12$, donc $a\leqslant4$. Il reste ~a=0~, ~a=2~ ou ~a=4~. On calcule ~b~, puis ~c~ :

| $a$ | $b$ | $c$ |
| --- | --- | --- |
| $0$ | $6$ | $4$ |
| $2$ | $3$ | $5$ |
| $4$ | $0$ | $6$ |

On vérifie chaque ligne dans les deux équations de départ : il y a trois solutions.

1. On note ~x~ le nombre de coqs, ~y~ le nombre de poules et ~z~ le nombre de poussins. Écrire deux équations, puis montrer que ~7x+4y=100~.
2. Trouver toutes les solutions du problème des cent volailles, et démontrer qu'il n'y en a pas d'autres. Combien y en a-t-il avec au moins un coq ?
3. Un bœuf vaut ~10~ pièces, un cochon ~3~ pièces, et deux moutons ~1~ pièce. Les moutons se vendent par deux. Avec exactement ~100~ pièces, on achète exactement ~100~ animaux : ~u~ bœufs, ~v~ cochons et ~w~ moutons. Trouver toutes les solutions. Combien y en a-t-il avec au moins un animal de chaque sorte ?
4. On colle des timbres sur une lettre pour obtenir un montant exact.
   a. Avec seulement des timbres à ~6~ centimes et à ~9~ centimes, peut-on obtenir ~100~ centimes ? Justifier.
   b. Avec seulement des timbres à ~3~ centimes et à ~5~ centimes, quels montants entiers, à partir de ~1~ centime, sont impossibles ? Démontrer que la liste est complète. On pourra chercher trois montants possibles qui se suivent, puis ajouter des timbres à ~3~ centimes.
