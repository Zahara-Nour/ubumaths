In 1991, the sociologist Scott Feld published a surprising observation: most of the time, our friends have more friends than we do, on average. We study it on a small network.

Five people are called A, B, C, D and E. A line segment joins two people who are friends. Friendship works both ways: if A is friends with B, then B is friends with A.

```figure
fenetre: -2.6 ; 2.6 ; -1.6 ; 1.6
taille: petite
description: Network of five points named A, B, C, D and E. Five segments join A and B, A and C, A and D, A and E, B and C.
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

Each person writes down the number of friends of each of their friends. For example, B writes two numbers: the one for A and the one for C. We put all these lists together into a single one: this is the **list of friends of friends**. Let ~m~ be the mean of the numbers of friends of all the people, and ~M~ the mean of the list of friends of friends.

1. Work out ~m~ and ~M~ for this network. Explain why ~M~ is greater than ~m~.
2. Two cases to study.
   a. Five people are sitting in a circle. Each one is friends with their two neighbours, and only with them. Work out ~m~ and ~M~.
   b. In a network, each person has at least one friend. Is it possible for each person to have strictly fewer friends than their friends have on average? You may look at a person who has the greatest number of friends.
3. General case. A network has ~N~ people, who all have at least one friend. Let ~q~ be the mean of the squares of the numbers of friends, and ~s~ the standard deviation of the numbers of friends. Reminder: $s^2$ is the mean of the squared deviations from ~m~.
   a. A person has ~k~ friends. Expand ~(k-m)^2~, then prove that ~s^2=q-m^2~.
   b. Prove that $M=m+\dfrac{s^2}{m}$. You may count how many times a person who has ~k~ friends is listed. What can we deduce about ~m~ and ~M~?
4. Two applications.
   a. In a network of ~101~ people, a star is friends with the ~100~ others, who have no other friend. Work out ~m~, to two decimal places, and ~M~.
   b. A school has two optional courses: a group of ~10~ students and a group of ~30~ students. Nobody is in both groups. Work out the mean of the two sizes. Each student is then asked the size of their group: work out the mean of the ~40~ answers. Explain the difference.
