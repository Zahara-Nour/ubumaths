Une route droite est graduée. L'unité est ~100~ m. Cinq maisons A, B, C, D et E sont placées aux abscisses ~1~, ~2~, ~4~, ~9~ et ~14~. Une personne habite dans chaque maison.

```line
start: 0
end: 15
step: 1
labels: 0, 1, 2, 4, 9, 14
points: A=1 bleu, B=2 bleu, C=4 bleu, D=9 bleu, E=14 bleu
```

On construit un seul arrêt de bus sur la route, à l'abscisse ~x~, avec $1\leqslant x\leqslant14$. On note ~f(x)~ la somme des cinq distances entre l'arrêt et les maisons. On veut que cette somme soit la plus petite possible.

1. Deux idées.
   a. Calculer la moyenne et la médiane des cinq abscisses.
   b. On place l'arrêt à la moyenne, puis à la médiane. Calculer la somme des cinq distances dans chaque cas. Donner aussi les résultats en mètres.
   c. L'arrêt placé à la moyenne est-il le meilleur ?
2. Pourquoi la médiane ?
   a. On déplace l'arrêt de ~4~ à ~5~. De combien la distance à chaque maison change-t-elle ? En déduire ~f(5)~. Faire de même de ~4~ à ~3~.
   b. Montrer que ~f(x)=24-x~ sur $[2\,;4]$, puis que ~f(x)=16+x~ sur $[4\,;9]$.
   c. On admet que ~f(x)=28-3x~ sur $[1\,;2]$ et que ~f(x)=3x-2~ sur $[9\,;14]$. Dresser le tableau de variations de ~f~ sur $[1\,;14]$.
   d. Quel est le minimum de ~f~ ? Pour quelle valeur de ~x~ est-il atteint ?
3. Une explication sans fonction. On regroupe les maisons par paires, de l'extérieur vers l'intérieur : A et E, puis B et D. La maison C reste seule.
   a. L'arrêt est entre les maisons A et E. Que vaut la somme de ses distances à A et à E ? Dépend-elle de la place de l'arrêt ?
   b. Que vaut la somme de ses distances à B et à D si l'arrêt est entre B et D ? Et sinon ?
   c. En déduire que $f(x)\geqslant20$. Quand a-t-on l'égalité ?
   d. Une route a un nombre impair de maisons, toutes à des abscisses différentes. Où faut-il construire l'arrêt ?
4. Changer les maisons. Dans chaque sous-question, on repart des cinq maisons de départ.
   a. La maison E est remplacée par une maison à l'abscisse ~140~. L'arrêt peut alors être placé entre ~1~ et ~140~. Calculer la nouvelle moyenne et la nouvelle médiane. Où est le meilleur arrêt ?
   b. On enlève la maison E. Montrer que tous les points de $[2\,;4]$ donnent la même somme, et que c'est la plus petite. Où est la médiane ?
   c. À l'abscisse ~14~, un immeuble de cinq personnes remplace la maison E. On additionne maintenant les distances des neuf personnes. Quelle est la médiane des neuf abscisses ? Où faut-il construire l'arrêt, et quelle est alors la somme ?
5. Et la moyenne ? Avec les cinq maisons de départ, on note ~S(x)~ la somme des **carrés** des cinq distances.
   a. Calculer ~S(6)~ et ~S(4)~.
   b. Montrer que ~S(x)=5x^2-60x+298~.
   c. Vérifier que ~S(x)=5(x-6)^2+118~.
   d. Quel est le minimum de ~S~ ? Où est-il atteint ? Que reconnaît-on ?
   e. L'écart type est la racine carrée de la moyenne des carrés des écarts à la moyenne. Calculer l'écart type des cinq abscisses, arrondi au centième.
6. Un troisième critère. On veut maintenant que la plus grande des cinq distances soit la plus petite possible.
   a. Quelle est la plus grande distance si l'arrêt est à l'abscisse ~6~ ?
   b. Quelles sont les deux seules maisons qui comptent ? En déduire le meilleur arrêt et la plus grande distance.
   c. Faire le bilan : quel est le meilleur endroit pour chacun des trois critères ?
