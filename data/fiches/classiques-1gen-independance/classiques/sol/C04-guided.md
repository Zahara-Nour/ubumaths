L'idée : tant que les pannes sont indépendantes, on multiplie les probabilités, et une double panne devient très rare. Mais tout repose sur cette hypothèse.

1.
   a. Chaque moteur tombe en panne avec la probabilité ~0.1~ et fonctionne avec la probabilité ~0.9~. Les pannes sont indépendantes : les probabilités du second moteur ne dépendent pas du premier.

      ```probtree
      M_1:0.1
        M_2:0.1
        \overline{M_2}:0.9
      \overline{M_1}:0.9
        M_2:0.1
        \overline{M_2}:0.9
      ```

   b. Le modèle X tombe si les deux moteurs sont en panne. Les pannes sont indépendantes, donc :

      $$P(M_1\cap M_2)=0.1\times0.1=0.01$$

      **Le modèle X tombe avec la probabilité ~0.01~**, soit une mission sur ~100~ en moyenne. C'est dix fois mieux qu'avec un seul moteur.

   c. Le contraire de « l'un au moins est en panne » est « les deux fonctionnent ». Cet évènement a la probabilité ~0.9*0.9=0.81~, et ~1-0.81=0.19~. **Le modèle Y tombe avec la probabilité ~0.19~.** Un drone à un seul moteur tombe avec la probabilité ~0.1~. **Le modèle Y est donc moins sûr qu'un drone à un seul moteur !** Quand tous les moteurs sont nécessaires, en ajouter un ajoute une cause de panne.

2.
   a. Les quatre pannes sont indépendantes : on multiplie le long du chemin. **La probabilité que les quatre moteurs tombent en panne est ~0.1^4=0.0001~.**
   b. Le moteur qui reste en marche est le premier, le deuxième, le troisième ou le quatrième. **Il y a donc ~4~ chemins.** Chacun contient trois pannes et un moteur en marche :

      $$\begin{align*} 0.1^3\times0.9 &= 0.0009 \\ 4\times0.0009 &= 0.0036 \end{align*}$$

      **Trois moteurs exactement tombent en panne avec la probabilité ~0.0036~.**

   c. Le modèle Z tombe si trois ou quatre moteurs sont en panne. On additionne : ~0.0036+0.0001=0.0037~. **Le modèle Z tombe avec la probabilité ~0.0037~.** C'est moins que ~0.01~ : **il est plus sûr que le modèle X.**

3.
   a. On remplace ~p~ par ~0.4~ :

      $$\begin{align*} f(0.4) &= 0.4^2=0.16 \\ g(0.4) &= 4\times0.4^3\times0.6+0.4^4 \\ &= 0.1536+0.0256 \\ &= 0.1792 \end{align*}$$

      Le modèle Z tombe plus souvent que le modèle X. **Si ~p=0.4~, c'est le modèle X qui est le plus sûr.** Avoir plus de moteurs n'est donc pas toujours mieux.

   b. On développe d'abord les deux dernières parenthèses, puis on multiplie par ~p^2~ :

      $$\begin{align*} (1-p)(1-3p) &= 1-3p-p+3p^2 \\ &= 1-4p+3p^2 \\ p^2(1-p)(1-3p) &= p^2-4p^3+3p^4 \end{align*}$$

      On développe aussi ~f(p)-g(p)~ :

      $$\begin{align*} g(p) &= 4p^3-4p^4+p^4 \\ &= 4p^3-3p^4 \\ f(p)-g(p) &= p^2-4p^3+3p^4 \end{align*}$$

      **On trouve la même expression : $f(p)-g(p)=p^2(1-p)(1-3p)$.**

   c. Le modèle Z est plus sûr si ~g(p)<f(p)~, c'est-à-dire si ~f(p)-g(p)>0~. Comme ~0<p<1~, les facteurs ~p^2~ et ~1-p~ sont strictement positifs. Le signe du produit est donc celui de ~1-3p~. Or ~1-3p>0~ quand $p<\dfrac{1}{3}$.

      **Le modèle Z est plus sûr que le modèle X quand $p<\dfrac{1}{3}$.** Si $p=\dfrac{1}{3}$, les deux modèles se valent. Si $p>\dfrac{1}{3}$, le modèle X est plus sûr. Ajouter des moteurs aide donc seulement si chaque moteur est déjà assez fiable.

4.
   a. Les pannes sont indépendantes : ~0.001*0.001=0.000001~. **Le drone tombe avec la probabilité ~0.000001~**, soit une mission sur un million en moyenne.
   b. On note ~C~ l'évènement « le drone tombe ». Si la batterie lâche, le drone tombe à coup sûr. Si elle tient, il tombe avec la probabilité ~0.000001~, comme à la question 4) a).

      ```probtree
      B:0.0001
        C:1
        \overline{C}:0
      \overline{B}:0.9999
        C:0.000001
        \overline{C}:0.999999
      ```

      On additionne les probabilités des deux chemins qui mènent à ~C~ :

      $$\begin{align*} P(C) &= 0.0001\times1+0.9999\times0.000001 \\ &= 0.0001+0.0000009999 \\ &= 0.0001009999 \end{align*}$$

      **Le drone tombe avec la probabilité ~0.000101~ environ. C'est à peu près cent fois plus que ~0.000001~.** Presque toutes les chutes viennent maintenant de la batterie.

   c. Le moteur ~1~ s'arrête si la batterie lâche, ou si elle tient et que le moteur tombe en panne :

      $$\begin{align*} P(M_1) &= 0.0001+0.9999\times0.001 \\ &= 0.0001+0.0009999 \\ &= 0.0010999 \end{align*}$$

      De même, $P(M_2)=0.0010999$. On compare le produit à la probabilité que les deux moteurs s'arrêtent, trouvée à la question 4) b) :

      $$\begin{align*} P(M_1)\times P(M_2) &\approx 0.0000012 \\ P(M_1\cap M_2) &\approx 0.000101 \end{align*}$$

      Ces nombres sont très différents. **Les évènements $M_1$ et $M_2$ ne sont pas indépendants** : quand un moteur s'arrête, c'est peut-être la batterie, et l'autre s'arrête alors aussi.

      **Conclusion.** Si un seul moteur suffit pour voler, deux moteurs valent mieux qu'un. Avec des pannes indépendantes, le risque passe de ~0.001~ à ~0.000001~ : il est divisé par ~1000~. Avec une batterie commune, il passe de ~0.0010999~ à ~0.000101~ environ : il est divisé par ~11~ seulement. Ajouter encore des moteurs ne servirait presque à rien : le risque resterait supérieur à ~0.0001~, celui de la batterie. **Il faut donc aussi doubler la batterie.**
