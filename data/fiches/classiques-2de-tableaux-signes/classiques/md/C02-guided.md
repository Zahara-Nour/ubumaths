On cherche les nombres réels ~x~ non nuls tels que $\dfrac{1}{x}\leqslant1$. Voici ce qu'on lit dans une copie :

« Je multiplie par ~x~ : $1\leqslant x$. Les solutions sont les nombres de $[1\,;+\infty[$. »

Le calcul semble juste. Pourtant, la réponse est fausse.

1. Tester la réponse.
   a. L'inéquation $\dfrac{1}{x}\leqslant1$ est-elle vraie pour ~x=2~ ? pour $x=\dfrac{1}{2}$ ? pour ~x=-1~ ?
   b. Un de ces trois nombres est un contre-exemple : il montre que la réponse de la copie est fausse. Lequel ? Expliquer.
2. Trouver l'erreur.
   a. On part de l'inégalité ~2<3~. Multiplier les deux membres par ~5~, puis par ~-5~. Écrire à chaque fois une inégalité vraie entre les deux résultats.
   b. Que faut-il savoir sur un nombre avant de multiplier une inéquation par ce nombre ?
   c. Qu'est-ce que la copie suppose sur ~x~ sans le dire ?
3. Deux méthodes justes pour résoudre $\dfrac{1}{x}\leqslant1$.
   a. Première méthode : séparer deux cas. Résoudre l'inéquation quand ~x>0~, puis quand ~x<0~.
   b. En déduire l'ensemble des solutions. Quels nombres la copie a-t-elle oubliés ?
   c. Seconde méthode : comparer à zéro. Montrer que, pour ~x~ non nul, $\dfrac{1}{x}-1=\dfrac{1-x}{x}$.
   d. Dresser le tableau de signes de ce quotient. Retrouver l'ensemble des solutions.
4. Une autre inéquation : $\dfrac{2x+1}{x-3}\geqslant1$, avec ~x~ différent de ~3~.
   a. On multiplie par ~x-3~ sans réfléchir au signe. Quelle inéquation obtient-on ? Quels nombres trouve-t-on ?
   b. Tester ~x=0~, puis ~x=-5~, dans l'inéquation de départ. Que peut-on en conclure ?
   c. Montrer que, pour ~x~ différent de ~3~ :

      $$\dfrac{2x+1}{x-3}-1=\dfrac{x+4}{x-3}$$

   d. Dresser un tableau de signes, puis donner l'ensemble des solutions.
5. Diviser : le même piège.
   a. Pour résoudre ~x^2>3x~, on divise par ~x~ et on trouve ~x>3~. Montrer que ~-1~ est une solution perdue.
   b. Factoriser ~x^2-3x~. Résoudre ~x^2>3x~ avec un tableau de signes.
   c. Résoudre l'équation ~x^2=3x~. Quelle solution perd-on quand on divise par ~x~ ?
   d. Pourquoi a-t-on le droit de multiplier l'inéquation $\dfrac{4}{x^2+1}\geqslant2$ par ~x^2+1~, sans séparer de cas ? La résoudre.
6. Avec Python. La fonction `vraie(x)` teste l'inéquation $\dfrac{1}{x}\leqslant1$. La fonction `copie(x)` teste la réponse de la copie. Chacune renvoie `True` ou `False`.

   ```python
   def vraie(x):
       return 1 / x <= 1

   def copie(x):
       return x >= 1

   for k in range(-30, 31):
       x = k / 10
       if x != 0:
           if vraie(x) != copie(x):
               print(x)
   ```

   a. Quels nombres le programme teste-t-il ? Pourquoi a-t-on écrit `if x != 0` ?
   b. À quelle condition un nombre est-il affiché ? Quels nombres le programme affiche-t-il ? Combien y en a-t-il ?
   c. Que nous apprend cet affichage sur l'erreur de la copie ?
   d. Pour une autre inéquation, un programme du même genre n'affiche rien. Est-ce une preuve que la réponse testée est juste ?
