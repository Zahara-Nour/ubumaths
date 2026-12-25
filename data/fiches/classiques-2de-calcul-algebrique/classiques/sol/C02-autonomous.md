L'idée est de calculer une même aire de deux façons : d'un seul coup, puis morceau par morceau. Les deux résultats sont égaux.

1.
   a. On coupe le carré de côté ~a+b~ en quatre morceaux.

      ```figure
      fenetre: -0.7 ; 4.3 ; -0.7 ; 4.3
      taille: petite
      description: Un grand carré coupé par un trait horizontal et un trait vertical en quatre morceaux : un carré bleu, un carré orange et deux rectangles verts. Chaque côté du grand carré est partagé en deux longueurs, a et b.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(2.6, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.3, "a")
      texte(3.3, -0.3, "b")
      texte(-0.3, 1.3, "a")
      texte(-0.3, 3.3, "b")
      ```

      Son aire est ~(a+b)^2~. C'est aussi la somme des aires d'un carré de côté ~a~, d'un carré de côté ~b~ et de deux rectangles de côtés ~a~ et ~b~. Donc ~(a+b)^2=a^2+2ab+b^2~.

   b. On coupe le carré de côté ~a~ en un carré de côté ~a-b~, un carré de côté ~b~ et deux rectangles de côtés ~a-b~ et ~b~.

      ```figure
      fenetre: -1.2 ; 4.9 ; -0.8 ; 4.9
      taille: petite
      description: Un carré de côté a coupé en quatre morceaux : un carré bleu, un carré orange et deux rectangles verts. Chaque côté est partagé en deux longueurs, a − b et b.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(2.6, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.35, "a − b")
      texte(3.3, -0.35, "b")
      texte(-0.2, 1.3, "a − b", ancre="droite")
      texte(-0.2, 3.3, "b", ancre="droite")
      segment(point(0, 4.3, visible=faux), point(4, 4.3, visible=faux), couleur="gris", epaisseur=1)
      segment(point(0, 4.22, visible=faux), point(0, 4.38, visible=faux), couleur="gris", epaisseur=1)
      segment(point(4, 4.22, visible=faux), point(4, 4.38, visible=faux), couleur="gris", epaisseur=1)
      texte(2, 4.6, "a")
      ```

      On a donc ~a^2=(a-b)^2+2b(a-b)+b^2~. On isole ~(a-b)^2~ :

      $$\begin{align*} (a-b)^2 &= a^2-2b(a-b)-b^2 \\ &= a^2-2ab+2b^2-b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

   c. Quand on retire le petit carré, il reste une équerre d'aire ~a^2-b^2~. On la coupe en deux rectangles.

      ```figure
      fenetre: -0.7 ; 4.7 ; -0.7 ; 4.7
      taille: petite
      description: Un carré de côté a dont on a retiré, dans le coin en haut à droite, un carré de côté b dessiné en pointillé. Un trait horizontal coupe l'équerre restante en deux rectangles : un bleu en bas, sur toute la largeur, et un orange au-dessus, à gauche du carré retiré.
      ---
      polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      segment(point(2.6, 4, visible=faux), point(4, 4, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      segment(point(4, 4, visible=faux), point(4, 2.6, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      texte(2, -0.3, "a")
      texte(-0.3, 2, "a")
      texte(3.3, 4.3, "b")
      texte(4.3, 3.3, "b")
      ```

      Le bleu a pour côtés ~a~ et ~a-b~, l'orange ~a-b~ et ~b~. Ils ont un côté commun, ~a-b~ : on fait tourner l'orange d'un quart de tour et on le colle au bleu.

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

      On obtient un rectangle de côtés ~a+b~ et ~a-b~, de même aire que l'équerre. Donc ~a^2-b^2=(a-b)(a+b)~.

2.
   a. Soit ~a~ et ~b~ deux réels quelconques. On utilise la distributivité et l'égalité ~ba=ab~ :

      $$\begin{align*} (a+b)(a+b) &= a^2+ab+ba+b^2 \\ &= a^2+2ab+b^2 \end{align*}$$

      $$\begin{align*} (a-b)(a-b) &= a^2-ab-ba+b^2 \\ &= a^2-2ab+b^2 \end{align*}$$

      $$\begin{align*} (a-b)(a+b) &= a^2+ab-ba-b^2 \\ &= a^2-b^2 \end{align*}$$

      Ces calculs ne demandent aucune condition de signe : les trois égalités sont vraies pour tous les réels.

   b. D'après la première égalité, ~(a+b)^2=a^2+b^2~ équivaut à ~2ab=0~. Un produit est nul quand un de ses facteurs est nul : l'égalité est vraie si et seulement si ~a=0~ ou ~b=0~. Par exemple, elle est fausse pour ~a=1~ et ~b=1~ : ~(1+1)^2=4~, mais ~1^2+1^2=2~.

3.
   a. On développe les deux carrés :

      $$\begin{align*} &(a+b)^2-(a-b)^2 \\ &= a^2+2ab+b^2-(a^2-2ab+b^2) \\ &= 4ab \end{align*}$$

      Pour ~0<b<a~, une figure montre la même chose. Dans un carré de côté ~a+b~, quatre rectangles de côtés ~a~ et ~b~ entourent un carré de côté ~a-b~.

      ```figure
      fenetre: -0.7 ; 4.7 ; -0.7 ; 4.7
      taille: petite
      description: Un carré de côté a + b. Quatre rectangles bleus de côtés a et b sont disposés comme les ailes d'un moulin autour d'un carré central orange.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 1.4, visible=faux), point(0, 1.4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.4, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(1.4, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 1.4, visible=faux), point(1.4, 1.4, visible=faux), point(1.4, 4, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.4, 1.4, visible=faux), point(2.6, 1.4, visible=faux), point(2.6, 2.6, visible=faux), point(1.4, 2.6, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.3, "a")
      texte(3.3, -0.3, "b")
      texte(4.3, 1.3, "a")
      texte(4.3, 3.3, "b")
      texte(2.7, 4.3, "a")
      texte(0.7, 4.3, "b")
      texte(-0.3, 0.7, "b")
      texte(-0.3, 2.7, "a")
      ```

   b. Avec ~a=47~ et ~b=33~, on a ~a+b=80~ et ~a-b=14~. Donc :

      $$\begin{align*} 4\times47\times33 &= 80^2-14^2 \\ &= 6\,400-196 \\ &= 6\,204 \end{align*}$$

      On divise par ~4~ : $47\times33=1\,551$. On peut faire de même avec les tables de carrés babyloniennes.

4.
   a. On partage chaque côté en trois longueurs, ~a~, ~b~ et ~c~. On obtient neuf morceaux.

      ```figure
      fenetre: -0.7 ; 4.4 ; -0.7 ; 4.4
      taille: petite
      description: Un carré de côté a + b + c coupé en neuf morceaux. Les trois carrés de la diagonale ont pour aires a², b² et c². Les six autres morceaux sont des rectangles : deux d'aire ab, deux d'aire ac et deux d'aire bc.
      ---
      polygone(point(0, 0, visible=faux), point(2, 0, visible=faux), point(2, 2, visible=faux), point(0, 2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.35, epaisseur=2)
      texte(1, 1, "a²")
      polygone(point(0, 2, visible=faux), point(2, 2, visible=faux), point(2, 3.3, visible=faux), point(0, 3.3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(1, 2.65, "ab")
      polygone(point(0, 3.3, visible=faux), point(2, 3.3, visible=faux), point(2, 4.1, visible=faux), point(0, 4.1, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(1, 3.7, "ac")
      polygone(point(2, 0, visible=faux), point(3.3, 0, visible=faux), point(3.3, 2, visible=faux), point(2, 2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(2.65, 1, "ab")
      polygone(point(2, 2, visible=faux), point(3.3, 2, visible=faux), point(3.3, 3.3, visible=faux), point(2, 3.3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.35, epaisseur=2)
      texte(2.65, 2.65, "b²")
      polygone(point(2, 3.3, visible=faux), point(3.3, 3.3, visible=faux), point(3.3, 4.1, visible=faux), point(2, 4.1, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(2.65, 3.7, "bc")
      polygone(point(3.3, 0, visible=faux), point(4.1, 0, visible=faux), point(4.1, 2, visible=faux), point(3.3, 2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(3.7, 1, "ac")
      polygone(point(3.3, 2, visible=faux), point(4.1, 2, visible=faux), point(4.1, 3.3, visible=faux), point(3.3, 3.3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.15, epaisseur=2)
      texte(3.7, 2.65, "bc")
      polygone(point(3.3, 3.3, visible=faux), point(4.1, 3.3, visible=faux), point(4.1, 4.1, visible=faux), point(3.3, 4.1, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.35, epaisseur=2)
      texte(3.7, 3.7, "c²")
      texte(1, -0.3, "a")
      texte(-0.3, 1, "a")
      texte(2.65, -0.3, "b")
      texte(-0.3, 2.65, "b")
      texte(3.7, -0.3, "c")
      texte(-0.3, 3.7, "c")
      ```

      Il y a trois carrés, d'aires ~a^2~, ~b^2~ et ~c^2~, et six rectangles, qui vont par deux. Donc :

      $$\begin{align*} (a+b+c)^2 &= a^2+b^2+c^2 \\ &\ \ \ +2ab+2bc+2ac \end{align*}$$

   b. On applique l'égalité ~(x+y)^2=x^2+2xy+y^2~ avec ~x=a+b~ et ~y=c~. Elle est vraie pour tous les réels :

      $$\begin{align*} &(a+b+c)^2 \\ &= (a+b)^2+2(a+b)c+c^2 \\ &= a^2+2ab+b^2+2ac+2bc+c^2 \end{align*}$$

      C'est bien la même expression, dans un autre ordre.

   c. On prend ~a=100~, ~b=10~ et ~c=1~ :

      $$\begin{align*} 111^2 &= 10\,000+100+1 \\ &\ \ \ +2\,000+20+200 \\ &= 12\,321 \end{align*}$$
