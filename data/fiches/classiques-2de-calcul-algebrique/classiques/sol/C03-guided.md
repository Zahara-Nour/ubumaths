L'idée est de calculer une même aire de deux façons. Une des deux fait intervenir ~c~, l'autre non : en les comparant, on trouve ~c^2~.

1.
   a. Le triangle $ABE$ est rectangle en $A$, avec ~AB=a~ et ~AE=b~. Le triangle $DEC$ est rectangle en $D$, avec ~ED=a~ et ~DC=b~. Comme $T$, ils ont un angle droit entre un côté de longueur ~a~ et un côté de longueur ~b~. Deux triangles qui ont un angle égal compris entre deux côtés de mêmes longueurs sont égaux. $ABE$ et $DEC$ sont donc deux copies de $T$.

      Leurs hypoténuses ont la même longueur que celle de $T$ : $EB=EC=c$.

   b. La somme des angles d'un triangle est $180°$. L'angle droit en prend $90°$, donc la somme des deux angles aigus de $T$ est $90°$.

      L'angle $AEB$ est en face du côté de longueur ~a~, et l'angle $DEC$ est en face du côté de longueur ~b~. Ce sont donc les deux angles aigus de $T$, et leur somme est $90°$.

      Les points $A$, $E$ et $D$ sont alignés, donc les trois angles de sommet $E$ ont pour somme $180°$. L'angle $BEC$ mesure :

      $$180°-90°=90°$$

      L'angle $BEC$ est droit. Voici la figure complétée, avec la diagonale $[BD]$ qui sert ensuite.

      ```figure
      fenetre: -0.8 ; 5.6 ; -0.8 ; 3.6
      taille: moyenne
      description: Un trapèze ABCD, avec des angles droits en A et en D. Le point E est sur le côté AD. Les triangles ABE et DEC sont en bleu, le triangle BEC en orange. Longueurs marquées : AB = a, AE = b, ED = a, DC = b. L'angle BEC est droit, BE = EC = c, et la diagonale BD est en pointillé.
      ---
      polygone(point(0, 0, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.8, 0, visible=faux), point(4.8, 1.8, visible=faux), point(0, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
      angle(point(1.8, 0, visible=faux), point(0, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
      angle(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), marque="carre", couleur="noir")
      A = point(0, 0, etiquette="bas-gauche")
      E = point(1.8, 0, etiquette="bas")
      D = point(4.8, 0, etiquette="bas-droite")
      B = point(0, 3, etiquette="haut-gauche")
      C = point(4.8, 1.8, etiquette="haut-droite")
      texte(-0.3, 1.5, "a")
      texte(0.9, -0.32, "b")
      texte(3.3, -0.32, "a")
      texte(5.1, 0.9, "b")
      segment(point(0, 3, visible=faux), point(4.8, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      angle(point(4.8, 1.8, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
      texte(0.68, 1.34, "c")
      texte(4.21, 1.08, "c")
      ```

2.
   a. Le triangle $ABD$ est rectangle en $A$, avec ~AB=3~ et ~AD=3+4=7~. Le triangle $BCD$ a pour base ~DC=4~. La hauteur correspondante est la distance entre les droites parallèles $(AB)$ et $(DC)$, soit ~AD=7~.

      Les aires sont $\dfrac{3\times7}{2}=10.5$ et $\dfrac{4\times7}{2}=14$. L'aire du trapèze est ~10.5+14=24.5~.

   b. Les triangles $ABE$ et $DEC$ ont pour aire $\dfrac{3\times4}{2}=6$ chacun. Le triangle $BEC$ est rectangle en $E$, avec ~EB=EC=c~ : son aire est $\dfrac{c^2}{2}$. Donc :

      $$\begin{align*} 6+6+\dfrac{c^2}{2} &= 24.5 \\ \dfrac{c^2}{2} &= 12.5 \\ c^2 &= 25 \end{align*}$$

      On trouve ~c^2=25~, et c'est bien ~3^2+4^2~.

3.
   a. Le triangle $ABD$ a pour base ~AB=a~ et le triangle $BCD$ a pour base ~DC=b~. Ils ont tous les deux pour hauteur ~AD=a+b~. L'aire du trapèze est donc :

      $$\begin{align*} \dfrac{a(a+b)}{2}+\dfrac{b(a+b)}{2} &= \dfrac{(a+b)(a+b)}{2} \\ &= \dfrac{(a+b)^2}{2} \end{align*}$$

   b. Les triangles $ABE$ et $DEC$ ont pour aire $\dfrac{ab}{2}$ chacun. Le triangle $BEC$, rectangle en $E$, a pour aire $\dfrac{c^2}{2}$. L'aire du trapèze est donc :

      $$\dfrac{ab}{2}+\dfrac{ab}{2}+\dfrac{c^2}{2}=ab+\dfrac{c^2}{2}$$

   c. Les deux expressions donnent la même aire. On les multiplie par ~2~, puis on développe :

      $$\begin{align*} (a+b)^2 &= 2ab+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

      **C'est le théorème de Pythagore** : dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés.

4.
   a. Les quatre côtés du quadrilatère central sont les hypoténuses des quatre copies de $T$ : ils mesurent ~c~.

      Chaque sommet de ce quadrilatère est sur un côté du grand carré. De part et d'autre se trouvent les deux angles aigus différents de $T$, dont la somme est $90°$. Il reste $180°-90°=90°$ : chaque angle du quadrilatère est droit.

      C'est donc un carré de côté ~c~.

   b. L'aire du grand carré est ~(a+b)^2~. C'est aussi l'aire des quatre triangles et du carré central :

      $$\begin{align*} (a+b)^2 &= 4\times\dfrac{ab}{2}+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

      Remarque : une diagonale du carré central coupe cette figure en deux trapèzes égaux. Chacun est la figure de Garfield.

5.
   a. Sur la figure, le côté de longueur ~a~ d'un triangle longe le côté de longueur ~b~ du triangle voisin, puis un côté du petit carré. Le petit carré a donc pour côté ~a-b~.
   b. L'aire du grand carré est ~c^2~. C'est aussi l'aire des quatre triangles et du petit carré :

      $$\begin{align*} c^2 &= 4\times\dfrac{ab}{2}+(a-b)^2 \\ &= 2ab+a^2-2ab+b^2 \\ &= a^2+b^2 \end{align*}$$

6.
   a. On trouve ~m^2-n^2=3~, ~2mn=4~ et ~m^2+n^2=5~. Le plus grand côté est ~5~, et ~3^2+4^2=9+16=25=5^2~. D'après la réciproque du théorème de Pythagore, **ce triangle est rectangle**.
   b. On développe le membre de gauche :

      $$\begin{align*} &(m^2-n^2)^2+(2mn)^2 \\ &= m^4-2m^2n^2+n^4+4m^2n^2 \\ &= m^4+2m^2n^2+n^4 \\ &= (m^2+n^2)^2 \end{align*}$$

   c. Comme ~m>n>0~, les nombres ~m^2-n^2~, ~2mn~ et ~m^2+n^2~ sont des entiers strictement positifs. D'après l'égalité et la réciproque du théorème de Pythagore, un triangle qui a ces longueurs pour côtés est rectangle.

      - Avec ~m=3~ et ~n=2~, les côtés sont ~5~, ~12~ et ~13~ : ~25+144=169~.
      - Avec ~m=4~ et ~n=1~, les côtés sont ~15~, ~8~ et ~17~ : ~225+64=289~.
