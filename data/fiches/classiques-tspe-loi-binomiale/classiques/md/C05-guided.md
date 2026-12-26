En 1935, le statisticien Ronald Fisher décrit l'expérience suivante. Une dame affirme reconnaître, au goût, si l'on a versé dans sa tasse le lait avant le thé ou le thé avant le lait. A-t-elle vraiment ce talent, ou répond-elle au hasard ?

On fixe une règle avant de commencer : **on croit la dame si une personne qui répond au hasard a une probabilité d'au plus ~5~ % de faire aussi bien qu'elle, ou mieux.**

1. Premier protocole : ~8~ tasses. Pour chaque tasse, on tire à pile ou face ce que l'on verse en premier, sans le dire à la dame. Elle goûte et donne une réponse par tasse. On suppose d'abord qu'elle répond au hasard, et on note ~X~ le nombre de réponses justes.
   a. Justifier que ~X~ suit la loi $\mathcal{B}\left(8\,;\dfrac{1}{2}\right)$.
   b. Calculer $P(X=8)$, $P(X\geqslant 7)$ et $P(X\geqslant 6)$.
   c. Combien de réponses justes faut-il, au minimum, pour que l'on croie la dame ?
2. Et si elle a du talent ? On suppose maintenant qu'elle reconnaît chaque tasse avec la probabilité ~0.8~, indépendamment des autres.
   a. Avec les ~8~ tasses et la règle ci-dessus, quelle est la probabilité que l'on croie la dame ? Commenter.
   b. On passe à ~20~ tasses. Si la dame répond au hasard, on note ~S~ le nombre de réponses justes. À la calculatrice, calculer $P(S\geqslant 14)$ et $P(S\geqslant 15)$. Combien de réponses justes faut-il maintenant pour qu'on la croie ?
   c. Avec ~20~ tasses, quelle est la probabilité que l'on croie la dame si elle reconnaît chaque tasse avec la probabilité ~0.8~ ? Commenter.
3. Second protocole, celui de Fisher : ~8~ tasses encore, mais ~4~ de chaque sorte, présentées dans un ordre tiré au hasard. La dame le sait, et doit désigner les ~4~ tasses où le lait a été versé en premier.
   a. Pourquoi le nombre de tasses bien classées ne suit-il plus une loi binomiale ? On pourra supposer que ~7~ tasses sont bien classées, et chercher ce qu'il en est de la huitième.
   b. Combien y a-t-il de façons de désigner ~4~ tasses parmi ~8~ ? Si la dame répond au hasard, quelle est la probabilité que ses ~4~ tasses soient toutes bonnes ?
   c. Si elle répond au hasard, quelle est la probabilité qu'exactement ~3~ des ~4~ tasses désignées soient bonnes ? La croit-on dans ce cas ?
4. Économiser les tasses. On garde le principe de Fisher, avec autant de tasses de chaque sorte : la dame désigne celles où le lait a été versé en premier. Quel est le plus petit nombre de tasses qui permette de croire une dame qui a tout juste ?
5. Bien conclure. La dame a tout juste avec le protocole de Fisher. Un journaliste écrit : « Il n'y a que ~1.4~ % de chances qu'elle ait répondu au hasard. » Expliquer pourquoi cette phrase est fausse, puis la corriger.
