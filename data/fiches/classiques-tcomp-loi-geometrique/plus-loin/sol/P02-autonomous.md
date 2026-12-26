Tout se joue après le premier pile. Les deux motifs ont alors la même chance d'arriver au lancer suivant, mais un échec ne coûte pas la même chose à chacun.

1. Les deux motifs commencent par un pile : aucun ne peut être complet avant le lancer qui suit le premier pile. Ce premier pile finit par arriver, car la probabilité de n'avoir aucun pile en ~n~ lancers est $\left(\dfrac{1}{2}\right)^n$, qui tend vers ~0~.

   Le lancer suivant décide de tout. Si c'est un face, pile-face est complet et Ana gagne ; si c'est un pile, pile-pile est complet et Bilal gagne. Ce lancer est indépendant des précédents, donc **chaque joueur gagne avec la probabilité $\dfrac{1}{2}$**.

   **Pronostic.** Toute réponse argumentée convient. Comme la course est équitable, on pense souvent que les deux attentes sont égales en moyenne. La question 2) permet de vérifier.

2. **Le premier pile.** On note ~X~ le rang du premier pile. Les lancers sont identiques et indépendants, le succès « obtenir pile » a la probabilité $\dfrac{1}{2}$ : ~X~ suit la loi géométrique de paramètre $\dfrac{1}{2}$, donc $E(X)=2$.

   **L'attente de pile-face.** Après le premier pile, on note ~Y~ le nombre de lancers à faire jusqu'au premier face. De même, ~Y~ suit la loi géométrique de paramètre $\dfrac{1}{2}$ et $E(Y)=2$. Avant le premier pile, il n'y a que des faces ; ensuite, il n'y a que des piles jusqu'à ce face. Le motif est donc complet pour la première fois à ce lancer, et ~A=X+Y~ :

   $$E(A)=E(X)+E(Y)=2+2=4$$

   **L'attente de pile-pile.** On note ~b~ l'espérance de ~B~. On attend le premier pile (~2~ lancers en moyenne), puis on fait ~1~ lancer de plus, soit ~3~ lancers en moyenne. Avec la probabilité $\dfrac{1}{2}$, ce lancer donne pile et c'est fini. Avec la probabilité $\dfrac{1}{2}$, il donne face et tout recommence comme au début : il faut encore ~b~ lancers en moyenne. Donc :

   $$\begin{align*} b &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times b \\ \dfrac{1}{2}b &= 3 \\ b &= 6 \end{align*}$$

   **Il faut en moyenne ~4~ lancers pour voir pile-face, et ~6~ pour voir pile-pile.** Un pronostic d'égalité est donc faux, alors que la course est équitable.

   **L'explication.** Quand le lancer qui suit le premier pile est un pile, le motif pile-face n'est pas complet, mais ce nouveau pile peut encore servir : il suffit d'attendre un face, ~2~ lancers en moyenne. Quand ce lancer est un face, le motif pile-pile n'est pas complet et ce face ne sert à rien : il faut repartir de zéro, pour ~6~ lancers en moyenne. Les deux motifs réussissent aussi souvent l'un que l'autre à ce lancer, mais **l'échec coûte plus cher à pile-pile**. On retrouve d'ailleurs les deux moyennes :

   $$\begin{align*} E(A) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times2=4 \\ E(B) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times6=6 \end{align*}$$

3.
   a. L'évènement $\{A=n\}$ signifie que la série se termine par pile-face et que ce motif n'apparaît pas avant. Une fois le premier pile obtenu, il n'y a donc que des piles jusqu'au dernier lancer, qui est un face. La série est formée de faces (peut-être aucun), puis d'un ou plusieurs piles, puis d'un face. Par exemple, pour ~n=4~ : FFPF, FPPF et PPPF.

      Une telle série est fixée par le nombre de faces du début, qui va de ~0~ à ~n-2~ : il y a ~n-1~ séries. Il y a ~2^n~ séries de ~n~ lancers, toutes aussi probables. Donc **$P(A=n)=\dfrac{n-1}{2^n}$**.

   b. **La relation.** Soit ~n~ un entier, $n\geqslant3$. Si le dernier lancer est un face, les ~n-1~ premiers forment n'importe quelle série sans pile-pile : il y en a $c_{n-1}$. Si le dernier lancer est un pile, l'avant-dernier est un face, et les ~n-2~ premiers forment n'importe quelle série sans pile-pile : il y en a $c_{n-2}$. Donc :

      $$c_n=c_{n-1}+c_{n-2}$$

      Chaque terme est la somme des deux précédents, comme dans la suite de Fibonacci.

      **La comparaison.** Pour un lancer, P et F conviennent : ~c_1=2~. Pour deux lancers, toutes les séries conviennent sauf PP : ~c_2=3~. Donc ~c_3=3+2=5~ et ~c_4=5+3=8~. L'évènement $\{B>4\}$ signifie que les ~4~ premiers lancers ne contiennent pas pile-pile. Il y a ~16~ séries de ~4~ lancers, toutes aussi probables :

      $$P(B>4)=\dfrac{8}{16}=\dfrac{1}{2}$$

      D'après la question 3) a), en passant par l'évènement contraire :

      $$\begin{align*} P(A>4) &= 1-\left(\dfrac{1}{4}+\dfrac{2}{8}+\dfrac{3}{16}\right) \\ &= 1-\dfrac{11}{16}=\dfrac{5}{16} \end{align*}$$

      **Après ~4~ lancers, on attend encore pile-pile une fois sur deux, mais pile-face moins d'une fois sur trois.** C'est cohérent avec les attentes moyennes ~4~ et ~6~.

4.
   a. **Face-pile contre pile-pile.** Si les deux premiers lancers donnent pile, Bilal gagne au lancer ~2~. Sinon, regardons le premier pile-pile de la série, s'il arrive plus tard. Le lancer juste avant ces deux piles est un face : si c'était un pile, un pile-pile serait complet un lancer plus tôt. Ce face et le premier des deux piles forment face-pile : Ana a déjà gagné. Bilal gagne donc seulement si les deux premiers lancers donnent pile.

      De plus, la partie se termine presque sûrement. On regroupe les lancers par deux : chaque groupe donne FP avec la probabilité $\dfrac{1}{4}$, et ~k~ groupes de suite ne donnent pas FP avec la probabilité $\left(\dfrac{3}{4}\right)^k$, qui tend vers ~0~. Ana gagne donc dès que Bilal ne gagne pas.

      ```probtree
      P:1/2
        P:1/2
        F:1/2
      F:1/2
        P:1/2
        F:1/2
      ```

      Sur cet arbre des deux premiers lancers, seul le chemin pile, pile fait gagner Bilal. **Bilal gagne avec la probabilité $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$, Ana avec la probabilité $\dfrac{3}{4}$.**

      **Face-pile-pile contre pile-pile-pile.** Si les trois premiers lancers donnent pile, Bilal gagne au lancer ~3~. Sinon, le premier pile-pile-pile de la série, s'il arrive, est précédé d'un face, pour la même raison. Ce face et les deux piles qui le suivent forment face-pile-pile, complet un lancer plus tôt : Ana a déjà gagné. La partie se termine presque sûrement, car ~k~ groupes de trois lancers sont tous différents de FPP avec la probabilité $\left(\dfrac{7}{8}\right)^k$, qui tend vers ~0~. Donc **Bilal gagne avec la probabilité $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$, et Ana avec la probabilité $\dfrac{7}{8}$.**

   b. On ajoute les ~1~ renvoyés par `duel`, ce qui compte les victoires de `s1`, puis on divise par le nombre de parties :

      ```python
      def frequence(s1, s2):
          v = 0
          for i in range(10000):
              v = v + duel(s1, s2)
          return v / 10000

      print(frequence("FP", "PP"))
      print(frequence("FPP", "PPP"))
      ```

      Le premier nombre affiché doit être proche de $\dfrac{3}{4}=0.75$, et le second de $\dfrac{7}{8}=0.875$. Ils changent à chaque exécution, mais, avec ~10000~ parties, ils s'écartent rarement de plus de ~0.01~ de la probabilité. **Une simulation ne démontre rien, mais elle confirme les deux calculs.**
