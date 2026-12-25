On prend un nombre premier ~p~ et un entier $a\geqslant1$. On va démontrer que ~p~ divise toujours $a^p-a$ en comptant des colliers de perles : c'est le **petit théorème de Fermat**.

**Les rangées et les familles.** On dispose de perles de ~a~ couleurs, en quantité illimitée. Une **rangée** de ~p~ perles est un ~p~-uplet de couleurs. Chaque couleur est notée par une lettre : BBO désigne deux perles bleues suivies d'une perle orange. **Décaler** une rangée de ~1~, c'est faire passer sa première perle à la fin ; décaler de ~k~, c'est recommencer ~k~ fois. Décaler de ~p~ redonne la rangée de départ. La **famille** d'une rangée est l'ensemble des rangées que l'on obtient en la décalant. Par exemple, la famille de BBO est formée de BBO, BOB et OBB.

**Les colliers.** On ferme une rangée pour former un collier. Deux rangées donnent le même collier, à une rotation près, quand elles sont dans la même famille. Sur la figure, on lit BBOBO dans le sens des aiguilles d'une montre à partir de la perle du haut, et BOBOB à partir de la suivante.

```figure
fenetre: -2.6 ; 2.6 ; -2.3 ; 2.6
description: Un collier circulaire de 5 perles. Dans le sens des aiguilles d'une montre, à partir du haut : bleu, bleu, orange, bleu, orange, repérées par les lettres B, B, O, B, O.
---
cercle(point(0, 0, visible=faux), rayon=1.5, couleur="gris", epaisseur=2)
cercle(point(0, 1.500, visible=faux), rayon=0.3, couleur="bleu", remplissage="bleu", opacite_fond=1)
texte(0, 2.150, "B", couleur="bleu")
cercle(point(1.427, 0.464, visible=faux), rayon=0.3, couleur="bleu", remplissage="bleu", opacite_fond=1)
texte(2.045, 0.664, "B", couleur="bleu")
cercle(point(0.882, -1.214, visible=faux), rayon=0.3, couleur="orange", remplissage="orange", opacite_fond=1)
texte(1.264, -1.739, "O", couleur="orange")
cercle(point(-0.882, -1.214, visible=faux), rayon=0.3, couleur="bleu", remplissage="bleu", opacite_fond=1)
texte(-1.264, -1.739, "B", couleur="bleu")
cercle(point(-1.427, 0.464, visible=faux), rayon=0.3, couleur="orange", remplissage="orange", opacite_fond=1)
texte(-2.045, 0.664, "O", couleur="orange")
```

1. **La taille des familles.** Pour des rangées de ~4~ perles, comparer la famille de BBOO et celle de BOBO. On suppose maintenant que ~p~ est premier. Démontrer qu'une rangée dont les perles ne sont pas toutes de la même couleur a une famille d'exactement ~p~ rangées. On pourra noter ~s~ le plus petit entier, compris entre ~1~ et ~p~, tel que le décalage de ~s~ redonne la rangée, et écrire la division euclidienne de ~p~ par ~s~.
2. **Le théorème et les colliers.** En déduire que, si ~p~ est premier, alors ~p~ divise $a^p-a$. Exprimer en fonction de ~a~ et de ~p~ le nombre de colliers différents, à une rotation près. Combien peut-on fabriquer de colliers de ~5~ perles avec ~3~ couleurs ?
3. **Un test pour les nombres premiers.** Montrer que ~9~ n'est pas premier en calculant seulement le reste de la division de $2^9-2$ par ~9~. Un élève propose : « Si ~n~ divise $2^n-2$, alors ~n~ est premier. » En Python, `pow(2, n, n)` renvoie le reste de la division euclidienne de $2^n$ par ~n~. Tester sa proposition avec $n=341=11\times31$, puis conclure.
