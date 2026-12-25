On apprend au collège à reconnaitre un multiple de ~3~ ou de ~9~ en additionnant ses chiffres. On va démontrer pourquoi cela marche, trouver un critère pour ~11~, puis expliquer un tour de magie.

**Notation.** On note $\overline{abcd}$ le nombre à quatre chiffres qui s'écrit avec les chiffres ~a~, ~b~, ~c~ et ~d~, dans cet ordre. La barre évite de confondre avec un produit. Par exemple, avec ~a=4~, ~b=5~, ~c=1~ et ~d=8~, le nombre $\overline{abcd}$ est ~4518~. On a donc :

$$\overline{abcd}=1000a+100b+10c+d$$

1. Un exemple.
   a. Recopier et compléter les deux nombres manquants :

      $$\begin{align*} 4518 &= 4\times(999+1)+5\times(99+1) \\ &\ \ \ +1\times(9+1)+8 \\ &= 9\times\ldots+\ldots \end{align*}$$

   b. En déduire, sans poser de division, que ~4518~ est un multiple de ~9~.
2. Les critères par ~9~ et par ~3~. On note ~N~ le nombre $\overline{abcd}$ et ~S~ la somme de ses chiffres : ~S=a+b+c+d~.
   a. Montrer que ~N=9(111a+11b+c)+S~.
   b. On suppose que ~S~ est un multiple de ~9~. Montrer que ~N~ est un multiple de ~9~.
   c. On suppose que ~N~ est un multiple de ~9~. Montrer que ~S~ est un multiple de ~9~. Quelle équivalence a-t-on démontrée ? Que devient-elle si on remplace ~9~ par ~3~ ?
   d. Montrer que ~N~ et ~S~ ont le même reste dans la division euclidienne par ~9~. Donner, sans poser la division, le reste de ~7352~.
   e. Un élève affirme : « Si la somme des chiffres d'un nombre est un multiple de ~7~, alors ce nombre est un multiple de ~7~. » Montrer qu'il se trompe.
3. Un critère par ~11~.
   a. Vérifier que ~99~ et ~1001~ sont des multiples de ~11~.
   b. On pose ~T=-a+b-c+d~. En écrivant ~10=11-1~, ~100=99+1~ et ~1000=1001-1~, montrer que ~N=11(91a+9b+c)+T~.
   c. En déduire que ~N~ est un multiple de ~11~ si et seulement si ~T~ est un multiple de ~11~.
   d. Le nombre ~T~ peut être nul ou négatif : ~0=11*0~ et ~-22=11*(-2)~ sont des multiples de ~11~. Le nombre ~9174~ est-il un multiple de ~11~ ? Et un nombre de la forme $\overline{abba}$, comme ~3773~ ?
4. Deux chiffres effacés. Un nombre s'écrit $\overline{5xy\,2}$ : on a effacé les chiffres ~x~ et ~y~. On sait qu'il est multiple de ~9~ et de ~11~.
   a. À l'aide du critère par ~9~, montrer que ~x+y=2~ ou ~x+y=11~.
   b. À l'aide du critère par ~11~, montrer que ~x-y=3~ ou ~x-y=-8~.
   c. En étudiant les quatre cas possibles, trouver le nombre.
5. Un tour de magie. Une spectatrice choisit en secret un nombre d'au moins trois chiffres, puis mélange ses chiffres pour obtenir un autre nombre. Elle soustrait le plus petit du plus grand. Dans le résultat, elle cache un chiffre **non nul**, puis elle annonce la somme des autres chiffres. Le magicien donne aussitôt le chiffre caché.
   a. La spectatrice choisit ~7352~ et le mélange en ~2357~. Calculer la différence, puis la somme des chiffres de cette différence.
   b. On admet que les résultats de la question 2) sont vrais quel que soit le nombre de chiffres. Montrer que la différence est toujours un multiple de ~9~.
   c. Une autre spectatrice annonce ~13~. Quel chiffre a-t-elle caché ? Expliquer la méthode du magicien.
   d. Pourquoi le chiffre caché ne doit-il pas être ~0~ ?
6. En Python, `n // 10` donne le quotient de la division euclidienne de `n` par `10`, et `n % 10` donne son reste. La fonction `somme(n)` doit renvoyer la somme des chiffres de l'entier `n`.

   ```python
   def somme(n):
       s = 0
       while n > 0:
           s = s + ......
           n = ......
       return s
   ```

   a. Que valent `4518 % 10` et `4518 // 10` ?
   b. Compléter les pointillés.
   c. Quel test, écrit avec `somme(n)`, permet de savoir si `n` est un multiple de `9` ?
