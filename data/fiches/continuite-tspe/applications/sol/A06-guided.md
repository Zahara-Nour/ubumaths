La fonction ~C~ est définie par une formule de chaque côté de ~10~ : elle est continue en ~10~ lorsque les limites à gauche et à droite en ~10~ sont toutes deux égales à ~C(10)~. Sans cette condition, le prix fait un saut.

1.
   a. ~10~ vérifie ~0<x<=10~ : ~C(10)=2*10+5=25~.
   b. Pour ~0<x<=10~, ~C(x)=2x+5~, donc $\lim\limits_{x\to10^-} C(x)=2\times10+5=25$.

      Pour ~x>10~, ~C(x)=1.5x+a~, donc $\lim\limits_{x\to10^+} C(x)=1.5\times10+a=15+a$.

2. ~C~ est continue en ~10~ si et seulement si les deux limites sont égales à ~C(10)=25~. La limite à gauche vaut déjà ~25~ ; il faut donc ~15+a=25~, soit **~a=10~**.

   Avec ~a=10~, la courbe de ~C~ se trace sans lever le crayon :

   ```courbe
   x: 0 ; 21
   y: 0 ; 45
   grille: 2 ; 5
   axes: x = Distance (km) ; y = Prix (€)
   p(x) = 2*x+5 sur ]0 ; 10]   bleu
   q(x) = 1.5*x+10 sur [10 ; 20]   bleu
   description: Prix d'une course pour a = 10 : deux segments de droite qui se raccordent au point (10 ; 25), le second moins pentu que le premier.
   ```

3.
   a. ~C(10)=25~ et ~C(10.5)=1.5*10.5+8=15.75+8=23.75~.
   b. Une course de ~10.5~ km coûte ~23.75~ €, moins qu'une course de ~10~ km (~25~ €) : rouler plus coûte moins cher. Un client qui doit faire ~10~ km a intérêt à demander quelques centaines de mètres de plus.

      Avec ~a=8~, la limite à droite en ~10~ vaut ~15+8=23~, différente de ~C(10)=25~ : ~C~ n'est pas continue en ~10~, son prix « saute » : il vaut ~25~ € pour ~10~ km, mais il est proche de ~23~ € juste au-delà.

      ```courbe
      x: 0 ; 21
      y: 0 ; 45
      grille: 2 ; 5
      axes: x = Distance (km) ; y = Prix (€)
      p(x) = 2*x+5 sur ]0 ; 10]   bleu
      q(x) = 1.5*x+8 sur ]10 ; 20]   rouge
      description: Prix d'une course pour a = 8 : le premier segment se termine au point plein (10 ; 25), le second part du point creux (10 ; 23), plus bas.
      ```

   c. Avec ~a=10~, ~C~ est continue en ~10~, et elle est croissante sur chacun des intervalles $]0\,;10]$ et $]10\,;+\infty[$ : le prix augmente toujours avec la distance, sans saut. Une valeur plus petite de ~a~ fait baisser le prix juste après ~10~ km (comme avec ~a=8~) ; une valeur plus grande ferait payer d'un coup plusieurs euros de plus pour quelques mètres au-delà de ~10~ km. La valeur ~a=10~ est la seule qui donne un tarif sans saut.
