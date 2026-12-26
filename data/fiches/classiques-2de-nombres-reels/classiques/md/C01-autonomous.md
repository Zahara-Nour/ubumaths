D'après le théorème de Pythagore, la diagonale d'un carré de côté ~1~ mesure $\sqrt{2}$. Ce nombre est-il égal à une fraction ? On va répondre en observant seulement le dernier chiffre des nombres entiers.

```figure
fenetre: -0.5 ; 1.4 ; -0.35 ; 1.2
taille: petite
description: Un carré de côté 1 et l'une de ses diagonales.
---
P = point(0, 0, visible=faux)
Q = point(1, 0, visible=faux)
R = point(1, 1, visible=faux)
S = point(0, 1, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(P, R, couleur="orange", epaisseur=2)
angle(P, Q, R, marque="carre", couleur="bleu")
texte(0.5, -0.17, "1")
texte(1.14, 0.5, "1")
```

Un nombre est **rationnel** s'il peut s'écrire $\dfrac{p}{q}$, où ~p~ et ~q~ sont deux entiers et $q\neq0$. Sinon, il est **irrationnel**. La somme, la différence, le produit et le quotient de deux nombres rationnels sont des nombres rationnels (on ne divise pas par ~0~).

Le chiffre des unités d'un produit ne dépend que du chiffre des unités de chaque facteur. Par exemple, $27\times34$ se termine par ~8~, comme $7\times4$.

1. Quels peuvent être les chiffres des unités du carré d'un entier naturel ? et du double du carré d'un entier naturel ?
2. On suppose que $\sqrt{2}=\dfrac{p}{q}$, où ~p~ et ~q~ sont des entiers strictement positifs et où la fraction est irréductible. En comparant les chiffres des unités de ~p^2~ et de ~2q^2~, trouver une contradiction. Conclure.
3. Soit ~a~ et ~b~ deux nombres rationnels.
   a. On suppose que $a+b\sqrt{2}=0$. Montrer que ~a=0~ et ~b=0~.
   b. En déduire tous les nombres rationnels ~a~ et ~b~ tels que $a+b\sqrt{2}=5-3\sqrt{2}$.
