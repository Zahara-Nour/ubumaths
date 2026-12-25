On prend un nombre premier ~p~ et un entier $a\geqslant1$. On va démontrer que ~p~ divise toujours $a^p-a$ en comptant des colliers de perles : c'est le **petit théorème de Fermat**.

**Les rangées et les familles.** On dispose de perles de ~a~ couleurs, en quantité illimitée. Une **rangée** de ~p~ perles est un ~p~-uplet de couleurs. Chaque couleur est notée par une lettre : BBO désigne deux perles bleues suivies d'une perle orange. **Décaler** une rangée de ~1~, c'est faire passer sa première perle à la fin ; décaler de ~k~, c'est recommencer ~k~ fois. Décaler de ~p~ redonne la rangée de départ. La **famille** d'une rangée est l'ensemble des rangées que l'on obtient en la décalant. Par exemple, la famille de BBO est formée de BBO, BOB et OBB.

**Les colliers.** On ferme une rangée pour former un collier. Deux rangées donnent le même collier, à une rotation près, quand elles sont dans la même famille. Sur la figure, on lit BBOBO dans le sens des aiguilles d'une montre à partir de la perle du haut, et BOBOB à partir de la suivante.

```figure
fenetre: -2.2 ; 2.2 ; -1.9 ; 2.2
description: Un collier circulaire de 5 perles. Dans le sens des aiguilles d'une montre, à partir du haut : bleu, bleu, orange, bleu, orange, repérées par les lettres B, B, O, B, O.
---
segment(point(0.291, 1.288, visible=faux), point(1.135, 0.675, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.315, 0.121, visible=faux), point(0.993, -0.871, visible=faux), couleur="gris", epaisseur=2)
segment(point(0.522, -1.214, visible=faux), point(-0.522, -1.214, visible=faux), couleur="gris", epaisseur=2)
segment(point(-0.993, -0.871, visible=faux), point(-1.315, 0.121, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.135, 0.675, visible=faux), point(-0.291, 1.288, visible=faux), couleur="gris", epaisseur=2)
cercle(point(0, 1.5, visible=faux), rayon=0.36, couleur="bleu", epaisseur=3)
texte(0, 1.5, "B", couleur="bleu")
cercle(point(1.427, 0.464, visible=faux), rayon=0.36, couleur="bleu", epaisseur=3)
texte(1.427, 0.464, "B", couleur="bleu")
cercle(point(0.882, -1.214, visible=faux), rayon=0.36, couleur="orange", epaisseur=3)
texte(0.882, -1.214, "O", couleur="orange")
cercle(point(-0.882, -1.214, visible=faux), rayon=0.36, couleur="bleu", epaisseur=3)
texte(-0.882, -1.214, "B", couleur="bleu")
cercle(point(-1.427, 0.464, visible=faux), rayon=0.36, couleur="orange", epaisseur=3)
texte(-1.427, 0.464, "O", couleur="orange")
```

1. **La taille des familles.** Pour des rangées de ~4~ perles, comparer la famille de BBOO et celle de BOBO. On suppose maintenant que ~p~ est premier. Démontrer qu'une rangée dont les perles ne sont pas toutes de la même couleur a une famille d'exactement ~p~ rangées. On pourra noter ~s~ le plus petit entier, compris entre ~1~ et ~p~, tel que le décalage de ~s~ redonne la rangée, et écrire la division euclidienne de ~p~ par ~s~.
2. **Le théorème et les colliers.** En déduire que, si ~p~ est premier, alors ~p~ divise $a^p-a$. Exprimer en fonction de ~a~ et de ~p~ le nombre de colliers différents, à une rotation près. Combien peut-on fabriquer de colliers de ~5~ perles avec ~3~ couleurs ?
3. **Un test pour les nombres premiers.** Montrer que ~9~ n'est pas premier en calculant seulement le reste de la division de $2^9-2$ par ~9~. Un élève propose : « Si ~n~ divise $2^n-2$, alors ~n~ est premier. » En Python, `pow(2, n, n)` renvoie le reste de la division euclidienne de $2^n$ par ~n~. Tester sa proposition avec $n=341=11\times31$, puis conclure.
