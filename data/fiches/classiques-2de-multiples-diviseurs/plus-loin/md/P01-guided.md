Il y a plus de deux mille ans, Euclide a décrit une méthode très rapide pour trouver le plus grand diviseur commun de deux nombres. On peut la voir comme un découpage de rectangle en carrés.

**Un outil nouveau : le PGCD.** Le **PGCD** de deux entiers naturels non nuls est leur plus grand diviseur commun. *Exemple.* Les diviseurs de ~12~ sont ~1~, ~2~, ~3~, ~4~, ~6~ et ~12~ ; ceux de ~18~ sont ~1~, ~2~, ~3~, ~6~, ~9~ et ~18~. Les diviseurs communs sont ~1~, ~2~, ~3~ et ~6~, donc le PGCD de ~12~ et de ~18~ est ~6~. De plus, ~0~ est un multiple de tous les entiers. Les diviseurs communs de ~a~ et de ~0~ sont donc ceux de ~a~ : le PGCD de ~a~ et de ~0~ est ~a~.

1. Carreler sans découper. On veut recouvrir un rectangle de ~84~ cm sur ~60~ cm avec des carreaux carrés tous identiques, sans en découper. Le côté d'un carreau est un nombre entier de centimètres.
   a. Écrire la liste des diviseurs de ~84~, puis celle des diviseurs de ~60~.
   b. Expliquer pourquoi le côté d'un carreau est un diviseur commun de ~84~ et de ~60~. Quels sont les plus grands carreaux possibles ? Combien en faut-il ?
2. L'idée d'Euclide. Dans le rectangle de ~84~ cm sur ~60~ cm, on trace le plus grand carré possible. On recommence dans le rectangle qui reste, jusqu'à ce qu'il ne reste rien.

   ```figure
   fenetre: -1 ; 9 ; -0.9 ; 6.4
   description: Un rectangle de 84 cm sur 60 cm découpé en carrés : un grand carré à gauche, puis deux carrés moyens l'un sur l'autre en bas à droite, puis deux petits carrés côte à côte en haut à droite.
   ---
   polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 6, visible=faux), point(0, 6, visible=faux), couleur="bleu", remplissage="bleu")
   polygone(point(6, 0, visible=faux), point(8.4, 0, visible=faux), point(8.4, 2.4, visible=faux), point(6, 2.4, visible=faux), couleur="orange", remplissage="orange")
   polygone(point(6, 2.4, visible=faux), point(8.4, 2.4, visible=faux), point(8.4, 4.8, visible=faux), point(6, 4.8, visible=faux), couleur="orange", remplissage="orange")
   polygone(point(6, 4.8, visible=faux), point(7.2, 4.8, visible=faux), point(7.2, 6, visible=faux), point(6, 6, visible=faux), couleur="vert", remplissage="vert")
   polygone(point(7.2, 4.8, visible=faux), point(8.4, 4.8, visible=faux), point(8.4, 6, visible=faux), point(7.2, 6, visible=faux), couleur="vert", remplissage="vert")
   texte(4.2, -0.45, "84", couleur="noir")
   texte(-0.5, 3, "60", couleur="noir")
   ```

   a. Calculer le côté du grand carré, celui des carrés moyens et celui des petits carrés.
   b. Effectuer la division euclidienne de ~84~ par ~60~. Recommencer avec ~60~ et le reste obtenu, puis encore une fois. Où voit-on les quotients sur la figure ? Où voit-on le PGCD de ~84~ et de ~60~ ?
3. Pourquoi cela marche. Soit ~a~ et ~b~ deux entiers naturels non nuls. On écrit la division euclidienne ~a=bq+r~, avec $0\leqslant r<b$.
   a. *Exemple.* Vérifier que ~84~ et ~60~ ont les mêmes diviseurs communs que ~60~ et ~24~.
   b. Soit ~d~ un diviseur commun de ~b~ et de ~r~. Démontrer que ~d~ divise ~a~.
   c. Soit ~d~ un diviseur commun de ~a~ et de ~b~. Démontrer que ~d~ divise ~r~.
   d. En déduire que le PGCD de ~a~ et de ~b~ est égal au PGCD de ~b~ et de ~r~.
4. L'algorithme d'Euclide. On remplace ~a~ et ~b~ par ~b~ et ~r~, et on recommence jusqu'à trouver un reste nul. Le PGCD est le dernier reste non nul (ou ~b~ si le premier reste est déjà nul). *Exemple.* Pour ~50~ et ~15~ : $50=3\times15+5$, puis $15=3\times5+0$, donc le PGCD de ~50~ et de ~15~ est ~5~.
   a. Calculer le PGCD de ~1071~ et de ~462~ par cet algorithme.
   b. Expliquer pourquoi on finit toujours par trouver un reste nul.
   c. En Python, `a % b` donne le reste de la division euclidienne de `a` par `b`. La fonction `pgcd(a, b)` doit renvoyer le PGCD de `a` et de `b`. Compléter les pointillés, puis exécuter `pgcd(87654321, 12345678)`.

      ```python
      def pgcd(a, b):
          while b != ......:
              r = ............
              a = ......
              b = ......
          return a
      ```

   d. Appliquer l'algorithme à ~34~ et ~21~. Combien de divisions faut-il ? Que remarque-t-on pour les quotients ? On admet que c'est le pire des cas : pour deux entiers tels que $0<b<a\leqslant34$, on ne fait jamais plus de divisions.
5. Simplifier une fraction en une seule fois.
   a. Simplifier $\dfrac{462}{1071}$ par le PGCD trouvé à la question 4) a).
   b. Soit ~g~ le PGCD de ~a~ et de ~b~. On écrit ~a=gm~ et ~b=gn~, où ~m~ et ~n~ sont des entiers. Soit ~d~ un diviseur commun de ~m~ et de ~n~. Montrer que $g\times d$ est un diviseur commun de ~a~ et de ~b~.
   c. En déduire que ~d=1~. Que peut-on dire de la fraction $\dfrac{m}{n}$ ?
6. Des divisions aux seaux. On dispose de deux seaux sans graduation et d'un robinet. On peut remplir un seau, le vider, ou verser un seau dans l'autre jusqu'à ce que le premier soit vide ou que le second soit plein.
   a. Reprendre les divisions de la question 4) a). Exprimer le premier reste à l'aide de ~1071~ et de ~462~, puis le deuxième reste à l'aide de ~462~ et du premier. En déduire une écriture du PGCD comme différence d'un multiple de ~462~ et d'un multiple de ~1071~.
   b. Les seaux contiennent ~5~ L et ~3~ L. Calculer $2\times3-5$. En déduire une suite de gestes qui permet d'obtenir exactement ~1~ L.
   c. Les seaux contiennent ~9~ L et ~6~ L. Peut-on obtenir exactement ~4~ L dans un seau ? Justifier.
