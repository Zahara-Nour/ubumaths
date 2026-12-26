La **méthode de Héron**, du nom de Héron d'Alexandrie, donne des valeurs approchées de $\sqrt{2}$ avec de simples fractions. On part d'un rectangle d'aire ~2~ et on le remplace, étape après étape, par un rectangle de même aire qui ressemble davantage à un carré. Un carré d'aire ~2~ a pour côté $\sqrt{2}$.

Source : Héron d'Alexandrie, Métriques, livre I.

```figure
fenetre: -0.4 ; 2.3 ; -0.35 ; 1.65
description: Un rectangle de côtés 2 et 1 et, en tirets, un carré de côté racine de 2, de même aire.
---
A = point(0, 0, visible=faux)
B = point(2, 0, visible=faux)
C = point(2, 1, visible=faux)
D = point(0, 1, visible=faux)
E = point(1.4142, 0, visible=faux)
F = point(1.4142, 1.4142, visible=faux)
G = point(0, 1.4142, visible=faux)
polygone(A, B, C, D, couleur="bleu", remplissage="bleu")
polygone(A, E, F, G, couleur="orange", trait="tirets")
texte(1.75, -0.17, "2", couleur="bleu")
texte(2.12, 0.5, "1", couleur="bleu")
texte(0.71, 1.53, "√2", couleur="orange")
texte(-0.2, 1.2, "√2", couleur="orange")
```

On définit la suite ~(u_n)~ par ~u_0=2~ et, pour tout entier naturel ~n~ :

$$u_{n+1}=\dfrac{1}{2}\left(u_n+\dfrac{2}{u_n}\right)$$

Tous les termes de la suite sont strictement positifs.

1. Les premiers rectangles.
   a. Un rectangle d'aire ~2~ a un côté de longueur ~u_n~. Exprimer la longueur de l'autre côté, puis interpréter ~u_{n+1}~.
   b. Calculer ~u_1~, ~u_2~ et ~u_3~ sous forme de fractions irréductibles.
2. Comportement de la suite.
   a. Démontrer que, pour tout entier naturel ~n~ :

      $$u_{n+1}-\sqrt{2}=\dfrac{(u_n-\sqrt{2})^2}{2u_n}$$

   b. En déduire que $u_n>\sqrt{2}$ pour tout entier naturel ~n~.
   c. Démontrer que la suite ~(u_n)~ est décroissante.
3. En Terminale, on démontre le théorème suivant, **admis** ici : si une suite est décroissante et si tous ses termes restent supérieurs à un même nombre (on dit qu'elle est **minorée**), alors elle **converge**, c'est-à-dire que ses termes se rapprochent autant qu'on veut d'un certain nombre, appelé sa limite. La suite ~(u_n)~ converge donc. On note $e_n=u_n-\sqrt{2}$ l'écart entre ~u_n~ et $\sqrt{2}$.
   a. Démontrer que $0<e_{n+1}<\dfrac{e_n^2}{2}$. Justifier que $e_n<1$, puis que $e_{n+1}<\dfrac{e_n}{2}$. Quelle est la limite de la suite ~(u_n)~ ?
   b. On suppose que $e_n<10^{-p}$, où ~p~ est un entier naturel. Que peut-on dire de $e_{n+1}$ ? Interpréter ce résultat en nombre de décimales exactes, puis l'illustrer en calculant $e_1$, $e_2$ et $e_3$ à la calculatrice.
4. La fonction Python `heron(n)` doit renvoyer une valeur approchée de ~u_n~. Compléter les pointillés, puis comparer `heron(4)` à $\sqrt{2}\approx1.414213562373$.

   ```python
   def heron(n):
       u = 2
       for k in range(......):
           u = ............
       return u
   ```
