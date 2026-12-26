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

Chaque personne écrit le nombre d'amis de chacun de ses amis. Par exemple, B écrit deux nombres : celui de A et celui de C. On réunit toutes ces listes en une seule : c'est la **liste des amis d'amis**. On note ~m~ la moyenne des nombres d'amis de toutes les personnes, et ~M~ la moyenne de la liste des amis d'amis.

1. Calculer ~m~ et ~M~ pour ce réseau. Expliquer pourquoi ~M~ est plus grande que ~m~.
2. Deux cas à étudier.
   a. Cinq personnes sont assises en cercle. Chacune est amie avec ses deux voisines, et seulement avec elles. Calculer ~m~ et ~M~.
   b. Dans un réseau, chaque personne a au moins un ami. Est-il possible que chacune ait strictement moins d'amis que ses amis en moyenne ? On pourra s'intéresser à une personne qui a le plus grand nombre d'amis.
3. Cas général. Un réseau a ~N~ personnes, qui ont toutes au moins un ami. On note ~q~ la moyenne des carrés des nombres d'amis, et ~s~ l'écart type des nombres d'amis. Rappel : $s^2$ est la moyenne des carrés des écarts à ~m~.
   a. Une personne a ~k~ amis. Développer ~(k-m)^2~, puis démontrer que ~s^2=q-m^2~.
   b. Démontrer que $M=m+\dfrac{s^2}{m}$. On pourra compter combien de fois une personne qui a ~k~ amis est citée. Que peut-on en déduire sur ~m~ et ~M~ ?
4. Deux applications.
   a. Dans un réseau de ~101~ personnes, une vedette est amie avec les ~100~ autres, qui n'ont pas d'autre ami. Calculer ~m~, arrondie au centième, et ~M~.
   b. Un lycée a deux options : un groupe de ~10~ élèves et un groupe de ~30~ élèves. Personne n'est dans les deux groupes. Calculer la moyenne des deux effectifs. On demande ensuite à chaque élève l'effectif de son groupe : calculer la moyenne des ~40~ réponses. Expliquer la différence.
