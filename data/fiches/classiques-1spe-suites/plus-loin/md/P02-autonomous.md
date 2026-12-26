La **méthode de Héron**, du nom de Héron d'Alexandrie, donne des valeurs approchées de $\sqrt{2}$ avec de simples fractions. On part d'un rectangle d'aire ~2~, de côtés ~2~ et ~1~. À chaque étape, on le remplace par un rectangle de même aire dont un côté est la moyenne des deux côtés précédents. On obtient la suite ~(u_n)~ définie par ~u_0=2~ et, pour tout entier naturel ~n~ :

$$u_{n+1}=\dfrac{1}{2}\left(u_n+\dfrac{2}{u_n}\right)$$

Source : Héron d'Alexandrie, Métriques, livre I.

Tous ses termes sont strictement positifs.

On **admet** le théorème suivant, démontré en Terminale : si une suite est décroissante et si tous ses termes restent supérieurs à un même nombre, alors elle **converge**, c'est-à-dire que ses termes se rapprochent autant qu'on veut d'un certain nombre, appelé sa limite.

1. Calculer ~u_1~, ~u_2~ et ~u_3~ sous forme de fractions irréductibles.
2. Factoriser $u_{n+1}-\sqrt{2}$ pour faire apparaître $(u_n-\sqrt{2})^2$. En déduire que $u_n>\sqrt{2}$ pour tout entier naturel ~n~, puis que la suite ~(u_n)~ converge.
3. On note $e_n=u_n-\sqrt{2}$. Démontrer que $0<e_{n+1}<\dfrac{e_n^2}{2}$. En déduire la limite de la suite ~(u_n)~, et expliquer pourquoi le nombre de décimales exactes double à peu près à chaque étape.
4. Écrire une fonction Python `heron(n)` qui renvoie une valeur approchée de ~u_n~. Combien de décimales de $\sqrt{2}\approx1.414213562373$ obtient-on avec `heron(4)` ?
