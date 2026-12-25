On range les rangées par familles. Quand ~p~ est premier, toutes les familles ont ~p~ rangées, sauf celles des rangées d'une seule couleur : c'est ce qui donne la divisibilité.

1. **Avec ~4~ perles.** La famille de BBOO est BBOO, BOOB, OOBB, OBBO : elle a ~4~ rangées. Celle de BOBO est BOBO, OBOB : **elle n'en a que ~2~**. Le nombre ~4~ n'est pas premier.

   **Avec ~p~ premier.** L'entier ~s~ existe, car le décalage de ~p~ redonne la rangée. On écrit $p=s\times q+r$, avec $0\leqslant r<s$. Décaler de ~s~ ne change pas la rangée, donc décaler de $s\times q$ non plus. Décaler de ~p~, c'est décaler de $s\times q$, puis de ~r~ : comme le décalage de ~p~ redonne la rangée, celui de ~r~ aussi. Si ~r~ n'était pas nul, il serait plus petit que ~s~ et conviendrait, ce qui est impossible. Donc ~r=0~, et ~s~ divise ~p~. Comme ~p~ est premier, ~s=1~ ou ~s=p~.

   Si ~s=1~, chaque perle a la même couleur que la suivante : toutes les perles ont la même couleur. Pour une rangée qui a au moins deux couleurs, on a donc ~s=p~.

   Montrons que les décalages de ~0~, ~1~, …, ~p-1~ donnent alors des rangées toutes différentes. Supposons que ceux de ~i~ et de ~j~ donnent la même rangée, avec $0\leqslant i<j\leqslant p-1$. On décale encore ces deux rangées de ~p-i~ : la première redevient la rangée de départ, et la seconde est la rangée de départ décalée de ~p+(j-i)~, donc de ~j-i~. Le décalage de ~j-i~ redonnerait ainsi la rangée, avec $1\leqslant j-i<p$ : c'est impossible, puisque ~s=p~.

   Décaler de ~p~ ou plus n'apporte rien de nouveau. **La famille contient exactement ~p~ rangées.**

2. **Le théorème.** Il y a $a^p$ rangées, dont ~a~ d'une seule couleur. Il en reste $a^p-a$. On peut toujours revenir en arrière (décaler de ~k~, puis de ~p-k~, redonne la rangée), donc chaque rangée appartient à une seule famille. Les $a^p-a$ rangées sont ainsi réparties en familles de ~p~ rangées, sans élément commun. **Donc ~p~ divise $a^p-a$.**

   **Les colliers.** Un collier correspond à une famille. Il y a ~a~ familles d'une rangée et $\dfrac{a^p-a}{p}$ familles de ~p~ rangées. **Le nombre de colliers est $\dfrac{a^p-a}{p}+a$.** Pour ~p=5~ et ~a=3~ :

   $$\dfrac{3^5-3}{5}+3=\dfrac{240}{5}+3=48+3=51$$

   **On peut fabriquer ~51~ colliers.**

3. **Le nombre ~9~.** Si ~9~ était premier, il diviserait $2^9-2$, d'après la question 2) avec ~a=2~. Or $2^9-2=510=9\times56+6$ : le reste est ~6~, il n'est pas nul. **Donc ~9~ n'est pas premier.**

   **La proposition de l'élève.** C'est la réciproque du théorème. L'instruction `pow(2, 341, 341)` renvoie ~2~ : il existe un entier ~q~ tel que $2^{341}=341\times q+2$, donc ~341~ divise $2^{341}-2$. Pourtant, $341=11\times31$ n'est pas premier. **La proposition est fausse** : ce test permet de prouver qu'un nombre n'est pas premier, mais pas qu'il est premier.
