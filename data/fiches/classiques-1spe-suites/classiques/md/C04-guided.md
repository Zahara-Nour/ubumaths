On choisit un entier ~u_0~ strictement positif, puis on calcule chaque terme à partir du précédent :

- si ~u_n~ est pair, alors ~u_{n+1}=u_n/2~ ;
- si ~u_n~ est impair, alors ~u_{n+1}=3u_n+1~.

On appelle **temps de vol** le nombre d'étapes nécessaires pour atteindre ~1~ pour la première fois, et **altitude maximale** le plus grand terme rencontré.

1. On part de ~u_0=7~.
   a. Calculer les termes de la suite jusqu'à obtenir ~1~.
   b. Donner le temps de vol et l'altitude maximale de ~7~.
2. On poursuit le calcul après avoir atteint ~1~. Que se passe-t-il ? La suite semble-t-elle se rapprocher d'un nombre ?
3. Déterminer le temps de vol de ~32~, puis celui de ~2^k~, où ~k~ est un entier naturel.
4. La fonction `temps_de_vol(n)` doit renvoyer le temps de vol de l'entier `n`.

   ```python
   def temps_de_vol(n):
       u = n
       t = 0
       while ......... :
           if u % 2 == 0:
               u = u // 2
           else:
               u = .........
           t = .........
       return t
   ```

   a. Compléter les pointillés, puis donner le temps de vol de ~27~.
   b. Écrire une fonction `altitude(n)` qui renvoie l'altitude maximale de `n`. Donner celle de ~27~.
5. On part d'un entier de la forme ~4k+1~, où ~k~ est un entier et ~k>=1~.
   a. Montrer qu'au bout de trois étapes, on obtient ~3k+1~.
   b. Comparer ce résultat à l'entier de départ. Vérifier avec l'entier ~13~.
6. Un élève a vérifié par un programme que tous les entiers de ~1~ à ~10000~ finissent par atteindre ~1~. A-t-il démontré que c'est vrai pour tous les entiers strictement positifs ?
