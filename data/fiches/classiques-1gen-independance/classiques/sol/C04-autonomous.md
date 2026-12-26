L'idée : tant que les pannes sont indépendantes, on multiplie les probabilités, et une double panne devient très rare. Mais tout repose sur cette hypothèse.

1. Chaque moteur tombe en panne avec la probabilité ~0.1~ et fonctionne avec la probabilité ~0.9~. Les pannes sont indépendantes : on multiplie les probabilités le long des chemins.

   **Modèle X.** Il tombe si les deux moteurs sont en panne : ~0.1*0.1=0.01~. **Il tombe avec la probabilité ~0.01~.**

   **Modèle Y.** Il vole si les deux moteurs fonctionnent : ~0.9*0.9=0.81~. Il tombe dans le cas contraire : ~1-0.81=0.19~. **Il tombe avec la probabilité ~0.19~.**

   Un drone à un seul moteur tombe avec la probabilité ~0.1~. **Le modèle X est dix fois plus sûr, mais le modèle Y est moins sûr !** Quand tous les moteurs sont nécessaires, en ajouter un ajoute une cause de panne.

2. Le modèle Z tombe si trois ou quatre moteurs sont en panne.

   Les quatre moteurs tombent en panne avec la probabilité ~0.1^4=0.0001~.

   Si trois moteurs exactement sont en panne, celui qui marche est le premier, le deuxième, le troisième ou le quatrième. Cela fait ~4~ chemins, chacun avec trois pannes et un moteur en marche :

   $$\begin{align*} 0.1^3\times0.9 &= 0.0009 \\ 4\times0.0009 &= 0.0036 \end{align*}$$

   On additionne : ~0.0036+0.0001=0.0037~. **Le modèle Z tombe avec la probabilité ~0.0037~. Il est plus sûr que le modèle X.**

3.
   a. Le modèle X tombe si ses deux moteurs sont en panne. **Donc ~f(p)=p^2~.**

      Le modèle Z tombe si trois ou quatre moteurs sont en panne. Quatre pannes ont la probabilité ~p^4~. Pour trois pannes exactement, il y a ~4~ chemins, chacun de probabilité ~p^3*(1-p)~. **Donc ~g(p)=4p^3*(1-p)+p^4~.**

   b. On développe les deux expressions séparément :

      $$\begin{align*} g(p) &= 4p^3-4p^4+p^4 \\ &= 4p^3-3p^4 \\ f(p)-g(p) &= p^2-4p^3+3p^4 \end{align*}$$

      $$\begin{align*} (1-p)(1-3p) &= 1-3p-p+3p^2 \\ &= 1-4p+3p^2 \\ p^2(1-p)(1-3p) &= p^2-4p^3+3p^4 \end{align*}$$

      **On trouve la même expression : $f(p)-g(p)=p^2(1-p)(1-3p)$.**

   c. Le modèle Z est plus sûr si ~f(p)-g(p)>0~. Comme ~0<p<1~, les facteurs ~p^2~ et ~1-p~ sont strictement positifs. Le signe du produit est donc celui de ~1-3p~. Or ~1-3p>0~ quand $p<\dfrac{1}{3}$.

      **Le modèle Z est plus sûr que le modèle X quand $p<\dfrac{1}{3}$.** Si $p=\dfrac{1}{3}$, les deux modèles se valent. Si $p>\dfrac{1}{3}$, le modèle X est plus sûr. Par exemple, ~f(0.4)=0.16~ et ~g(0.4)=0.1792~. Ajouter des moteurs aide donc seulement si chaque moteur est déjà assez fiable.

4.
   a. Les pannes sont indépendantes : ~0.001*0.001=0.000001~. **Le drone tombe avec la probabilité ~0.000001~**, soit une mission sur un million en moyenne.
   b. On note ~B~ l'évènement « la batterie lâche » et ~C~ l'évènement « le drone tombe ». Si la batterie lâche, le drone tombe à coup sûr. Si elle tient, il tombe avec la probabilité ~0.000001~.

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

      De même, $P(M_2)=0.0010999$. Les deux moteurs s'arrêtent exactement quand le drone tombe, donc $P(M_1\cap M_2)=P(C)$. On compare :

      $$\begin{align*} P(M_1)\times P(M_2) &\approx 0.0000012 \\ P(M_1\cap M_2) &\approx 0.000101 \end{align*}$$

      Ces nombres sont très différents. **Les évènements $M_1$ et $M_2$ ne sont pas indépendants** : quand un moteur s'arrête, c'est peut-être la batterie, et l'autre s'arrête alors aussi.

      **Conseil.** Le second moteur reste utile. Mais avec une batterie commune, le risque passe de ~0.0010999~ à ~0.000101~ environ : il est divisé par ~11~ seulement, au lieu de ~1000~ avec des pannes indépendantes. Ajouter encore des moteurs ne servirait presque à rien : le risque resterait supérieur à ~0.0001~, celui de la batterie. **Il faut doubler aussi la batterie.**
