On raconte que l'Allemand Carl Friedrich Gauss (1777-1855), encore écolier, a étonné son maître en trouvant presque aussitôt la somme de tous les entiers de ~1~ à ~100~. L'histoire a sans doute été embellie, mais l'idée est belle. Cet exercice la fait retrouver, puis l'utilise pour compter vite.

1. L'idée de Gauss. On cherche la somme $1+2+3+\ldots+100$ sans faire toutes les additions. On groupe les nombres par paires : le premier avec le dernier, le deuxième avec l'avant-dernier, et ainsi de suite.
   a. Calculer ~1+100~, ~2+99~ et ~3+98~. Que remarque-t-on ?
   b. Combien de paires forme-t-on avec les ~100~ nombres ?
   c. En déduire la somme cherchée.
2. Une formule. Pour tout entier ~n>=1~, on note ~S(n)~ la somme des entiers de ~1~ à ~n~. Par exemple, ~S(3)=1+2+3=6~. Sur la figure, le même escalier est dessiné deux fois : en bleu, puis en orange, retourné. Ses lignes comptent ~1~, ~2~, ~3~ et ~4~ carreaux.

   ```figure
   fenetre: -0.2 ; 5.2 ; -0.2 ; 4.2
   taille: petite
   description: Deux escaliers identiques faits de carreaux, l'un bleu, l'autre orange. Chacun a des lignes de 1, 2, 3 et 4 carreaux. L'escalier orange est retourné et s'emboîte contre le bleu.
   ---
   pour i de 0 a 0:
       polygone(point(i, 3, visible=faux), point(i+1, 3, visible=faux), point(i+1, 3+1, visible=faux), point(i, 3+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 1 a 4:
       polygone(point(i, 3, visible=faux), point(i+1, 3, visible=faux), point(i+1, 3+1, visible=faux), point(i, 3+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   pour i de 0 a 1:
       polygone(point(i, 2, visible=faux), point(i+1, 2, visible=faux), point(i+1, 2+1, visible=faux), point(i, 2+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 2 a 4:
       polygone(point(i, 2, visible=faux), point(i+1, 2, visible=faux), point(i+1, 2+1, visible=faux), point(i, 2+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   pour i de 0 a 2:
       polygone(point(i, 1, visible=faux), point(i+1, 1, visible=faux), point(i+1, 1+1, visible=faux), point(i, 1+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 3 a 4:
       polygone(point(i, 1, visible=faux), point(i+1, 1, visible=faux), point(i+1, 1+1, visible=faux), point(i, 1+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   pour i de 0 a 3:
       polygone(point(i, 0, visible=faux), point(i+1, 0, visible=faux), point(i+1, 0+1, visible=faux), point(i, 0+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
   pour i de 4 a 4:
       polygone(point(i, 0, visible=faux), point(i+1, 0, visible=faux), point(i+1, 0+1, visible=faux), point(i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
   ```

   a. Expliquer sur la figure pourquoi ~2*S(4)=4*5~.
   b. On imagine la même figure avec deux escaliers de ~n~ lignes. Recopier et compléter l'égalité $2\times S(n)=n\times\ldots$ En déduire que $S(n)=\dfrac{n(n+1)}{2}$.
   c. Retrouver ~S(100)~ avec cette formule, puis calculer $S(1\,000)$.
3. Un défi d'épargne. On met ~1~ € dans une tirelire la première semaine, ~2~ € la deuxième, ~3~ € la troisième, et ainsi de suite. Au bout de ~n~ semaines, la tirelire contient donc ~S(n)~ euros.
   a. Combien d'argent contient la tirelire au bout des ~52~ semaines d'une année ?
   b. Calculer ~S(44)~ et ~S(45)~. Au bout de combien de semaines la tirelire contient-elle au moins $1\,000$ € pour la première fois ?
   c. Calculer ~S(1)~, ~S(2)~ et ~S(3)~. La suite ~S~ est-elle arithmétique ? Et la suite des sommes versées chaque semaine ?
4. Un amphithéâtre. Il compte ~30~ rangs. Le premier rang a ~20~ places, et chaque rang a ~2~ places de plus que le précédent. On note ~u(n)~ le nombre de places du rang ~n~. On cherche le nombre total de places.
   a. Exprimer ~u(n+1)~ en fonction de ~u(n)~. Quelle est la nature de la suite ~u~ ? Montrer que ~u(n)=18+2n~, puis calculer le nombre de places du dernier rang.
   b. Quel est le premier rang qui a au moins ~50~ places ?
   c. On groupe les rangs par paires, comme Gauss. Combien de places ont ensemble le premier et le dernier rang ? Le deuxième et l'avant-dernier ? Expliquer pourquoi chaque paire donne le même total.
   d. Combien y a-t-il de paires de rangs ? En déduire le nombre total de places.
