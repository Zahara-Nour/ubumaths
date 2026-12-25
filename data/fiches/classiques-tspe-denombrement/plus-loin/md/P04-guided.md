On prend un nombre premier ~p~ et un entier $a\geqslant1$. On doit à Pierre de Fermat, au XVIIe siècle, un résultat qui revient à dire que ~p~ divise toujours $a^p-a$. On va le démontrer sans aucun calcul sur les puissances : il suffit d'enfiler des perles.

**Les rangées.** On dispose de perles de ~a~ couleurs différentes, en quantité illimitée. Une **rangée** de ~p~ perles est un ~p~-uplet de couleurs. On note chaque couleur par une lettre : BBO désigne deux perles bleues suivies d'une perle orange.

**Le décalage.** Décaler une rangée de ~1~, c'est faire passer sa première perle à la fin. Par exemple, BBO devient BOB, puis OBB, puis de nouveau BBO. Décaler de ~k~, c'est recommencer ~k~ fois ; décaler une rangée de ~p~ perles de ~p~ redonne la rangée de départ. La **famille** d'une rangée est l'ensemble des rangées que l'on obtient en la décalant.

**Le collier.** On ferme une rangée pour former un collier. Deux rangées donnent le même collier, à une rotation près, quand elles sont dans la même famille. Sur la figure, on lit dans le sens des aiguilles d'une montre. À partir de la perle du haut, on lit BBOBO ; à partir de la suivante, on lit BOBOB, qui est de la même famille.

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

1. **Des exemples.**
   a. On prend ~p=3~ et ~a=2~ couleurs, B et O. Écrire les ~8~ rangées et les regrouper par familles. Combien y a-t-il de colliers ?
   b. On prend maintenant des rangées de ~4~ perles. Écrire la famille de BBOO, puis celle de BOBO. Que remarque-t-on ?
2. **La taille d'une famille.** Soit ~p~ un nombre premier. On prend une rangée de ~p~ perles. On note ~s~ le plus petit entier, compris entre ~1~ et ~p~, tel que le décalage de ~s~ redonne la rangée de départ.
   a. Pourquoi un tel entier ~s~ existe-t-il ?
   b. On écrit la division euclidienne de ~p~ par ~s~ : $p=s\times q+r$, avec $0\leqslant r<s$. Expliquer pourquoi le décalage de ~r~ redonne la rangée de départ. En déduire que ~r=0~, puis que ~s=1~ ou ~s=p~.
   c. Montrer que ~s=1~ si, et seulement si, toutes les perles sont de la même couleur. On dit alors que la rangée est **unicolore**. Combien de rangées contient sa famille ?
   d. On suppose que ~s=p~. Montrer que les rangées obtenues par les décalages de ~0~, ~1~, ~2~, …, ~p-1~ sont toutes différentes. Combien de rangées contient la famille ?
3. **Le petit théorème de Fermat.** Chaque rangée appartient à une seule famille, car on peut revenir en arrière : décaler de ~k~, puis de ~p-k~, redonne la rangée de départ.
   a. Combien y a-t-il de rangées en tout ? de rangées qui ne sont pas unicolores ? En déduire que, si ~p~ est premier, alors **~p~ divise $a^p-a$**.
   b. Montrer que le nombre de colliers différents, à une rotation près, est $\dfrac{a^p-a}{p}+a$. Calculer ce nombre pour ~5~ perles et ~3~ couleurs.
   c. On admet le résultat suivant : si un nombre premier divise un produit de deux entiers, alors il divise au moins l'un des deux. Montrer que, si ~p~ ne divise pas ~a~, alors ~p~ divise $a^{p-1}-1$.
4. **Un test pour les nombres premiers.** Soit ~n~ un entier, $n\geqslant2$. On regarde si ~n~ divise $2^n-2$.
   a. Que peut-on affirmer si ~n~ ne divise pas $2^n-2$ ? Appliquer ce test à ~n=9~.
   b. En Python, `pow(2, n, n)` renvoie le reste de la division euclidienne de $2^n$ par ~n~. L'instruction `pow(2, 341, 341)` renvoie ~2~. Que peut-on en déduire pour $2^{341}-2$ ?
   c. Calculer $11\times31$. Quand un nombre réussit le test, est-il forcément premier ?
5. **Compter les colliers par un programme.** Dans le programme suivant, les couleurs sont les nombres de ~0~ à ~a-1~. L'instruction `product(range(a), repeat=p)` parcourt toutes les rangées, et `x[k:] + x[:k]` est la rangée `x` décalée de `k`. L'ensemble `vues` contient les rangées des familles déjà rencontrées.
   a. Compléter les pointillés. Exécuter `colliers(5, 3)` et comparer avec la question 3) b).

      ```python
      from itertools import product

      def colliers(p, a):
          vues = set()
          total = 0
          for x in product(range(a), repeat=p):
              if x not in vues:
                  total = ............
                  for k in range(p):
                      vues.add(x[k:] + x[:k])
          return total

      print(colliers(5, 3))
      ```

   b. Exécuter `colliers(4, 2)`. Pourquoi la formule de la question 3) b) ne donne-t-elle pas ce nombre ?
