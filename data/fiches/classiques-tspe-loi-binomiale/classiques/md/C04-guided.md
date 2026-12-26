Un grand jury décide-t-il mieux qu'un petit ? En 1785, Condorcet répond par le calcul.

Un jury compte ~n~ jurés, où ~n~ est **impair**. Une seule des deux réponses possibles, « coupable » ou « innocent », est la bonne. Chaque juré la trouve avec la même probabilité ~p~ (~0<p<1~), indépendamment des autres, et le jury suit la majorité. On pose ~q=1-p~. On note $X_n$ le nombre de jurés qui trouvent la bonne réponse, et $M_n$ la probabilité que la décision du jury soit la bonne.

1. Premiers calculs. On prend ~p=0.6~.
   a. Justifier que $X_3$ suit une loi binomiale et donner ses paramètres.
   b. Calculer $M_1$, $M_3$ et $M_5$. Que peut-on conjecturer ?
2. Ajouter deux jurés. Soit ~m~ un entier naturel. Un jury compte ~2m+1~ jurés : il faut au moins ~m+1~ voix pour la majorité. Deux nouveaux jurés arrivent : il en faut maintenant au moins ~m+2~.
   a. Montrer que la décision, mauvaise avant l'arrivée des nouveaux, devient bonne exactement quand $X_{2m+1}=m$ et que les deux nouveaux trouvent la bonne réponse.
   b. Dans quel cas la décision, bonne avant leur arrivée, devient-elle mauvaise ?
   c. Calculer les probabilités de ces deux évènements. En déduire que :

      $$M_{2m+3}-M_{2m+1}=\binom{2m+1}{m}p^{m+1}q^{m+1}(2p-1)$$

3. Conséquences.
   a. Pour ~p=0.6~, retrouver $M_5$ à partir de $M_3$, puis calculer $M_7$.
   b. Selon les valeurs de ~p~, la décision devient-elle plus sûre ou moins sûre quand on ajoute deux jurés ?
   c. On prend ~p=0.4~. Calculer $M_3$ et $M_5$, puis $M_{51}$ à la calculatrice. Commenter.
4. Quelle taille de jury ? On suppose maintenant que $p>\dfrac{1}{2}$. On admet qu'alors la limite de $M_n$ est ~1~ quand ~n~ tend vers $+\infty$. Pour tout entier naturel ~m~, on pose $d_m=M_{2m+3}-M_{2m+1}$.
   a. Montrer que $d_{m+1}=\dfrac{2(2m+3)}{m+2}\times pq\times d_m$.
   b. Compléter la fonction suivante, qui renvoie le plus petit nombre impair de jurés pour que $M_n$ atteigne `objectif`.

      ```python
      def jury(p, objectif):
          q = 1 - p
          m = 0
          M = p
          d = p * q * (2*p - 1)
          while M < objectif:
              M = .........
              d = .........
              m = m + 1
          return .........
      ```

   c. Combien faut-il de jurés pour que la décision soit bonne avec une probabilité d'au moins ~0.95~ si ~p=0.6~ ? Et si ~p=0.51~ ?
5. Les limites du modèle.
   a. Trois personnes décident à la majorité, indépendamment. Une experte trouve la bonne réponse avec la probabilité ~0.9~, les deux autres avec la probabilité ~0.6~. Vaut-il mieux suivre la majorité ou l'experte seule ?
   b. Dans un jury de ~n~ jurés, tous copient la réponse du premier. Que vaut $M_n$ ? Quelle hypothèse n'est plus vérifiée ?
