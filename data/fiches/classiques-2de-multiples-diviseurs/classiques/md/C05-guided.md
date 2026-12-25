Les **diviseurs stricts** d'un entier naturel sont ses diviseurs positifs autres que lui-même. Un entier est **parfait** s'il est égal à la somme de ses diviseurs stricts. Par exemple, les diviseurs stricts de ~6~ sont ~1~, ~2~ et ~3~, et ~1+2+3=6~ : ~6~ est parfait. Les mathématiciens grecs de l'Antiquité s'intéressaient déjà à ces nombres.

1. Premiers essais.
   a. Montrer que ~28~ est parfait.
   b. Un entier est **abondant** si la somme de ses diviseurs stricts est plus grande que lui, et **déficient** si elle est plus petite. Classer ~8~ et ~12~.
   c. Un nombre premier peut-il être parfait ?
2. Additionner des puissances de ~2~. On rappelle que $2^0=1$. Pour un entier naturel ~k~, on note $S=1+2+4+\ldots+2^k$ la somme des puissances de ~2~, de ~1~ à ~2^k~.
   a. Calculer ~S~ pour ~k=3~, puis pour ~k=4~.
   b. Écrire ~2S~ comme une somme de puissances de ~2~. En calculant ~2S-S~, montrer que ~S=2^{k+1}-1~.
   c. On admet que les diviseurs de ~2^k~ sont ~1~, ~2~, ~4~, et ainsi de suite jusqu'à ~2^k~. Montrer qu'une puissance de ~2~ n'est jamais parfaite.
3. La règle d'Euclide. Soit ~k~ un entier, avec ~k>=1~, et ~p=2^{k+1}-1~. Euclide a démontré ceci : **si ~p~ est premier, alors ~n=2^k*p~ est parfait**.
   a. Calculer ~p~ et ~n~ pour ~k=1~, ~k=2~ et ~k=4~.
   b. On suppose que ~p~ est premier. On admet que les diviseurs de ~n~ sont d'une part ~1~, ~2~, ~4~, …, ~2^k~, et d'autre part ~p~, ~2p~, ~4p~, …, ~2^k*p~. Montrer que la somme de tous ces diviseurs est $(1+2+\ldots+2^k)(1+p)$.
   c. En déduire que cette somme est égale à ~2n~, puis que ~n~ est parfait.
   d. Pour ~k=3~, la règle s'applique-t-elle ? Le nombre ~2^k*p~ est-il parfait dans ce cas ?
   e. Étudier les cas ~k=5~, ~k=6~ et ~k=12~. On admet que ~8191~ est premier. Quels nouveaux nombres parfaits trouve-t-on ?
4. Une autre écriture. On remarque que ~6=1+2+3~ et que ~28=1+2+3+4+5+6+7~.
   a. Soit $T=1+2+3+\ldots+p$ la somme des entiers de ~1~ à ~p~. En écrivant cette somme à l'endroit, puis à l'envers, montrer que $T=\dfrac{p(p+1)}{2}$.
   b. En déduire que tout nombre ~n~ obtenu par la règle d'Euclide est la somme des entiers de ~1~ à ~p~.
5. En Python, `range(1, n)` parcourt les entiers de `1` à `n - 1`, et `n % d` donne le reste de la division euclidienne de `n` par `d`. Le programme suivant doit afficher tous les nombres parfaits jusqu'à `1000`.

   ```python
   def somme_diviseurs(n):
       s = 0
       for d in range(1, n):
           if ...... :
               s = ......
       return s


   for n in range(2, 1001):
       if ...... :
           print(n)
   ```

   a. Compléter les pointillés.
   b. Exécuter ce programme sur un ordinateur. Qu'affiche-t-il ?
6. Deux entiers différents sont **amis** si chacun est égal à la somme des diviseurs stricts de l'autre. Montrer que ~220~ et ~284~ sont amis.
