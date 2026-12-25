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

1. Counting friends.
   a. Give the number of friends of each person.
   b. Work out the mean ~m~ of these five numbers.
   c. How many friendships, that is segments, are there? Why is the sum of the numbers of friends twice this number?
   d. The friends of A are B, C, D and E. Work out the mean of their numbers of friends. Do the same for the friends of B, of C, of D and of E.
   e. How many people have fewer friends than their friends have on average?
2. The list of friends of friends. Each person writes down the number of friends of each of their friends. For example, B writes two numbers: the one for A and the one for C. We put the five lists together.
   a. Copy and complete the table.

      | Person | A | B | C | D | E |
      | --- | --- | --- | --- | --- | --- |
      | Number of friends |  |  |  |  |  |
      | Number of times listed |  |  |  |  |  |

   b. How many numbers are there in the combined list? Show that their sum is ~4^2+2^2+2^2+1^2+1^2~.
   c. Work out the mean ~M~ of the combined list. Compare it with ~m~.
   d. Explain why ~M~ is greater.
3. Two cases to study.
   a. Five other people are sitting in a circle. Each one is friends with their two neighbours, and only with them. Work out ~m~ and ~M~.
   b. We go back to any network where each person has at least one friend. We choose a person who has the greatest number of friends. Can this person have fewer friends than their friends have on average? Conclude: is it possible for everyone at once?
4. The standard deviation explains everything. A network has ~N~ people, who all have at least one friend. Let ~m~ be the mean of the numbers of friends, ~q~ the mean of their squares and ~s~ their standard deviation. Reminder: $s^2$ is the mean of the squared deviations from ~m~.
   a. A person has ~k~ friends. Expand ~(k-m)^2~.
   b. By taking the mean over the ~N~ people, show that ~s^2=q-m^2~. Check with the original network.
   c. A person who has ~k~ friends is listed ~k~ times in the combined list. Express in terms of ~N~, ~m~ and ~q~ how many numbers this list has, then the sum of its numbers. Deduce that $M=\dfrac{q}{m}$.
   d. Show that $M=m+\dfrac{s^2}{m}$. Check with the original network.
   e. Deduce that $M\geqslant m$. When do we have equality?
5. A star. In a network of ~101~ people, a star is friends with the ~100~ others. These ~100~ people have no other friend.
   a. Work out ~m~, to two decimal places.
   b. Work out ~M~. How many people have fewer friends than their friends have on average?
6. The same idea elsewhere. A school has two optional courses: a group of ~10~ students and a group of ~30~ students. Nobody is in both groups.
   a. Work out the mean of the sizes of the two groups.
   b. Each student is asked the size of their group. Work out the mean of the ~40~ answers.
   c. Find this result again with the formula of question 4) d).
   d. Why do we often feel that buses are full?
