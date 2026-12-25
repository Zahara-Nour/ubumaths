En 1225, le mathématicien italien Fibonacci donne la solution d'une équation du troisième degré avec neuf décimales exactes, sans dire comment il l'a trouvée. La dichotomie demande beaucoup d'étapes, car elle ne regarde que le **signe** de la fonction au milieu de l'intervalle. La méthode de la sécante se sert aussi de ses **valeurs**, et elle va bien plus vite.

1. **L'équation de Fibonacci.** C'est l'équation ~x^3+2x^2+10x=20~. On pose, pour tout réel ~x~ :

   $$f(x)=x^3+2x^2+10x-20$$

   a. Calculer ~f'(x)~, puis démontrer que ~f~ est strictement croissante sur $\mathbb{R}$.
   b. Calculer ~f(1)~ et ~f(2)~. Démontrer que l'équation ~f(x)=0~ a une unique solution $\alpha$ dans $\mathbb{R}$, et que $1<\alpha<2$.
   c. On part de l'intervalle $[1\,;2]$. Combien d'étapes de dichotomie faut-il pour obtenir un intervalle de longueur inférieure à $10^{-9}$ ?
2. **Un outil : la sécante.** Soit ~a~ et ~b~ deux réels différents tels que $f(a)\neq f(b)$. On remplace la courbe de ~f~ par une droite, la **sécante** $(AB)$, qui passe par les points $A(a\,;f(a))$ et $B(b\,;f(b))$ de la courbe. Cette droite coupe l'axe des abscisses en un point $C$, dont on note ~c~ l'abscisse. Si la courbe est presque droite, ~c~ est proche de la solution cherchée. La figure montre l'idée sur une fonction quelconque.

   ```courbe
   x: 0 ; 6
   y: -4 ; 8
   grille: 1 ; 2
   f(x) = 2*x-4-0.3*(x-1)*(5-x)   bleu
   s(x) = 2*x-4   orange
   points: A(1 ; -2), B(5 ; 6), C(2 ; 0)
   taille: moyenne
   description: La courbe d'une fonction quelconque, la sécante qui passe par les points A et B de cette courbe, et le point C où la sécante coupe l'axe des abscisses. La courbe coupe cet axe un peu plus à droite.
   ```

   a. Exprimer le coefficient directeur de la droite $(AB)$, puis démontrer que :

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   b. On prend la fonction ~f~ de la question 1), avec ~a=1~ et ~b=2~. Calculer ~c~ sous forme de fraction, puis ~f(c)~ à $10^{-3}$ près. Le nombre ~c~ est-il plus petit ou plus grand que $\alpha$ ?
3. **On recommence.** On garde les deux derniers nombres obtenus, et on trace la sécante suivante. On pose donc ~x_0=1~, ~x_1=2~ et, pour tout entier ~n>=1~, tant que les deux derniers termes sont différents :

   $$x_{n+1}=x_n-\dfrac{f(x_n)\times(x_n-x_{n-1})}{f(x_n)-f(x_{n-1})}$$

   a. Compléter le programme pour que `secante(n)` affiche les ~n~ termes ~x_2~, ~x_3~, …, $x_{n+1}$.

      ```python
      def f(x):
          return x**3+2*x**2+10*x-20

      def secante(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = .........
              a = .........
              b = .........
              print(c)
      ```

   b. Exécuter `secante(5)`. Donner les valeurs de ~x_2~ à ~x_6~, arrondies à $10^{-10}$.
   c. On note ~v~ la valeur arrondie de ~x_6~. Calculer $f(v-10^{-9})$ et $f(v+10^{-9})$ avec Python. En déduire que ~v~ est une valeur approchée de $\alpha$ à $10^{-9}$ près. Comparer avec la question 1) c).
4. **Pourquoi si vite ?** On sait le démontrer simplement pour une autre équation : ~x^2=5~. On pose ~g(x)=x^2-5~ et $r=\sqrt{5}$. Ici, la sécante passe par les points de la courbe de ~g~ d'abscisses ~a~ et ~b~, et ~c~ est donné par la formule de la question 2) a), où ~g~ remplace ~f~.
   a. Soit ~a~ et ~b~ deux réels strictement positifs et différents. Démontrer que :

      $$c=\dfrac{ab+5}{a+b}$$

      $$c-r=\dfrac{(a-r)(b-r)}{a+b}$$

   b. On suppose de plus que ~a>=2~ et ~b>=2~. Démontrer les deux résultats suivants :

      $$c-2=\dfrac{(a-2)(b-2)+1}{a+b}$$

      $$|c-r|\leqslant\dfrac{|a-r|\times|b-r|}{4}$$

      En déduire que ~c>2~.
   c. On part de ~u_0=2~ et ~u_1=3~, et on calcule chaque terme suivant avec la sécante des deux précédents. On admet que deux termes consécutifs ne sont jamais égaux. Calculer ~u_2~, ~u_3~, ~u_4~ et ~u_5~ sous forme de fractions, puis leurs écarts à $\sqrt{5}$. Pourquoi tous les termes sont-ils supérieurs ou égaux à ~2~ ?
   d. Soit ~p~ et ~m~ deux entiers naturels. On suppose que deux termes consécutifs ont des écarts à $\sqrt{5}$ inférieurs à $10^{-p}$ et à $10^{-m}$. Démontrer que l'écart du terme suivant est inférieur à $10^{-(p+m)}$. Traduire ce résultat par une phrase sur le nombre de décimales.
   e. On revient à l'équation de Fibonacci. En prenant ~x_6~ comme valeur de $\alpha$, calculer les écarts entre $\alpha$ et les termes ~x_3~, ~x_4~ et ~x_5~. Retrouve-t-on la même règle ? Est-ce une preuve ?
5. **Une précaution.**
   a. Soit ~h(x)=x^3-4x+1~. On veut résoudre ~h(x)=0~ en partant de ~a=0~ et ~b=2~. Calculer ~h(0)~ et ~h(2)~. Que se passe-t-il ? Calculer ~h(1)~ et démontrer que l'équation a pourtant au moins deux solutions dans $[0\,;2]$.
   b. **Le remède : la fausse position.** On revient à la fonction ~f~. On part de deux nombres ~a<b~ tels que ~f(a)<0<f(b)~, et on calcule ~c~ avec la sécante. Entre $[a\,;c]$ et $[c\,;b]$, on garde l'intervalle où ~f~ change de signe, et on recommence avec ses bornes. Démontrer que :

      $$c=a+(b-a)\times\dfrac{-f(a)}{f(b)-f(a)}$$

      En déduire que ~a<c<b~. Pourquoi la division par zéro est-elle maintenant impossible ?
   c. Voici le programme de cette méthode, à écrire sous la fonction `f`. Exécuter `fausse_position(12)`. Quelle borne ne change jamais ?

      ```python
      def fausse_position(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = b - f(b)*(b-a)/d
              if f(c) < 0:
                  a = c
              else:
                  b = c
              print(k+1, a, b)
      ```

   d. Prendre pour $\alpha$ la dernière valeur affichée par `secante(6)`. Combien de calculs de ~c~ faut-il avec la fausse position pour que l'écart entre ~c~ et $\alpha$ soit inférieur à $10^{-9}$ ? Comparer les trois méthodes.
