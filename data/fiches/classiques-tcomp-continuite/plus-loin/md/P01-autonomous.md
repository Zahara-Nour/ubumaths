En 1225, le mathématicien italien Fibonacci donne la solution d'une équation du troisième degré avec neuf décimales exactes, sans dire comment il l'a trouvée. La dichotomie demande beaucoup d'étapes, car elle ne regarde que le **signe** de la fonction au milieu de l'intervalle. La méthode de la sécante se sert aussi de ses **valeurs**, et elle va bien plus vite.

**L'outil : la sécante.** On cherche une solution de l'équation ~f(x)=0~. Soit ~a~ et ~b~ deux réels différents tels que $f(a)\neq f(b)$. On remplace la courbe de ~f~ par une droite, la **sécante** $(AB)$, qui passe par les points $A(a\,;f(a))$ et $B(b\,;f(b))$ de la courbe. Cette droite coupe l'axe des abscisses en un point $C$, dont on note ~c~ l'abscisse. Si la courbe est presque droite, ~c~ est proche de la solution cherchée.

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

**La méthode.** On part de deux nombres. On calcule ~c~ avec la sécante, puis on recommence avec les **deux derniers** nombres obtenus : ~b~ et ~c~, et ainsi de suite, tant qu'ils sont différents.

1. **L'équation de Fibonacci.** C'est l'équation ~x^3+2x^2+10x=20~. On pose ~f(x)=x^3+2x^2+10x-20~ pour tout réel ~x~.
   a. Démontrer que l'équation ~f(x)=0~ a une unique solution $\alpha$ dans $\mathbb{R}$, et que $1<\alpha<2$. Combien d'étapes de dichotomie faut-il, à partir de $[1\,;2]$, pour obtenir un intervalle de longueur inférieure à $10^{-9}$ ?
   b. Démontrer que l'abscisse ~c~ définie plus haut est donnée par :

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   c. On part de ~x_0=1~ et ~x_1=2~, et on note ~x_2~, ~x_3~, … les nombres obtenus par la méthode de la sécante. Écrire un programme Python qui les affiche. Donner ~x_2~ à ~x_6~, arrondis à $10^{-10}$.
   d. Démontrer que la valeur arrondie de ~x_6~ est une valeur approchée de $\alpha$ à $10^{-9}$ près. Comparer avec la dichotomie.
2. **Pourquoi si vite ?** On sait le démontrer simplement pour une autre équation : ~x^2=5~. On applique la méthode à ~g(x)=x^2-5~, en partant de ~u_0=2~ et ~u_1=3~. On pose $r=\sqrt{5}$, et on admet que deux termes consécutifs ne sont jamais égaux.
   a. Soit ~a~ et ~b~ deux réels strictement positifs et différents. Démontrer que la sécante donne $c=\dfrac{ab+5}{a+b}$, puis factoriser ~c-r~.
   b. Démontrer que si ~a>=2~ et ~b>=2~, alors ~c>2~. On pourra écrire le numérateur de ~c-2~ à l'aide de ~(a-2)(b-2)~.
   c. Soit ~p~ et ~m~ deux entiers naturels. On suppose que deux termes consécutifs ont des écarts à $\sqrt{5}$ inférieurs à $10^{-p}$ et à $10^{-m}$. Démontrer que l'écart du terme suivant est inférieur à $10^{-(p+m)}$. Que dire du nombre de décimales ?
   d. Vérifier cette règle sur ~u_2~, ~u_3~, ~u_4~ et ~u_5~. Semble-t-elle vraie aussi pour l'équation de Fibonacci ? Est-ce démontré ?
3. **Une précaution.** Soit ~h(x)=x^3-4x+1~. Démontrer que l'équation ~h(x)=0~ a au moins deux solutions dans $[0\,;2]$. Que se passe-t-il pourtant si on applique la méthode de la sécante en partant de ~0~ et ~2~ ?
4. **Le remède : la fausse position.** On revient à la fonction ~f~. On part de deux nombres ~a<b~ tels que ~f(a)<0<f(b)~, et on calcule ~c~ avec la sécante. Entre $[a\,;c]$ et $[c\,;b]$, on garde l'intervalle où ~f~ change de signe, et on recommence avec ses bornes.
   a. Démontrer que ~a<c<b~. Pourquoi la division par zéro est-elle maintenant impossible ?
   b. Écrire un programme qui applique cette méthode à l'équation de Fibonacci, à partir de $[1\,;2]$. Quelle borne ne change jamais ?
   c. Prendre ~x_7~ comme valeur de $\alpha$. Combien de calculs de ~c~ faut-il pour que l'écart entre ~c~ et $\alpha$ soit inférieur à $10^{-9}$ ? Comparer les trois méthodes : dichotomie, sécante, fausse position.
