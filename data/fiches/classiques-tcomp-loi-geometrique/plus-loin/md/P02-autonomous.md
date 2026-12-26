On lance plusieurs fois une pièce équilibrée ; les lancers sont indépendants. On écrit les résultats à la suite, avec P pour pile et F pour face : par exemple FFPPF. Une probabilité s'écrit toujours avec des parenthèses, comme $P(A=2)$ : on ne peut pas la confondre avec un pile.

On attend l'un des deux **motifs** suivants : pile-face (un pile, puis un face au lancer suivant) ou pile-pile (deux piles de suite). On note ~A~ le rang du lancer où le motif pile-face est complet pour la première fois, et ~B~ le rang du lancer où le motif pile-pile est complet pour la première fois. Avec la série FFPPF, on a ~B=4~ et ~A=5~.

**Calculer une moyenne en suivant la première étape.** Voici la méthode sur un autre exemple. On lance un dé équilibré jusqu'au premier 6. On note ~m~ le nombre moyen de lancers. Le premier lancer laisse deux cas.

- Avec la probabilité $\dfrac{1}{6}$, on obtient 6 : on a fait ~1~ lancer.
- Avec la probabilité $\dfrac{5}{6}$, on n'obtient pas 6. Un lancer est fait, et tout recommence comme au début, car les lancers sont indépendants. Il faut encore ~m~ lancers en moyenne, soit ~1+m~ en tout.

On multiplie la moyenne de chaque cas par la probabilité de ce cas, puis on ajoute :

$$m=\dfrac{1}{6}\times1+\dfrac{5}{6}\times(1+m)$$

On obtient $\dfrac{1}{6}m=1$, donc ~m=6~. C'est bien l'espérance $\dfrac{1}{p}$ de la loi géométrique de paramètre $p=\dfrac{1}{6}$.

**Ce que l'on admet.** Toutes les moyennes de cet exercice existent, cette méthode est valable, et l'espérance d'une somme est la somme des espérances.

1. **La course.** Ana mise sur pile-face, Bilal sur pile-pile. On lance une seule pièce pour les deux joueurs. Le premier dont le motif est complet gagne. Calculer la probabilité de victoire de chacun. Faire ensuite un pronostic, sans calcul : les deux motifs demandent-ils, en moyenne, le même nombre de lancers ?
2. **Les attentes moyennes.** Calculer $E(A)$ et $E(B)$. On pourra attendre d'abord le premier pile. Comparer au pronostic, puis expliquer le résultat en français : que se passe-t-il, pour chaque motif, quand le lancer qui suit le premier pile ne le complète pas ?
3. **Les lois.**
   a. Montrer que, pour tout entier $n\geqslant2$, $P(A=n)=\dfrac{n-1}{2^n}$.
   b. Pour tout entier $n\geqslant1$, on note ~c_n~ le nombre de séries de ~n~ lancers qui ne contiennent pas le motif pile-pile. Trouver une relation entre ~c_n~, $c_{n-1}$ et $c_{n-2}$ pour $n\geqslant3$, en regardant le dernier lancer. Comparer ensuite $P(A>4)$ et $P(B>4)$.
4. **Le jeu de Penney.** En 1969, Walter Penney propose ce jeu : chaque joueur choisit un motif, les deux motifs ont la même longueur, et le premier motif complet gagne.
   a. Bilal garde pile-pile. Ana choisit maintenant face-pile. Calculer la probabilité de victoire de chacun. Même question si Bilal choisit pile-pile-pile et Ana face-pile-pile.
   b. La fonction `duel` simule une partie. Elle renvoie ~1~ si le motif `s1` est complet le premier, et ~0~ si c'est `s2`. L'expression `s.endswith(s1)` est vraie quand le texte `s` se termine par `s1`.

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

      Écrire un programme qui utilise ~10000~ parties pour contrôler chacun des résultats de la question 4) a).
