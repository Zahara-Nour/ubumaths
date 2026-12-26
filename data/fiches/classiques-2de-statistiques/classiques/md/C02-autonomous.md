Une route droite est graduée. L'unité est ~100~ m. Cinq maisons A, B, C, D et E sont placées aux abscisses ~1~, ~2~, ~4~, ~9~ et ~14~. Une personne habite dans chaque maison.

```line
start: 0
end: 15
step: 1
labels: 0, 1, 2, 4, 9, 14
points: A=1 bleu, B=2 bleu, C=4 bleu, D=9 bleu, E=14 bleu
```

On construit un seul arrêt de bus sur la route, à l'abscisse ~x~, avec $1\leqslant x\leqslant14$. On note ~f(x)~ la somme des cinq distances entre l'arrêt et les maisons.

1. On hésite entre deux places pour l'arrêt : la moyenne des cinq abscisses, ou leur médiane. Laquelle donne la plus petite somme des distances ?
2. Démontrer que ~f(x)~ est minimale pour ~x=4~, et seulement pour cette valeur. La méthode est libre. On pourra exprimer ~f(x)~ sur plusieurs intervalles, ou regrouper les maisons par paires : A et E, puis B et D.
3. Dans chaque sous-question, on repart des cinq maisons de départ.
   a. La maison E est remplacée par une maison à l'abscisse ~140~. L'arrêt peut alors être placé entre ~1~ et ~140~. Où est le meilleur arrêt ? Comparer l'effet sur la moyenne et sur la médiane des abscisses.
   b. À l'abscisse ~14~, un immeuble de cinq personnes remplace la maison E. On additionne maintenant les distances des neuf personnes. Où faut-il construire l'arrêt ?
4. Deux autres critères, avec les cinq maisons de départ.
   a. On note ~S(x)~ la somme des **carrés** des cinq distances. Démontrer que ~S(x)=5(x-6)^2+118~. Pour quelle valeur de ~x~ cette somme est-elle minimale ? Que reconnaît-on ?
   b. On veut que la plus grande des cinq distances soit la plus petite possible. Où faut-il construire l'arrêt ?
