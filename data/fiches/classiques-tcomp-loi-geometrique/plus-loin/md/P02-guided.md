On lance plusieurs fois une pièce équilibrée ; les lancers sont indépendants. On écrit les résultats à la suite, avec P pour pile et F pour face : par exemple FFPPF. Une probabilité s'écrit toujours avec des parenthèses, comme $P(A=2)$ : on ne peut pas la confondre avec un pile.

On attend l'un des deux **motifs** suivants : pile-face (un pile, puis un face au lancer suivant) ou pile-pile (deux piles de suite). On note ~A~ le rang du lancer où le motif pile-face est complet pour la première fois, et ~B~ le rang du lancer où le motif pile-pile est complet pour la première fois. Avec la série FFPPF, on a ~B=4~ et ~A=5~.

**Calculer une moyenne en suivant la première étape.** Voici la méthode sur un autre exemple. On lance un dé équilibré jusqu'au premier 6. On note ~m~ le nombre moyen de lancers. Le premier lancer laisse deux cas.

- Avec la probabilité $\dfrac{1}{6}$, on obtient 6 : on a fait ~1~ lancer.
- Avec la probabilité $\dfrac{5}{6}$, on n'obtient pas 6. Un lancer est fait, et tout recommence comme au début, car les lancers sont indépendants. Il faut encore ~m~ lancers en moyenne, soit ~1+m~ en tout.

On multiplie la moyenne de chaque cas par la probabilité de ce cas, puis on ajoute :

$$m=\dfrac{1}{6}\times1+\dfrac{5}{6}\times(1+m)$$

On obtient $\dfrac{1}{6}m=1$, donc ~m=6~. C'est bien l'espérance $\dfrac{1}{p}$ de la loi géométrique de paramètre $p=\dfrac{1}{6}$.

**Ce que l'on admet.** Toutes les moyennes de cet exercice existent, cette méthode est valable, et l'espérance d'une somme est la somme des espérances.

1. **La course.** Ana mise sur pile-face, Bilal sur pile-pile. On lance une seule pièce pour les deux joueurs. Le premier dont le motif est complet gagne.
   a. Pour chacune des séries PPPF et FPFPP, donner ~A~, ~B~ et le nom du gagnant.
   b. Expliquer pourquoi la course se décide au lancer qui suit le premier pile. En déduire la probabilité de victoire de chaque joueur.
   c. Sans calcul, faire un pronostic : les deux motifs demandent-ils, en moyenne, le même nombre de lancers ?
2. **L'attente de pile-face.** On note ~X~ le rang du premier pile, puis ~Y~ le nombre de lancers à faire ensuite, après ce premier pile, jusqu'au premier face.
   a. Quelle est la loi de ~X~ ? Quelle est la loi de ~Y~ ? Donner leurs espérances.
   b. Justifier que ~A=X+Y~, puis calculer $E(A)$.
3. **L'attente de pile-pile.** On note ~b~ l'espérance de ~B~.
   a. On vient d'obtenir le premier pile et on fait un lancer de plus. Décrire les deux cas possibles : dans chacun, combien de lancers faut-il encore, en moyenne, après ce lancer de plus ?
   b. En déduire une équation vérifiée par ~b~, puis la valeur de ~b~. Revenir sur le pronostic de la question 1) c).
4. **Après la course.** Ana et Bilal reprennent la course de la question 1). Quand elle est finie, le perdant continue seul à lancer la pièce, jusqu'à ce que son motif soit complet. Il peut se servir des lancers de la course.
   a. Combien de lancers la course dure-t-elle en moyenne ?
   b. Combien de lancers le perdant doit-il encore faire, en moyenne, si c'est Ana ? si c'est Bilal ?
   c. Retrouver ainsi $E(A)$ et $E(B)$. Expliquer, en français, le rôle de chaque motif dans ce résultat.
5. **Les lois.**
   a. Écrire toutes les séries de ~4~ lancers pour lesquelles ~A=4~. Montrer que, pour tout entier $n\geqslant2$, $P(A=n)=\dfrac{n-1}{2^n}$.
   b. Pour tout entier $n\geqslant1$, on note ~c_n~ le nombre de séries de ~n~ lancers qui ne contiennent pas le motif pile-pile. Calculer ~c_1~ et ~c_2~. En regardant le dernier lancer, montrer que, pour tout entier $n\geqslant3$, $c_n=c_{n-1}+c_{n-2}$.
   c. Calculer $P(A>4)$ et $P(B>4)$, puis comparer.
6. **Le jeu de Penney.** En 1969, Walter Penney propose ce jeu : chaque joueur choisit un motif, les deux motifs ont la même longueur, et le premier motif complet gagne.
   a. Bilal garde pile-pile. Ana choisit maintenant face-pile. Montrer que Bilal gagne seulement si les deux premiers lancers donnent pile. Quelle est la probabilité de victoire de chacun ?
   b. Bilal choisit pile-pile-pile et Ana choisit face-pile-pile. Calculer de même la probabilité de victoire de chacun.
   c. La fonction `duel` simule une partie. Elle renvoie ~1~ si le motif `s1` est complet le premier, et ~0~ si c'est `s2`. L'expression `s.endswith(s1)` est vraie quand le texte `s` se termine par `s1`.

      ```python
      from random import choice

      def duel(s1, s2):
          s = ""
          while True:
              s = s + choice("PF")
              if s.endswith(s1):
                  return 1
              if s.endswith(s2):
                  return 0
      ```

      Écrire une fonction `frequence(s1, s2)` qui simule ~10000~ parties et renvoie la fréquence de victoire du motif `s1`. Quels appels permettent de contrôler les questions 6) a) et 6) b) ? Quels résultats attend-on ?
