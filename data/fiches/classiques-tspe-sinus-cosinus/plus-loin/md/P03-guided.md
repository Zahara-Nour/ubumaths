Les sinus ont des courbes lisses et ondulées. En les additionnant, peut-on fabriquer un signal qui saute brusquement d'une valeur à une autre ? Presque. Il reste près du saut une petite bosse qui ne disparaît jamais. Les angles sont en radians.

**Le signal carré.** On note $c$ la fonction de période $2\pi$ telle que $c(x)=1$ sur $]0\,;\pi[$, $c(x)=-1$ sur $\left]-\pi\,;0\right[$, et $c(x)=0$ aux multiples de $\pi$ (ces points ne sont pas dessinés).

```courbe
x: -2*pi ; 2*pi
y: -2 ; 2
grille: pi ; 1
c(x) = 1 sur ]-2*pi ; -pi[   bleu
d(x) = -1 sur ]-pi ; 0[   bleu
p(x) = 1 sur ]0 ; pi[   bleu
q(x) = -1 sur ]pi ; 2*pi[   bleu
taille: moyenne
description: Le signal carré entre -2π et 2π. Il est formé de segments horizontaux, tour à tour à la hauteur 1 et à la hauteur -1, chacun de longueur π. Les points de l'axe des abscisses, aux multiples de π, ne sont pas dessinés.
```

**Les sommes de sinus.** Pour tout entier $n\geqslant1$, on additionne $n$ termes, un pour chaque nombre impair de $1$ à $2n-1$ :

$$S_n(x)=\dfrac{4}{\pi}\left(\sin(x)+\dfrac{\sin(3x)}{3}+\ldots+\dfrac{\sin((2n-1)x)}{2n-1}\right)$$

Par exemple, $S_1(x)=\dfrac{4}{\pi}\sin(x)$ et $S_2(x)=\dfrac{4}{\pi}\left(\sin(x)+\dfrac{\sin(3x)}{3}\right)$.

1. **Les symétries.** Soit $n\geqslant1$.
   a. Démontrer que $S_n$ est impaire et que $S_n(x+2\pi)=S_n(x)$ pour tout réel $x$.
   b. Soit $m$ un entier impair. Démontrer que $\sin(m(\pi-x))=\sin(mx)$. En déduire que $S_n(\pi-x)=S_n(x)$. Que peut-on en dire pour la courbe de $S_n$ ?
   c. Expliquer pourquoi il suffit d'étudier $S_n$ sur $\left[0\,;\dfrac{\pi}{2}\right]$.
2. **Au milieu du palier.**
   a. Calculer $S_1$, $S_2$, $S_3$ et $S_4$ en $\dfrac{\pi}{2}$, au millième. Comparer avec $c\left(\dfrac{\pi}{2}\right)$.
   b. **On admet** que, pour chaque réel $x$ fixé, $S_n(x)$ tend vers $c(x)$ quand $n$ tend vers $+\infty$. En déduire la limite de la somme de $n$ termes $1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}+\ldots$ quand $n$ tend vers $+\infty$.
3. **Une dérivée qui se simplifie.** **On admet** que, pour tous réels $a$ et $b$ :

   $$\sin(a+b)=\sin(a)\cos(b)+\cos(a)\sin(b)$$

   a. En remplaçant $b$ par $-b$, exprimer $\sin(a-b)$. En prenant $a=mx$ et $b=x$, en déduire que, pour tout entier $m$ et tout réel $x$ :

      $$2\sin(x)\cos(mx)=\sin((m+1)x)-\sin((m-1)x)$$

   b. Calculer $S_3'(x)$. En multipliant par $2\sin(x)$ et en appliquant l'égalité précédente à chaque terme, démontrer que $2\sin(x)S_3'(x)=\dfrac{4}{\pi}\sin(6x)$.
   c. Expliquer pourquoi les termes se simplifient de la même façon pour tout $n\geqslant1$. En déduire que, pour tout $x$ de $]0\,;\pi[$ :

      $$S_n'(x)=\dfrac{2}{\pi}\times\dfrac{\sin(2nx)}{\sin(x)}$$

4. **Le cas** $n=2$.
   a. Étudier le signe de $\sin(4x)$ pour $x$ dans $\left]0\,;\dfrac{\pi}{2}\right]$.
   b. Dresser le tableau de variations de $S_2$ sur $\left[0\,;\dfrac{\pi}{2}\right]$, avec les valeurs exactes.
5. **Les bosses.** Soit $n\geqslant1$.
   a. Résoudre l'équation $S_n'(x)=0$ dans $]0\,;\pi[$. Combien a-t-elle de solutions ?
   b. Démontrer que $S_n$ est croissante sur $\left[0\,;\dfrac{\pi}{2n}\right]$. Si $n\geqslant2$, démontrer qu'elle est décroissante juste après. La courbe a donc une première bosse en $x=\dfrac{\pi}{2n}$.
6. **La bosse qui reste.** On note $h_n=S_n\left(\dfrac{\pi}{2n}\right)$ la hauteur de cette bosse.
   a. La fonction Python `S(n, x)` doit renvoyer $S_n(x)$. Compléter les pointillés, puis exécuter le programme.

      ```python
      from math import sin, pi

      def S(n, x):
          s = 0
          for k in range(1, n + 1):
              m = 2 * k - 1
              s = s + ............
          return 4 / pi * s

      for n in [1, 2, 3, 5, 10, 50]:
          print(n, S(n, pi / (2 * n)))
      ```

   b. **On admet** que la suite $(h_n)$ est décroissante et que sa limite vaut environ $1.17898$. Quand $n$ grandit, que deviennent la position de la bosse et sa hauteur ? C'est le **phénomène de Gibbs**.
   c. On fixe $x=0.1$. À partir de quel entier $n$ la bosse est-elle à gauche de $x$ ? Expliquer, pour $x$ fixé dans $\left]0\,;\dfrac{\pi}{2}\right]$, pourquoi ce phénomène ne contredit pas la limite admise à la question 2) b).
   d. En musique, le terme en $\sin(x)$ est un son de fréquence $440$ Hz : le motif se répète $440$ fois par seconde. Quelles sont les fréquences des termes en $\sin(3x)$ et en $\sin(5x)$ ?
