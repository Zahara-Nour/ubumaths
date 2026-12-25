En Amérique du Nord, certaines cigales passent presque toute leur vie sous terre. Dans une même population, elles sortent toutes la même année, puis il faut attendre ~13~ ans, ou ~17~ ans selon l'espèce, pour voir sortir la génération suivante.

1. Une sortie commune. En 2024, une population de cycle ~13~ ans et une population de cycle ~17~ ans sont sorties la même année. On cherche au bout de combien d'années cela se reproduira.
   a. La population de cycle ~17~ ans sort de nouveau au bout de ~17k~ années, où ~k~ est un entier, avec ~k>=1~. En écrivant ~17k=13k+4k~, montrer que ~17k~ est un multiple de ~13~ si et seulement si ~4k~ est un multiple de ~13~.
   b. Vérifier que ~4k~ n'est pas un multiple de ~13~ pour ~k~ allant de ~1~ à ~12~.
   c. En déduire le nombre d'années à attendre, puis l'année de la prochaine sortie commune.
2. Une hypothèse sur les prédateurs. Des biologistes ont proposé une explication, encore discutée : ces cycles aideraient les cigales à éviter des prédateurs, qui seraient nombreux tous les ~p~ ans. On suppose que des cigales de cycle ~n~ ans sortent une année où les prédateurs sont nombreux. La rencontre suivante a lieu au bout d'un nombre d'années égal au **plus petit multiple commun non nul** de ~n~ et ~p~. Par exemple, pour ~n=12~ et ~p=5~, c'est ~60~.
   a. Recopier et compléter le tableau de ces nombres d'années.

      | | $p=2$ | $p=3$ | $p=4$ | $p=5$ | $p=6$ |
      | --- | --- | --- | --- | --- | --- |
      | $n=12$ | $12$ | $12$ | $12$ | $60$ | $12$ |
      | $n=13$ | … | … | … | … | … |
      | $n=14$ | $14$ | $42$ | $28$ | $70$ | $42$ |
      | $n=15$ | … | … | … | … | … |
      | $n=16$ | $16$ | $48$ | $16$ | $80$ | $48$ |
      | $n=17$ | … | … | … | … | … |
      | $n=18$ | $18$ | $18$ | $36$ | $90$ | $18$ |

   b. Que se passe-t-il quand le nombre du tableau est égal à ~n~ ? Quelles valeurs de ~n~ évitent cette situation pour tous les prédateurs du tableau ?
3. Le cas général. Soit ~n~ un nombre premier et ~p~ un entier tel que ~1<p<n~. On note ~M~ le plus petit multiple commun non nul de ~n~ et ~p~. On va démontrer que ~M=n*p~.
   a. On écrit la division euclidienne de ~n*p~ par ~M~ : ~n*p=q*M+r~, avec ~0<=r<M~. Montrer que ~r~ est un multiple de ~n~ et de ~p~.
   b. En déduire que ~r=0~.
   c. Comme ~M~ est un multiple de ~n~ et de ~p~, il existe deux entiers ~s~ et ~t~ tels que ~M=n*s~ et ~M=p*t~. Montrer que ~p=q*s~ et ~n=q*t~.
   d. En déduire que ~q=1~, puis conclure. Retrouver ainsi le résultat de la question 1) c).
4. En Python, `m % p` donne le reste de la division euclidienne de `m` par `p`, et `!=` signifie « différent de ». La fonction `rencontre(n, p)` doit renvoyer le plus petit multiple commun non nul de `n` et `p`.

   ```python
   def rencontre(n, p):
       m = n
       while ...... :
           m = ......
       return m
   ```

   a. Compléter les pointillés.
   b. Donner les valeurs successives de `m` quand on exécute `rencontre(17, 5)`.
   c. Pourquoi est-on sûr que la boucle s'arrête ?
5. Une autre population de cycle ~17~ ans est sortie en 2021. On la compare à la population de cycle ~13~ ans sortie en 2024.
   a. Écrire les années de sortie de chaque population jusqu'en 2090. Quelle est leur première sortie commune ?
   b. Quelle sera la sortie commune suivante ?
6. Au bout de combien d'années deux populations de cycles ~12~ ans et ~18~ ans, sorties la même année, sortiraient-elles de nouveau ensemble ? Comparer avec la question 1).
