L'idée est de calculer une même aire de deux façons : d'un seul coup, puis morceau par morceau. Les deux résultats sont égaux.

1.
   a. Le carré bleu a pour côté ~a~ : son aire est ~a^2~. Le carré orange a pour côté ~b~ : son aire est ~b^2~. Chacun des deux rectangles verts a pour côtés ~a~ et ~b~ : son aire est ~ab~.
   b. Le grand carré a pour côté ~a+b~ : son aire est ~(a+b)^2~. C'est aussi la somme des aires des quatre morceaux, ~a^2+ab+ab+b^2~. Donc :

      $$(a+b)^2=a^2+2ab+b^2$$

   c. Pour ~a=1~ et ~b=1~, on trouve ~(1+1)^2=4~ et ~1^2+1^2=2~. Ce contre-exemple montre que **l'égalité de l'élève est fausse en général**. Il a oublié les deux rectangles, donc le terme ~2ab~.

      L'égalité est vraie seulement quand ~2ab=0~. Un produit est nul quand un de ses facteurs est nul : il faut et il suffit que ~a=0~ ou ~b=0~. Dans ce cas, il n'y a plus de vrai découpage.

2.
   a. Le carré bleu a pour côté ~a-b~ : son aire est ~(a-b)^2~. Chaque rectangle vert a pour côtés ~a-b~ et ~b~ : son aire est ~b(a-b)~. Le carré orange a pour aire ~b^2~. L'aire du grand carré est ~a^2~, donc :

      $$a^2=(a-b)^2+2b(a-b)+b^2$$

   b. On isole ~(a-b)^2~, puis on développe :

      $$\begin{align*} (a-b)^2 &= a^2-2b(a-b)-b^2 \\ &= a^2-2ab+2b^2-b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

3.
   a. Le rectangle bleu a pour côtés ~a~ et ~a-b~. Le rectangle orange a pour côtés ~a-b~ et ~b~.
   b. Les deux rectangles ont un côté de même longueur, ~a-b~. On fait tourner le rectangle orange d'un quart de tour, puis on le colle au bleu le long de ce côté.

      ```figure
      fenetre: -1.2 ; 5.7 ; -0.7 ; 3
      taille: moyenne
      description: Un rectangle formé du rectangle bleu, de largeur a, et du rectangle orange, de largeur b, placés côte à côte. Leur hauteur commune est a − b.
      ---
      polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(4, 0, visible=faux), point(5.4, 0, visible=faux), point(5.4, 2.6, visible=faux), point(4, 2.6, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(2, -0.3, "a")
      texte(4.7, -0.3, "b")
      texte(-0.2, 1.3, "a − b", ancre="droite")
      ```

      On obtient un rectangle de côtés ~a+b~ et ~a-b~.

   c. L'aire de l'équerre est ~a^2-b^2~, puisqu'on a retiré un carré de côté ~b~ à un carré de côté ~a~. Le découpage ne change pas l'aire. Donc :

      $$a^2-b^2=(a-b)(a+b)$$

4. On utilise seulement la distributivité, qui est vraie pour tous les réels, et l'égalité ~ba=ab~ :

   $$\begin{align*} (a+b)(a+b) &= a^2+ab+ba+b^2 \\ &= a^2+2ab+b^2 \end{align*}$$

   $$\begin{align*} (a-b)(a-b) &= a^2-ab-ba+b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

   $$\begin{align*} (a-b)(a+b) &= a^2+ab-ba-b^2 \\ &= a^2-b^2 \end{align*}$$

   Les trois égalités sont donc vraies pour tous les réels ~a~ et ~b~, même négatifs ou nuls. La figure fait voir l'égalité, le calcul la démontre dans tous les cas.

5.
   a. On fait apparaitre des nombres simples, ici ~100~ et ~50~ :

      $$\begin{align*} 103^2 &= (100+3)^2 \\ &= 10\,000+600+9 \\ &= 10\,609 \end{align*}$$

      $$\begin{align*} 98^2 &= (100-2)^2 \\ &= 10\,000-400+4 \\ &= 9\,604 \end{align*}$$

      $$\begin{align*} 47\times53 &= (50-3)(50+3) \\ &= 50^2-3^2 \\ &= 2\,500-9 \\ &= 2\,491 \end{align*}$$

   b. C'est une différence de deux carrés, avec ~a=2026~ et ~b=2025~ :

      $$\begin{align*} &2026^2-2025^2 \\ &= (2026-2025)(2026+2025) \\ &= 1\times4\,051 \\ &= 4\,051 \end{align*}$$

   c. Sur le bas de la figure, le côté ~a~ d'un rectangle couvre la largeur ~b~ du rectangle de gauche et le côté du carré central. Le côté du carré central est donc ~a-b~.

      Le grand carré a pour aire ~(a+b)^2~. Si on retire le carré central, d'aire ~(a-b)^2~, il reste les quatre rectangles, d'aire ~ab~ chacun. Donc ~(a+b)^2-(a-b)^2=4ab~.

      Le calcul le confirme pour tous les réels :

      $$\begin{align*} &(a+b)^2-(a-b)^2 \\ &= a^2+2ab+b^2-(a^2-2ab+b^2) \\ &= 4ab \end{align*}$$

   d. Avec ~a=47~ et ~b=33~, on a ~a+b=80~ et ~a-b=14~. Donc :

      $$\begin{align*} 4\times47\times33 &= 80^2-14^2 \\ &= 6\,400-196 \\ &= 6\,204 \end{align*}$$

      On divise par ~4~ : $47\times33=1\,551$. Avec une table de carrés, une multiplication devient donc une somme, deux différences et une division par ~4~. On peut faire de même avec les tables de carrés babyloniennes.

6.
   a. On développe ~(n+1)^2~ :

      $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

   b. Pour passer du carré de ~n~ sur ~n~ points au suivant, on ajoute une équerre. Elle a ~(n+1)^2-n^2~ points, donc ~2n+1~ points. On le voit aussi sur la figure : ~n~ points à droite, ~n~ points au-dessus et ~1~ point dans le coin.

      Sur la figure, on part d'un point. Les équerres suivantes ont ~3~, ~5~, ~7~ et ~9~ points.

   c. Le carré de ~5~ sur ~5~ points est formé du premier point et des quatre équerres. Donc ~1+3+5+7+9=5^2=25~.

      Pour la seconde somme, chaque nombre impair est la différence de deux carrés qui se suivent :

      - ~1=1^2-0^2~ ;
      - ~3=2^2-1^2~ ;
      - ~5=3^2-2^2~ ;
      - et ainsi de suite, jusqu'à ~99=50^2-49^2~, car ~99=2*49+1~.

      Quand on additionne tout, ~1^2~ est ajouté puis retiré, ~2^2~ aussi, et ainsi de suite jusqu'à ~49^2~. Il reste ~50^2-0^2~ :

      $$1+3+5+\ldots+99=50^2=2\,500$$

      Le carré de ~50~ sur ~50~ points est ainsi rempli par les ~50~ premiers nombres impairs.
