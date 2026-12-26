On raconte que l'Allemand Carl Friedrich Gauss (1777-1855), encore écolier, a étonné son maître en trouvant presque aussitôt la somme de tous les entiers de ~1~ à ~100~. L'histoire a sans doute été embellie, mais l'idée est belle : grouper les nombres par paires, le premier avec le dernier, le deuxième avec l'avant-dernier, et ainsi de suite.

1. Utiliser cette idée pour calculer $1+2+3+\ldots+100$.
2. Pour tout entier ~n>=1~, on note ~S(n)~ la somme des entiers de ~1~ à ~n~. Sur la figure, deux escaliers identiques représentent chacun ~S(4)~. L'escalier orange est retourné.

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

   a. En imaginant la même figure avec deux escaliers de ~n~ lignes, montrer que $S(n)=\dfrac{n(n+1)}{2}$.
   b. Calculer $S(1\,000)$.
3. Un défi d'épargne. On met ~1~ € dans une tirelire la première semaine, ~2~ € la deuxième, ~3~ € la troisième, et ainsi de suite.
   a. Combien d'argent contient la tirelire au bout des ~52~ semaines d'une année ?
   b. Au bout de combien de semaines contient-elle au moins $1\,000$ € pour la première fois ? On pourra essayer plusieurs valeurs de ~n~.
   c. La suite ~S~ est-elle arithmétique ?
4. Un amphithéâtre compte ~30~ rangs. Le premier rang a ~20~ places, et chaque rang a ~2~ places de plus que le précédent. On note ~u(n)~ le nombre de places du rang ~n~.
   a. Exprimer ~u(n)~ en fonction de ~n~. Combien de places a le dernier rang ?
   b. Quel est le premier rang qui a au moins ~50~ places ?
   c. Calculer le nombre total de places de l'amphithéâtre en groupant les rangs par paires. Expliquer pourquoi la méthode fonctionne.
