Tout se joue après le premier pile. Les deux motifs ont alors la même chance d'arriver au lancer suivant, mais un échec ne coûte pas la même chose à chacun.

1.
   a. **Série PPPF.** Le motif pile-pile est complet au lancer ~2~ et pile-face au lancer ~4~ : ~B=2~ et ~A=4~. **Bilal gagne.**

      **Série FPFPP.** Le motif pile-face est complet au lancer ~3~ et pile-pile au lancer ~5~ : ~A=3~ et ~B=5~. **Ana gagne.**

   b. Les deux motifs commencent par un pile : aucun ne peut être complet avant le lancer qui suit le premier pile. Ce lancer donne face, et pile-face est complet, ou pile, et pile-pile est complet : la course est finie dans les deux cas.

      Le premier pile finit par arriver : la probabilité de n'avoir aucun pile en ~n~ lancers est $\left(\dfrac{1}{2}\right)^n$, qui tend vers ~0~. Le lancer suivant est indépendant des précédents et donne pile ou face avec la probabilité $\dfrac{1}{2}$. **Chaque joueur gagne avec la probabilité $\dfrac{1}{2}$** : le jeu est équitable.

   c. Toute réponse argumentée convient. Comme la course est équitable, on pense souvent que les deux attentes sont égales en moyenne. Les questions suivantes permettent de vérifier.

2.
   a. À chaque lancer, on regarde si l'on obtient pile (succès, de probabilité $\dfrac{1}{2}$) ou non. Les lancers sont identiques et indépendants, et ~X~ est le rang du premier succès : **~X~ suit la loi géométrique de paramètre $\dfrac{1}{2}$**.

      Après le premier pile, on recommence à compter, et le succès est maintenant « obtenir face », de probabilité $\dfrac{1}{2}$. Les lancers restent identiques et indépendants : **~Y~ suit aussi la loi géométrique de paramètre $\dfrac{1}{2}$**.

      L'espérance d'une loi géométrique de paramètre ~p~ est $\dfrac{1}{p}$, donc **$E(X)=2$ et $E(Y)=2$**.

   b. Avant le premier pile, il n'y a que des faces : le motif pile-face ne peut pas y être. Du premier pile jusqu'au premier face qui le suit, il n'y a que des piles. Ce face est donc précédé d'un pile, et le motif est complet à ce lancer, pour la première fois. Son rang est ~X+Y~, donc ~A=X+Y~. Alors :

      $$E(A)=E(X)+E(Y)=2+2=4$$

      **Il faut en moyenne ~4~ lancers pour voir pile-face.**

3.
   a. **Le lancer de plus donne pile** (probabilité $\dfrac{1}{2}$). Le motif pile-pile est complet : il faut encore ~0~ lancer.

      **Le lancer de plus donne face** (probabilité $\dfrac{1}{2}$). Ce face ne peut pas commencer le motif : tout recommence comme au début. Il faut encore ~b~ lancers en moyenne.

   b. Le premier pile demande ~2~ lancers en moyenne, d'après la question 2) a). On fait ensuite ~1~ lancer de plus, soit ~3~ lancers en moyenne. On suit alors les deux cas :

      $$\begin{align*} b &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times b \\ \dfrac{1}{2}b &= 3 \\ b &= 6 \end{align*}$$

      **Il faut en moyenne ~6~ lancers pour voir pile-pile**, contre ~4~ pour pile-face. Les deux attentes moyennes sont donc différentes, alors que la course est équitable : un pronostic d'égalité est faux.

4.
   a. La course se termine un lancer après le premier pile. Elle dure ~X+1~ lancers, donc en moyenne ~2+1=3~ lancers.

   b. **Si Ana perd**, la course vient de finir par pile-pile. Le dernier lancer est un pile, et Ana n'a plus qu'à attendre un face : le nombre de lancers suit la loi géométrique de paramètre $\dfrac{1}{2}$. Il lui faut encore **~2~ lancers en moyenne**.

      **Si Bilal perd**, la course vient de finir par pile-face. Le dernier lancer est un face, qui ne lui sert à rien. Il repart de zéro : il lui faut encore **~6~ lancers en moyenne**.

   c. Chaque joueur gagne avec la probabilité $\dfrac{1}{2}$ ; un gagnant n'a plus aucun lancer à faire. À la durée moyenne de la course, on ajoute l'attente moyenne qui suit :

      $$\begin{align*} E(A) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times2=4 \\ E(B) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times6=6 \end{align*}$$

      On retrouve les résultats des questions 2) b) et 3) b). **La différence vient des échecs.** Quand Ana rate son motif, elle vient d'obtenir un pile, et ce pile peut encore servir. Quand Bilal rate le sien, il vient d'obtenir un face et il perd tout ce qu'il avait construit. Bilal gagne aussi souvent qu'Ana, mais ses échecs coûtent plus cher.

5.
   a. Il y a trois séries : **FFPF, FPPF et PPPF**.

      Dans le cas général, ~A=n~ signifie que la série se termine par pile-face et que ce motif n'apparaît pas avant. Une fois le premier pile obtenu, il n'y a donc que des piles jusqu'au dernier lancer, qui est un face. La série est formée de faces (peut-être aucun), puis d'un ou plusieurs piles, puis d'un face. Elle est fixée par le nombre de faces du début, qui va de ~0~ à ~n-2~ : il y a ~n-1~ séries.

      Il y a ~2^n~ séries de ~n~ lancers, toutes aussi probables. Donc :

      $$P(A=n)=\dfrac{n-1}{2^n}$$

   b. Pour un lancer, les séries P et F conviennent : **~c_1=2~**. Pour deux lancers, toutes les séries conviennent sauf PP : **~c_2=3~**.

      Soit ~n~ un entier, $n\geqslant3$. On compte les séries de ~n~ lancers sans pile-pile selon leur dernier lancer.

      **Le dernier lancer est un face.** Les ~n-1~ premiers lancers forment n'importe quelle série sans pile-pile : il y en a $c_{n-1}$.

      **Le dernier lancer est un pile.** L'avant-dernier est alors un face. Les ~n-2~ premiers lancers forment n'importe quelle série sans pile-pile : il y en a $c_{n-2}$.

      En ajoutant, on obtient **$c_n=c_{n-1}+c_{n-2}$**. Chaque terme est la somme des deux précédents, comme dans la suite de Fibonacci.

   c. D'après la question 5) a), en passant par l'évènement contraire :

      $$\begin{align*} P(A>4) &= 1-\left(\dfrac{1}{4}+\dfrac{2}{8}+\dfrac{3}{16}\right) \\ &= 1-\dfrac{11}{16}=\dfrac{5}{16} \end{align*}$$

      D'après la question 5) b), ~c_3=3+2=5~ et ~c_4=5+3=8~. L'évènement $\{B>4\}$ signifie que les ~4~ premiers lancers ne contiennent pas pile-pile. Il y a ~16~ séries de ~4~ lancers, toutes aussi probables :

      $$P(B>4)=\dfrac{8}{16}=\dfrac{1}{2}$$

      **Après ~4~ lancers, on attend encore pile-pile une fois sur deux, mais pile-face moins d'une fois sur trois.** C'est cohérent avec les attentes moyennes ~4~ et ~6~.

6.
   a. **Si les deux premiers lancers donnent pile**, pile-pile est complet au lancer ~2~ et Bilal gagne.

      **Sinon**, les deux premiers lancers ne sont pas PP. Regardons le premier pile-pile de la série, s'il arrive plus tard. Le lancer juste avant ces deux piles est un face : si c'était un pile, un pile-pile serait complet un lancer plus tôt. Ce face et le premier des deux piles forment face-pile : Ana a déjà gagné. Donc Bilal ne gagne jamais dans ce cas.

      Il reste à voir que la partie se termine. On regroupe les lancers par deux : chaque groupe donne FP avec la probabilité $\dfrac{1}{4}$. La probabilité que ~k~ groupes de suite ne donnent pas FP est $\left(\dfrac{3}{4}\right)^k$, qui tend vers ~0~. On est donc presque sûr que la partie se termine, et Ana gagne dès que Bilal ne gagne pas.

      ```probtree
      P:1/2
        P:1/2
        F:1/2
      F:1/2
        P:1/2
        F:1/2
      ```

      Sur cet arbre des deux premiers lancers, seul le chemin pile, pile fait gagner Bilal. Sa probabilité est $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$. **Bilal gagne avec la probabilité $\dfrac{1}{4}$, Ana avec la probabilité $\dfrac{3}{4}$.**

   b. Si les trois premiers lancers donnent pile, Bilal gagne au lancer ~3~. Sinon, le premier pile-pile-pile de la série, s'il arrive, est précédé d'un face, pour la même raison qu'à la question 6) a). Ce face et les deux piles qui le suivent forment face-pile-pile, complet un lancer avant pile-pile-pile : Ana a déjà gagné.

      La partie se termine presque sûrement : on regroupe les lancers par trois, et ~k~ groupes de suite sont tous différents de FPP avec la probabilité $\left(\dfrac{7}{8}\right)^k$, qui tend vers ~0~. Donc :

      $$\begin{align*} P(\text{Bilal gagne}) &= \left(\dfrac{1}{2}\right)^3=\dfrac{1}{8} \\ P(\text{Ana gagne}) &= 1-\dfrac{1}{8}=\dfrac{7}{8} \end{align*}$$

      **Ana gagne ~7~ fois sur ~8~ en moyenne**, alors que chaque motif a la même probabilité $\dfrac{1}{8}$ d'apparaître sur trois lancers donnés.

   c. On ajoute les ~1~ renvoyés par `duel`, ce qui compte les victoires de `s1`, puis on divise par le nombre de parties :

      ```python
      def frequence(s1, s2):
          v = 0
          for i in range(10000):
              v = v + duel(s1, s2)
          return v / 10000
      ```

      Pour la question 6) a), on appelle `frequence("FP", "PP")` : on attend un résultat proche de ~0.75~. Pour la question 6) b), on appelle `frequence("FPP", "PPP")` : on attend un résultat proche de ~0.875~. Le résultat change à chaque exécution, mais, avec ~10000~ parties, il s'écarte rarement de plus de ~0.01~ de la probabilité. **Une simulation ne démontre rien, mais elle confirme les deux calculs.**
