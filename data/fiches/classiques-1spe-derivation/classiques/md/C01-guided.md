Selon une légende grecque, un oracle demanda de doubler le volume d'un autel cubique. Si l'arête de l'autel mesure ~1~, celle du nouvel autel est le nombre positif $\alpha$ tel que $\alpha^3=2$ : on le note $\sqrt[3]{2}$. Pour le calculer, on utilise la fonction ~f~ définie sur $]0\,;+\infty[$ par ~f(x)=x^3-2~ et ses tangentes. La figure montre sa courbe et, en pointillés, sa tangente au point d'abscisse ~2~.

Source : Théon de Smyrne, Exposition des connaissances mathématiques utiles pour la lecture de Platon, qui cite Ératosthène.

```courbe
x: 0 ; 2.5
y: -4 ; 8
grille: 1 ; 2
f(x) = x^3 - 2 sur ]0 ; 2.5]   bleu   nom=C_f
tangente: f ; 2
taille: moyenne
description: Courbe de la fonction f et sa tangente au point d'abscisse 2 ; la tangente coupe l'axe des abscisses un peu à droite de la courbe.
```

1. La solution cherchée.
   a. Montrer que ~f~ est strictement croissante sur $]0\,;+\infty[$. Que vaut $f(\alpha)$ ?
   b. Calculer ~f(1)~ et ~f(2)~. En déduire que $1<\alpha<2$.
2. L'idée de Newton : remplacer la courbe par une tangente.
   a. Déterminer une équation de la tangente à la courbe de ~f~ au point d'abscisse ~2~. En quel point coupe-t-elle l'axe des abscisses ?
   b. Soit ~a>0~. Montrer que ~y=3a^2 x-2a^3-2~ est une équation de la tangente au point d'abscisse ~a~.
   c. Montrer que cette tangente coupe l'axe des abscisses au point d'abscisse $\dfrac{2a^3+2}{3a^2}$, et que ce nombre est égal à $a-\dfrac{f(a)}{f'(a)}$.
3. On recommence avec la tangente au nouveau point, et ainsi de suite. On pose donc ~x_0=2~ et, pour tout entier naturel ~n~ :

   $$x_{n+1}=\dfrac{2x_n^3+2}{3x_n^2}$$

   a. Calculer ~x_1~ et ~x_2~ sous forme de fractions.
   b. La fonction `newton(n)` doit renvoyer ~x_n~. Compléter les pointillés.

      ```python
      def newton(n):
          x = 2
          for k in range(n):
              x = .........
          return x
      ```

   c. Donner une valeur approchée de ~x_3~, ~x_4~ et ~x_5~. Que peut-on conjecturer ?
4. Pourquoi la méthode fonctionne. On admet que tous les nombres ~x_n~ sont strictement positifs.
   a. Soit ~a>0~. Montrer que, pour tout ~x>0~, ~f(x)-(3a^2 x-2a^3-2)=(x-a)^2 (x+2a)~.
   b. En déduire la position de la courbe de ~f~ par rapport à chacune de ses tangentes.
   c. Le point d'abscisse ~x_{n+1}~ de la tangente est sur l'axe des abscisses. En déduire que ~f(x_{n+1})>=0~, puis que $x_n\geqslant\alpha$ pour tout entier naturel ~n~.
   d. Montrer que $x_{n+1}-x_n=-\dfrac{f(x_n)}{f'(x_n)}$. En déduire le sens de variation de la suite ~(x_n)~.
5. Calculer ~1.25992^3~ et ~1.25993^3~ à la calculatrice. En déduire un encadrement de $\alpha$, puis majorer l'erreur commise en remplaçant $\alpha$ par ~x_4~.
