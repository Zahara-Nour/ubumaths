The function ~C~ is given by one formula on each side of ~10~: it is continuous at ~10~ when the limits from the left and from the right at ~10~ are both equal to ~C(10)~. Without this condition, the price jumps.

1.
   a. ~10~ satisfies ~0<x<=10~: ~C(10)=2*10+5=25~.
   b. For ~0<x<=10~, ~C(x)=2x+5~, so $\lim\limits_{x\to10^-} C(x)=2\times10+5=25$.

      For ~x>10~, ~C(x)=1.5x+a~, so $\lim\limits_{x\to10^+} C(x)=1.5\times10+a=15+a$.

2. ~C~ is continuous at ~10~ if and only if both limits are equal to ~C(10)=25~. The limit from the left is already ~25~; so we need ~15+a=25~, that is **~a=10~**.

   With ~a=10~, the graph of ~C~ can be drawn without lifting the pencil:

   ```courbe
   x: 0 ; 21
   y: 0 ; 45
   grille: 2 ; 5
   axes: x = Distance (km) ; y = Price (€)
   p(x) = 2*x+5 sur ]0 ; 10]   bleu
   q(x) = 1.5*x+10 sur [10 ; 20]   bleu
   description: Price of a ride for a = 10: two line segments joined at the point (10 ; 25), the second less steep than the first.
   ```

3.
   a. ~C(10)=25~ and ~C(10.5)=1.5*10.5+8=15.75+8=23.75~.
   b. A ~10.5~ km ride costs ~23.75~ €, less than a ~10~ km ride (~25~ €): travelling further costs less. A customer who needs to travel ~10~ km would do better to ask for a few hundred metres more.

      With ~a=8~, the limit from the right at ~10~ is ~15+8=23~, which is different from ~C(10)=25~: ~C~ is not continuous at ~10~, and its price "jumps": it is ~25~ € for ~10~ km, but close to ~23~ € just beyond.

      ```courbe
      x: 0 ; 21
      y: 0 ; 45
      grille: 2 ; 5
      axes: x = Distance (km) ; y = Price (€)
      p(x) = 2*x+5 sur ]0 ; 10]   bleu
      q(x) = 1.5*x+8 sur ]10 ; 20]   rouge
      description: Price of a ride for a = 8: the first segment ends at the filled point (10 ; 25), the second starts at the open point (10 ; 23), lower down.
      ```

   c. With ~a=10~, ~C~ is continuous at ~10~, and it is increasing on each of the intervals $]0\,;10]$ and $]10\,;+\infty[$: the price always goes up with the distance, without any jump. A smaller value of ~a~ makes the price drop just after ~10~ km (as with ~a=8~); a larger value would make customers pay several euros more all at once for a few metres beyond ~10~ km. The value ~a=10~ is the only one that gives a pricing scheme without a jump.
