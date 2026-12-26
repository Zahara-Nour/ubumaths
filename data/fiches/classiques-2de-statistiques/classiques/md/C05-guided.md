En 1991, le sociologue Scott Feld a publié un constat étonnant : le plus souvent, nos amis ont en moyenne plus d'amis que nous. On l'étudie sur un petit réseau.

Cinq personnes s'appellent A, B, C, D et E. Un segment relie deux personnes qui sont amies. L'amitié est réciproque : si A est amie avec B, alors B est amie avec A.

```figure
fenetre: -2.6 ; 2.6 ; -1.6 ; 1.6
taille: petite
description: Réseau de cinq points nommés A, B, C, D et E. Cinq segments relient A et B, A et C, A et D, A et E, B et C.
---
A = point(0, 0, etiquette="haut")
B = point(1.8, 1, etiquette="droite")
C = point(1.8, -1, etiquette="droite")
D = point(-1.8, 1, etiquette="gauche")
E = point(-1.8, -1, etiquette="gauche")
segment(A, B, couleur="bleu")
segment(A, C, couleur="bleu")
segment(A, D, couleur="bleu")
segment(A, E, couleur="bleu")
segment(B, C, couleur="bleu")
```

1. Compter les amis.
   a. Donner le nombre d'amis de chaque personne.
   b. Calculer la moyenne ~m~ de ces cinq nombres.
   c. Combien y a-t-il d'amitiés, c'est-à-dire de segments ? Pourquoi la somme des nombres d'amis en est-elle le double ?
   d. Les amis de A sont B, C, D et E. Calculer la moyenne de leurs nombres d'amis. Faire de même pour les amis de B, de C, de D et de E.
   e. Combien de personnes ont moins d'amis que leurs amis en moyenne ?
2. La liste des amis d'amis. Chaque personne écrit le nombre d'amis de chacun de ses amis. Par exemple, B écrit deux nombres : celui de A et celui de C. On réunit les cinq listes.
   a. Recopier et compléter le tableau.

      | Personne | A | B | C | D | E |
      | --- | --- | --- | --- | --- | --- |
      | Nombre d'amis |  |  |  |  |  |
      | Nombre de fois citée |  |  |  |  |  |

   b. Combien y a-t-il de nombres dans la liste réunie ? Montrer que leur somme est ~4^2+2^2+2^2+1^2+1^2~.
   c. Calculer la moyenne ~M~ de la liste réunie. La comparer avec ~m~.
   d. Expliquer pourquoi ~M~ est plus grande.
3. Deux cas à étudier.
   a. Cinq autres personnes sont assises en cercle. Chacune est amie avec ses deux voisines, et seulement avec elles. Calculer ~m~ et ~M~.
   b. On revient à un réseau quelconque, où chaque personne a au moins un ami. On choisit une personne qui a le plus grand nombre d'amis. Peut-elle avoir moins d'amis que ses amis en moyenne ? Conclure : est-ce possible pour tout le monde à la fois ?
4. L'écart type explique tout. Un réseau a ~N~ personnes, qui ont toutes au moins un ami. On note ~m~ la moyenne des nombres d'amis, ~q~ la moyenne de leurs carrés et ~s~ leur écart type. Rappel : $s^2$ est la moyenne des carrés des écarts à ~m~.
   a. Une personne a ~k~ amis. Développer ~(k-m)^2~.
   b. En prenant la moyenne sur les ~N~ personnes, montrer que ~s^2=q-m^2~. Vérifier avec le réseau de départ.
   c. Une personne qui a ~k~ amis est citée ~k~ fois dans la liste réunie. Exprimer en fonction de ~N~, ~m~ et ~q~ l'effectif de cette liste, puis la somme de ses nombres. En déduire que $M=\dfrac{q}{m}$.
   d. Montrer que $M=m+\dfrac{s^2}{m}$. Vérifier avec le réseau de départ.
   e. En déduire que $M\geqslant m$. Quand a-t-on l'égalité ?
5. Une vedette. Dans un réseau de ~101~ personnes, une vedette est amie avec les ~100~ autres. Ces ~100~ personnes n'ont pas d'autre ami.
   a. Calculer ~m~, arrondie au centième.
   b. Calculer ~M~. Combien de personnes ont moins d'amis que leurs amis en moyenne ?
6. La même idée ailleurs. Un lycée a deux options : un groupe de ~10~ élèves et un groupe de ~30~ élèves. Personne n'est dans les deux groupes.
   a. Calculer la moyenne des effectifs des deux groupes.
   b. On demande à chaque élève l'effectif de son groupe. Calculer la moyenne des ~40~ réponses.
   c. Retrouver ce résultat avec la formule de la question 4) d).
   d. Pourquoi a-t-on souvent l'impression que les bus sont pleins ?
