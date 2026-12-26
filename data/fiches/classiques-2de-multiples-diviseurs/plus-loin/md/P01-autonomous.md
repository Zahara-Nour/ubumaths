Il y a plus de deux mille ans, Euclide a décrit une méthode très rapide pour trouver le plus grand diviseur commun de deux nombres.

**Un outil nouveau : le PGCD.** Le **PGCD** de deux entiers naturels non nuls est leur plus grand diviseur commun. *Exemple.* Les diviseurs de ~12~ sont ~1~, ~2~, ~3~, ~4~, ~6~ et ~12~ ; ceux de ~18~ sont ~1~, ~2~, ~3~, ~6~, ~9~ et ~18~. Les diviseurs communs sont ~1~, ~2~, ~3~ et ~6~, donc le PGCD de ~12~ et de ~18~ est ~6~. De plus, ~0~ est un multiple de tous les entiers. Les diviseurs communs de ~a~ et de ~0~ sont donc ceux de ~a~ : le PGCD de ~a~ et de ~0~ est ~a~.

**L'algorithme d'Euclide.** On divise ~a~ par ~b~, puis on remplace ~a~ et ~b~ par ~b~ et le reste ~r~. On recommence jusqu'à trouver un reste nul. Le PGCD est le dernier reste non nul (ou ~b~ si le premier reste est déjà nul). *Exemple.* Pour ~84~ et ~60~ :

$$\begin{align*} 84 &= 1\times60+24 \\ 60 &= 2\times24+12 \\ 24 &= 2\times12+0 \end{align*}$$

Le PGCD de ~84~ et de ~60~ est ~12~. Sur la figure, on découpe un rectangle de ~84~ sur ~60~ en traçant à chaque fois le plus grand carré possible : un carré de côté ~60~, deux de côté ~24~, puis deux de côté ~12~.

```figure
fenetre: -1 ; 9 ; -0.9 ; 6.4
description: Un rectangle de 84 sur 60 découpé en carrés : un grand carré à gauche, puis deux carrés moyens l'un sur l'autre en bas à droite, puis deux petits carrés côte à côte en haut à droite.
---
polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 6, visible=faux), point(0, 6, visible=faux), couleur="bleu", remplissage="bleu")
polygone(point(6, 0, visible=faux), point(8.4, 0, visible=faux), point(8.4, 2.4, visible=faux), point(6, 2.4, visible=faux), couleur="orange", remplissage="orange")
polygone(point(6, 2.4, visible=faux), point(8.4, 2.4, visible=faux), point(8.4, 4.8, visible=faux), point(6, 4.8, visible=faux), couleur="orange", remplissage="orange")
polygone(point(6, 4.8, visible=faux), point(7.2, 4.8, visible=faux), point(7.2, 6, visible=faux), point(6, 6, visible=faux), couleur="vert", remplissage="vert")
polygone(point(7.2, 4.8, visible=faux), point(8.4, 4.8, visible=faux), point(8.4, 6, visible=faux), point(7.2, 6, visible=faux), couleur="vert", remplissage="vert")
texte(4.2, -0.45, "84", couleur="noir")
texte(-0.5, 3, "60", couleur="noir")
```

1. Soit ~a~ et ~b~ deux entiers naturels non nuls, et ~a=bq+r~ la division euclidienne de ~a~ par ~b~. Démontrer que les diviseurs communs de ~a~ et de ~b~ sont exactement ceux de ~b~ et de ~r~. Que peut-on en déduire pour les PGCD ?
2. Calculer le PGCD de ~1071~ et de ~462~ par l'algorithme d'Euclide. Expliquer pourquoi l'algorithme s'arrête toujours, quels que soient les deux entiers de départ, et pourquoi le nombre obtenu est bien le PGCD.
3. Simplifier $\dfrac{462}{1071}$ en une seule fois. Démontrer que, si on divise le numérateur et le dénominateur d'une fraction par leur PGCD, la fraction obtenue est toujours irréductible.
4. On dispose de deux seaux sans graduation et d'un robinet. On peut remplir un seau, le vider, ou verser un seau dans l'autre jusqu'à ce que le premier soit vide ou que le second soit plein. Avec des seaux de ~5~ L et ~3~ L, comment obtenir exactement ~1~ L ? Avec des seaux de ~9~ L et ~6~ L, peut-on obtenir exactement ~4~ L dans un seau ? Justifier.
