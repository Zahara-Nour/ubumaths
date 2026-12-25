Avancer de ~7~ jours ne change pas le jour de la semaine : on compte donc les jours en ne gardant que les restes dans la division par ~7~.

1. Les nombres ~a-b~ et ~c-d~ sont des multiples de ~7~ : il existe des entiers ~k~ et ~p~ tels que ~a-b=7k~ et ~c-d=7p~. Alors :

   $$\begin{align*} (a+c)-(b+d) &= (a-b)+(c-d) \\ &= 7k+7p \\ &= 7(k+p) \end{align*}$$

   C'est un multiple de ~7~, donc $a+c\equiv b+d\ [7]$. Dans une somme, on peut donc remplacer chaque nombre par son reste.

   **Les décalages.** On a $31\equiv3\ [7]$, $30\equiv2\ [7]$ et $28\equiv0\ [7]$. On part de ~0~ en janvier. On ajoute ~3~ après un mois de ~31~ jours, ~2~ après un mois de ~30~ jours et ~0~ après février. On retire ~7~ dès qu'on atteint ~7~ ou plus.

   | Mois | janv. | fév. | mars | avril | mai | juin |
   | --- | --- | --- | --- | --- | --- | --- |
   | $m$ | $0$ | $3$ | $3$ | $6$ | $1$ | $4$ |

   | Mois | juil. | août | sept. | oct. | nov. | déc. |
   | --- | --- | --- | --- | --- | --- | --- |
   | $m$ | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

2. On cherche d'abord le code du 1er janvier de l'année ~2000+n~, puis celui du jour voulu.

   **Les 29 février.** De 2000 à 2099, les années bissextiles sont les années ~2000+4k~, où ~k~ est un entier naturel : la seule année multiple de ~100~ est 2000, qui est bissextile. On compte celles qui sont strictement avant l'année ~2000+n~.

   Si l'année ~2000+n~ est bissextile, alors ~n=4q~ et ~k~ va de ~0~ à ~q-1~ : il y en a ~q~. Sinon, ~n=4q+r~ avec ~r=1~, ~2~ ou ~3~, et ~k~ va de ~0~ à ~q~ : il y en a ~q+1~.

   **Le 1er janvier.** Comme $365=52\times7+1$, on a $365\equiv1\ [7]$ : chaque année fait avancer d'un jour, et chaque 29 février d'un jour de plus. On part du code ~0~. Le code du 1er janvier est donc congru à ~n+q~ si l'année est bissextile, et à ~n+q+1~ sinon.

   **Le jour cherché.** On avance ensuite de ~m~ jours (en ne gardant que le reste) pour arriver au 1er du mois, puis de ~j-1~ jours. Dans une année bissextile, à partir de mars, on avance d'un jour de plus, à cause du 29 février.

   Année non bissextile :

   $$(n+q+1)+m+(j-1)=j+m+n+q$$

   Année bissextile, en janvier ou février :

   $$(n+q)+m+(j-1)=j+m+n+q-1$$

   Année bissextile, à partir de mars :

   $$(n+q)+m+(j-1)+1=j+m+n+q$$

   Dans les trois cas, on retrouve le nombre ~C~ de la méthode. Le code est entre ~0~ et ~6~ : c'est **le reste de ~C~** dans la division par ~7~.

3. **25 décembre 2026.** On a ~j=25~, ~m=5~, ~n=26~ et ~q=6~, car $26=4\times6+2$ :

   $$C=25+5+26+6=62=8\times7+6$$

   Le code est ~6~ : c'est un **vendredi**.

   **Une date de naissance.** La réponse dépend de la date. Par exemple, pour le 5 mai 2010 : ~C=5+1+10+2=18~. Comme $18=2\times7+4$, le code est ~4~ : c'était un mercredi.

4. Pour le 13 d'un mois, ~j=13~. On pose ~K=13+n+q~ : ce nombre est le même pour tous les mois de l'année.

   **Année non bissextile.** Le code du 13 est congru à ~K+m~. D'après la question 1), ~m~ prend toutes les valeurs de ~0~ à ~6~. Les nombres ~K~, ~K+1~, …, ~K+6~ sont sept entiers qui se suivent : leurs restes dans la division par ~7~ sont ~0~, ~1~, …, ~6~ dans un certain ordre. L'un de ces restes est ~6~, le code du vendredi.

   **Année bissextile.** On retire ~1~ en janvier et en février. Pour janvier, cela donne ~-1~, et $-1\equiv6\ [7]$ ; pour février, ~2~. Les nombres ajoutés à ~K~ sont donc :

   | janv. | fév. | mars | avril | mai | juin |
   | --- | --- | --- | --- | --- | --- |
   | $6$ | $2$ | $3$ | $6$ | $1$ | $4$ |

   | juil. | août | sept. | oct. | nov. | déc. |
   | --- | --- | --- | --- | --- | --- |
   | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

   Toutes les valeurs de ~0~ à ~6~ apparaissent encore. Dans les deux cas, **il y a au moins un vendredi 13**.

   **Le maximum.** Le 13 tombe un vendredi pour les mois qui ont une valeur précise dans ces tableaux. La valeur la plus répétée apparaît trois fois : ~3~ dans une année non bissextile (février, mars, novembre), ~6~ dans une année bissextile (janvier, avril, juillet). Il y a donc **au maximum trois vendredis 13** par an.

   Ce maximum est atteint en 2026 : ~K=13+26+6=45~ et $45\equiv3\ [7]$. Les mois de décalage ~3~ donnent le code ~3+3=6~ : février, mars et novembre ont un vendredi 13.
