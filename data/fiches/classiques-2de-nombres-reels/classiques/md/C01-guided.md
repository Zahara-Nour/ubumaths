D'après le théorème de Pythagore, la diagonale d'un carré de côté ~1~ mesure $\sqrt{2}$. La calculatrice affiche $1.414213562$. Ce nombre est-il égal à une fraction ?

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

Un nombre est **rationnel** s'il peut s'écrire $\dfrac{p}{q}$, où ~p~ et ~q~ sont deux entiers et $q\neq0$. Sinon, il est **irrationnel**. La somme et la différence de deux nombres rationnels sont des nombres rationnels.

Pour **raisonner par l'absurde**, on suppose le contraire de ce que l'on veut démontrer, puis on arrive à une contradiction.

1. Carrés pairs et carrés impairs. Soit ~n~ un entier naturel.
   a. On suppose que ~n~ est impair : ~n=2k+1~, où ~k~ est un entier. Montrer que ~n^2~ est impair.
   b. En déduire, par l'absurde, que si ~n^2~ est pair, alors ~n~ est pair.
2. La preuve. On suppose que $\sqrt{2}$ est rationnel : $\sqrt{2}=\dfrac{p}{q}$, où ~p~ et ~q~ sont des entiers strictement positifs et où la fraction est irréductible.
   a. Montrer que ~p^2=2q^2~. En déduire que ~p~ est pair.
   b. On écrit ~p=2k~, où ~k~ est un entier. Montrer que ~q~ est pair.
   c. Pourquoi est-ce une contradiction ? Conclure.
3. D'autres nombres irrationnels.
   a. Démontrer par l'absurde que $1+\sqrt{2}$ est irrationnel.
   b. Soit ~r~ un nombre rationnel. Démontrer que $r+\sqrt{2}$ est irrationnel.
   c. Léa affirme : « La somme de deux nombres irrationnels est toujours un nombre irrationnel. » À l'aide des nombres $3-\sqrt{2}$ et $\sqrt{2}$, montrer qu'elle se trompe.
4. Le nombre $\sqrt{3}$. Un entier naturel qui n'est pas un multiple de ~3~ s'écrit ~3k+1~ ou ~3k+2~, où ~k~ est un entier.
   a. Montrer que le carré d'un tel entier n'est pas un multiple de ~3~.
   b. En déduire que si ~n^2~ est un multiple de ~3~, alors ~n~ est un multiple de ~3~.
   c. Démontrer que $\sqrt{3}$ est irrationnel, en suivant les étapes de la question 2).
5. Pourtant, $\sqrt{4}$ est rationnel, car $\sqrt{4}=2$. On essaie la même démarche en partant de $\sqrt{4}=\dfrac{p}{q}$. À quelle étape la preuve échoue-t-elle ? Justifier par un contre-exemple.
