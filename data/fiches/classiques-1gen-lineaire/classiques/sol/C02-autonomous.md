L'idée : on peut compter les dalles de plusieurs façons. Le calcul littéral montre que les bonnes formules donnent toutes le même résultat.

1. Voici deux découpages possibles, dessinés pour ~n=3~.

   ```figure
   fenetre: -0.2 ; 12.2 ; -0.2 ; 5.2
   taille: moyenne
   description: La bordure du bassin de 3 mètres de côté, découpée de deux façons. À gauche, quatre bandes de 4 dalles qui se suivent autour du bassin. À droite, deux côtés entiers de 5 dalles, en haut et en bas, et deux côtés de 3 dalles sans les coins.
   ---
   polygone(point(1, 1, visible=faux), point(4, 1, visible=faux), point(4, 4, visible=faux), point(1, 4, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
   polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
   polygone(point(4, 0, visible=faux), point(5, 0, visible=faux), point(5, 4, visible=faux), point(4, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
   polygone(point(1, 4, visible=faux), point(5, 4, visible=faux), point(5, 5, visible=faux), point(1, 5, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
   polygone(point(0, 1, visible=faux), point(1, 1, visible=faux), point(1, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
   segment(point(1, 0, visible=faux), point(1, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(1, 4, visible=faux), point(1, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(0, 1, visible=faux), point(1, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(4, 1, visible=faux), point(5, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(2, 0, visible=faux), point(2, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(2, 4, visible=faux), point(2, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(0, 2, visible=faux), point(1, 2, visible=faux), couleur="noir", epaisseur=1)
   segment(point(4, 2, visible=faux), point(5, 2, visible=faux), couleur="noir", epaisseur=1)
   segment(point(3, 0, visible=faux), point(3, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(3, 4, visible=faux), point(3, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(0, 3, visible=faux), point(1, 3, visible=faux), couleur="noir", epaisseur=1)
   segment(point(4, 3, visible=faux), point(5, 3, visible=faux), couleur="noir", epaisseur=1)
   segment(point(4, 0, visible=faux), point(4, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(4, 4, visible=faux), point(4, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(0, 4, visible=faux), point(1, 4, visible=faux), couleur="noir", epaisseur=1)
   segment(point(4, 4, visible=faux), point(5, 4, visible=faux), couleur="noir", epaisseur=1)
   polygone(point(8, 1, visible=faux), point(11, 1, visible=faux), point(11, 4, visible=faux), point(8, 4, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
   polygone(point(7, 0, visible=faux), point(12, 0, visible=faux), point(12, 1, visible=faux), point(7, 1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
   polygone(point(7, 4, visible=faux), point(12, 4, visible=faux), point(12, 5, visible=faux), point(7, 5, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
   polygone(point(7, 1, visible=faux), point(8, 1, visible=faux), point(8, 4, visible=faux), point(7, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
   polygone(point(11, 1, visible=faux), point(12, 1, visible=faux), point(12, 4, visible=faux), point(11, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
   segment(point(8, 0, visible=faux), point(8, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(8, 4, visible=faux), point(8, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(7, 1, visible=faux), point(8, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(11, 1, visible=faux), point(12, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(9, 0, visible=faux), point(9, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(9, 4, visible=faux), point(9, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(7, 2, visible=faux), point(8, 2, visible=faux), couleur="noir", epaisseur=1)
   segment(point(11, 2, visible=faux), point(12, 2, visible=faux), couleur="noir", epaisseur=1)
   segment(point(10, 0, visible=faux), point(10, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(10, 4, visible=faux), point(10, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(7, 3, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1)
   segment(point(11, 3, visible=faux), point(12, 3, visible=faux), couleur="noir", epaisseur=1)
   segment(point(11, 0, visible=faux), point(11, 1, visible=faux), couleur="noir", epaisseur=1)
   segment(point(11, 4, visible=faux), point(11, 5, visible=faux), couleur="noir", epaisseur=1)
   segment(point(7, 4, visible=faux), point(8, 4, visible=faux), couleur="noir", epaisseur=1)
   segment(point(11, 4, visible=faux), point(12, 4, visible=faux), couleur="noir", epaisseur=1)
   ```

   **Premier découpage (à gauche).** On tourne autour du bassin et on coupe la bordure en quatre bandes de même longueur. Chaque bande contient un seul coin, donc ~n+1~ dalles. Il y a ~4(n+1)=4n+4~ dalles.

   **Deuxième découpage (à droite).** On compte deux côtés entiers, de ~n+2~ dalles chacun, puis les deux autres côtés sans les coins, de ~n~ dalles chacun :

   $$\begin{align*} 2(n+2)+2n &= 2n+4+2n \\ &= 4n+4 \end{align*}$$

   **Les deux façons de compter donnent ~u(n)=4n+4~.** On vérifie sur les trois premiers bassins : ~u(1)=8~, ~u(2)=12~ et ~u(3)=16~.

   On pouvait aussi prendre le grand carré, de côté ~n+2~, et enlever le bassin :

   $$\begin{align*} (n+2)^2-n^2 &= n^2+4n+4-n^2 \\ &= 4n+4 \end{align*}$$

2.
   a. Pour tout entier ~n>=1~ :

      $$\begin{align*} u(n+1)-u(n) &= 4(n+1)+4-(4n+4) \\ &= 4n+8-4n-4 \\ &= 4 \end{align*}$$

      La différence est constante. **La suite ~u~ est arithmétique, de raison ~4~.**

      Quand le côté du bassin augmente de ~1~ m, chacun des quatre côtés de la bordure s'allonge d'une dalle. Les coins, eux, sont toujours ~4~. Cela fait bien ~4~ dalles de plus.

   b. ~u(25)=4*25+4=104~. **Il faut ~104~ dalles.**

3. On cherche les entiers ~n~ tels que le nombre de dalles ne dépasse pas ~150~ :

   $$\begin{align*} 4n+4 &\leqslant 150 \\ 4n &\leqslant 146 \\ n &\leqslant 36.5 \end{align*}$$

   Le plus grand entier qui convient est ~36~. Ce bassin demande ~u(36)=4*36+4=148~ dalles, et ~150-148=2~. **Le plus grand bassin a ~36~ m de côté, et il reste ~2~ dalles.** Le bassin suivant demanderait ~152~ dalles : on n'en a pas assez.

4.
   a. La première bordure entoure la dalle grise, un carré de ~1~ m de côté. Chaque bordure ajoute une dalle à gauche et une dalle à droite : le côté du carré augmente de ~2~ m. Avant de poser la bordure numéro ~k~, on a déjà posé ~k-1~ bordures. Le carré à entourer a donc pour côté ~1+2(k-1)=2k-1~ mètres.

      On utilise la formule de la question 1) avec un carré de côté ~2k-1~ :

      $$\begin{align*} v(k) &= 4(2k-1)+4 \\ &= 8k-4+4 \\ &= 8k \end{align*}$$

      Alors ~v(k+1)-v(k)=8(k+1)-8k=8~. La différence est constante. **On a ~v(k)=8k~ : la suite ~v~ est arithmétique, de raison ~8~.** Chaque bordure compte ~8~ dalles de plus que la précédente.

   b. Le côté était de ~1~ m au départ. Il a augmenté de ~2~ m à chaque bordure : ~1+2*10=21~. Le grand carré contient ~21^2=441~ dalles. **Le grand carré a ~21~ m de côté et contient ~441~ dalles en tout.** Il n'a pas été nécessaire d'additionner les dalles des dix bordures.
