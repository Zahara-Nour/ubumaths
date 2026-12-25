Un nombre premier est un entier naturel qui a exactement deux diviseurs : ~1~ et lui-même. La liste commence par ~2~, ~3~, ~5~, ~7~, ~11~, ~13~… S'arrête-t-elle un jour ? Le mathématicien grec Euclide a répondu il y a environ ~2300~ ans.

1. Une fausse piste. On multiplie les premiers nombres premiers, puis on ajoute ~1~.
   a. Calculer ~2*3+1~, ~2*3*5+1~ et ~2*3*5*7+1~. Vérifier que les résultats sont premiers.
   b. On admet que ~2*3*5*7*11+1~ est premier aussi. Un élève affirme : « On obtient toujours un nombre premier. » Calculer ~2*3*5*7*11*13+1~, puis diviser le résultat par ~59~. Que peut-on en conclure ?
2. Un résultat utile. Soit ~n~ un entier, avec ~n>=2~. On note ~d~ le plus petit diviseur de ~n~ strictement supérieur à ~1~.
   a. Donner ~d~ pour ~n=15~, ~n=49~ et ~n=13~.
   b. On suppose que ~d~ n'est pas premier. Il a alors un diviseur ~q~ tel que ~1<q<d~. Montrer que ~q~ est aussi un diviseur de ~n~.
   c. Expliquer pourquoi c'est impossible. Que vient-on de démontrer sur les entiers supérieurs ou égaux à ~2~ ?
3. La démonstration d'Euclide. On raisonne par l'absurde : on suppose qu'il n'y a qu'un nombre fini de nombres premiers. On peut alors en écrire la liste complète. On note ~P~ le produit de tous les nombres de cette liste, et ~N=P+1~.
   a. Expliquer pourquoi ~N~ a un diviseur premier ~p~, et pourquoi ~p~ divise aussi ~P~.
   b. En déduire que ~p~ divise ~N-P~. Pourquoi est-ce impossible ?
   c. Conclure.
4. Une machine à nombres premiers. On part du nombre ~2~. À chaque étape, on multiplie tous les nombres déjà trouvés, on ajoute ~1~, et on garde le plus petit diviseur premier du résultat.
   a. Vérifier que les trois nombres suivants sont ~3~, ~7~ et ~43~.
   b. Trouver les deux nombres d'après. Pour le second, on admet que le résultat à étudier n'a aucun diviseur premier inférieur à ~50~.
   c. Expliquer pourquoi la machine donne à chaque étape un nombre premier nouveau. Les donne-t-elle dans l'ordre ?
5. Des déserts sans nombre premier.
   a. On a ~2*3*4*5=120~. Sans poser de division, expliquer pourquoi ~122~, ~123~, ~124~ et ~125~ ne sont pas premiers.
   b. On note $A=2\times3\times4\times\ldots\times101$ le produit de tous les entiers de ~2~ à ~101~. Soit ~k~ un entier compris entre ~2~ et ~101~. Montrer que ~A+k~ est un multiple de ~k~, et qu'il n'est pas premier.
   c. Combien d'entiers qui se suivent, sans aucun nombre premier, a-t-on trouvés ? Est-ce en contradiction avec la question 3) ?
6. Prolongement. Un nombre premier différent de ~2~ est impair. Il s'écrit donc ~4m+1~ ou ~4m+3~, où ~m~ est un entier naturel. On va montrer qu'il y a une infinité de nombres premiers de la forme ~4m+3~.
   a. Donner les cinq premiers nombres premiers de la forme ~4m+3~.
   b. Montrer que le produit ~(4m+1)(4r+1)~ est un multiple de ~4~, plus ~1~, où ~m~ et ~r~ sont des entiers naturels.
   c. On suppose qu'il n'y a qu'un nombre fini de nombres premiers de la forme ~4m+3~. On note ~B~ le produit de tous ces nombres, et ~C=4B-1~. Montrer que ~C=4(B-1)+3~.
   d. On admet que ~C~ est un produit de nombres premiers. Montrer que l'un d'eux au moins est de la forme ~4m+3~.
   e. En déduire une contradiction, puis conclure.
