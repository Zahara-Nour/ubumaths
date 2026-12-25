Avancer de ~7~ jours ne change pas le jour de la semaine : on compte donc les jours en ne gardant que les restes dans la division par ~7~.

1.
   a. On effectue les divisions euclidiennes :

      $$\begin{align*} 28 &= 4\times7+0 \\ 30 &= 4\times7+2 \\ 31 &= 4\times7+3 \\ 365 &= 52\times7+1 \\ 366 &= 52\times7+2 \end{align*}$$

      Donc $28\equiv0\ [7]$, $30\equiv2\ [7]$, $31\equiv3\ [7]$, $365\equiv1\ [7]$ et $366\equiv2\ [7]$.

   b. Les nombres ~a-b~ et ~c-d~ sont des multiples de ~7~ : il existe des entiers ~k~ et ~p~ tels que ~a-b=7k~ et ~c-d=7p~. Alors :

      $$\begin{align*} (a+c)-(b+d) &= (a-b)+(c-d) \\ &= 7k+7p \\ &= 7(k+p) \end{align*}$$

      C'est un multiple de ~7~, donc $a+c\equiv b+d\ [7]$.

   c. Il existe des entiers ~k~ et ~p~ tels que ~a-b=7k~ et ~b-c=7p~. Alors ~a-c=(a-b)+(b-c)=7(k+p)~ : c'est un multiple de ~7~, donc $a\equiv c\ [7]$.

      Dans un calcul de jours, on peut donc remplacer chaque nombre par son reste.

2.
   a. Du 1er février au 1er mars, il s'écoule ~28~ jours, et $28\equiv0\ [7]$. Le décalage ne change donc pas.

   b. On part de ~0~ en janvier. On ajoute ~3~ après un mois de ~31~ jours, ~2~ après un mois de ~30~ jours et ~0~ après février. On retire ~7~ dès qu'on atteint ~7~ ou plus.

      | Mois | janv. | fév. | mars | avril | mai | juin |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $0$ | $3$ | $3$ | $6$ | $1$ | $4$ |

      | Mois | juil. | août | sept. | oct. | nov. | déc. |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

      Par exemple, pour mai : ~6+2=8~, et $8\equiv1\ [7]$.

3.
   a. Jusqu'au 1er janvier 2011, on a passé les 29 février de 2000, 2004 et 2008 : il y en a **~3~**. Jusqu'au 1er janvier 2012, il y en a encore **~3~**, car celui de 2012 n'est pas passé.

      **Cas général.** De 2000 à 2099, les années bissextiles sont les années ~2000+4k~, où ~k~ est un entier naturel : la seule année multiple de ~100~ est 2000, qui est bissextile. On compte celles qui sont strictement avant l'année ~2000+n~.

      Si l'année ~2000+n~ est bissextile, alors ~n=4q~. Les valeurs de ~k~ possibles vont de ~0~ à ~q-1~ : il y en a **~q~**.

      Sinon, ~n=4q+r~ avec ~r=1~, ~2~ ou ~3~. Les valeurs de ~k~ possibles vont de ~0~ à ~q~ : il y en a **~q+1~**.

   b. Entre les deux 1er janvier, il s'écoule ~n~ années de ~365~ jours, plus un jour par 29 février. Or $365\equiv1\ [7]$ : chaque année fait avancer d'un jour. On part du code ~0~ (samedi).

      Si l'année est bissextile, le code du 1er janvier est donc congru à **~n+q~**. Sinon, il est congru à **~n+q+1~**.

   c. Du 1er janvier au jour ~j~ d'un mois de décalage ~m~, on avance de ~m~ jours (en ne gardant que le reste) pour arriver au 1er du mois, puis de ~j-1~ jours. Dans une année bissextile, à partir de mars, on avance d'un jour de plus, à cause du 29 février.

      **Année non bissextile.** Le code est congru à :

      $$(n+q+1)+m+(j-1)=j+m+n+q$$

      **Année bissextile, en janvier ou février.** Le code est congru à :

      $$(n+q)+m+(j-1)=j+m+n+q-1$$

      **Année bissextile, à partir de mars.** Le code est congru à :

      $$(n+q)+m+(j-1)+1=j+m+n+q$$

      Dans les trois cas, on retrouve le nombre ~C~ de la méthode. Le code est entre ~0~ et ~6~ : c'est **le reste de ~C~** dans la division par ~7~.

4.
   a. **14 juillet 2011.** On a ~j=14~, ~m=6~, ~n=11~ et ~q=2~ :

      $$C=14+6+11+2=33=4\times7+5$$

      Le code est ~5~ : c'était un **jeudi**.

      **29 février 2012.** On a ~j=29~, ~m=3~, ~n=12~ et ~q=3~. L'année est bissextile et le mois est février, donc on retire ~1~ :

      $$C=29+3+12+3-1=46=6\times7+4$$

      Le code est ~4~ : c'était un **mercredi**.

      **25 décembre 2026.** On a ~j=25~, ~m=5~, ~n=26~ et ~q=6~ :

      $$C=25+5+26+6=62=8\times7+6$$

      Le code est ~6~ : c'est un **vendredi**.

   b. La réponse dépend de la date. Par exemple, pour le 5 mai 2010 : ~j=5~, ~m=1~, ~n=10~ et ~q=2~, donc ~C=5+1+10+2=18~. Comme $18=2\times7+4$, le code est ~4~ : c'était un mercredi. Pour une naissance avant 2000, il faut la règle de la question 5).

5.
   a. En cent ans, on compte ~100~ années de ~365~ jours, plus un jour par 29 février. Parmi ~100~ années de suite, ~25~ sont multiples de ~4~. Ici, elles sont toutes bissextiles, car le seul multiple de ~100~ rencontré est 2000. On obtient :

      $$100\times365+25=36\,525$$

   b. On a $36\,525=7\times5217+6$, donc $36\,525\equiv6\ [7]$, et $6\equiv-1\ [7]$. En avançant de cent ans, le code diminue donc de ~1~ (modulo ~7~).

      Dans l'autre sens, en reculant de cent ans, **il augmente de ~1~**. On applique donc la méthode à l'année qui a les mêmes deux derniers chiffres, de 2001 à 2099, puis on ajoute ~1~. Les deux années sont bissextiles en même temps, donc la correction de janvier et février est la même.

   c. On a ~j=12~, ~m=6~, ~n=98~ et ~q=24~. On ajoute ~1~ :

      $$12+6+98+24+1=141=20\times7+1$$

      Le code est ~1~ : c'était un **dimanche**.

6.
   a. Pour le 13 d'un mois, ~j=13~. Le code est congru à ~13+m+n+q~, avec ~1~ de plus pour les années 1901 à 1999. On pose donc ~K=13+n+q~, ou ~K=14+n+q~ avant 2000 : ce nombre ne dépend pas du mois, et le code est congru à **~K+m~**.

      Dans les tableaux de la question 2) b), le décalage ~m~ prend toutes les valeurs de ~0~ à ~6~. Les nombres ~K~, ~K+1~, …, ~K+6~ sont sept entiers qui se suivent : leurs restes dans la division par ~7~ sont ~0~, ~1~, …, ~6~ dans un certain ordre. L'un de ces restes est ~6~, le code du vendredi : **il y a au moins un vendredi 13**.

   b. On retire ~1~ en janvier et en février. Pour janvier, cela donne ~0-1=-1~, et $-1\equiv6\ [7]$ ; pour février, ~3-1=2~. Le code du 13 est encore congru à ~K~ plus un nombre, qui vaut :

      | janv. | fév. | mars | avril | mai | juin |
      | --- | --- | --- | --- | --- | --- |
      | $6$ | $2$ | $3$ | $6$ | $1$ | $4$ |

      | juil. | août | sept. | oct. | nov. | déc. |
      | --- | --- | --- | --- | --- | --- |
      | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

      Toutes les valeurs de ~0~ à ~6~ apparaissent encore : **il y a au moins un vendredi 13**, comme à la question 6) a).

   c. Le 13 tombe un vendredi pour les mois qui ont une valeur précise du décalage. Il suffit donc de chercher la valeur la plus répétée. Dans une année non bissextile, c'est ~3~, trois fois (février, mars, novembre). Dans une année bissextile, c'est ~6~, trois fois (janvier, avril, juillet). Il y a donc **au maximum trois vendredis 13** dans une année.

      En 2026, ~n=26~ et ~q=6~, donc ~K=13+26+6=45~, et $45\equiv3\ [7]$. On cherche ~m~ tel que $3+m\equiv6\ [7]$ : c'est ~m=3~. Il y a **trois vendredis 13 en 2026 : en février, en mars et en novembre**.

   d. En ~400~ ans, le nombre de jours est :

      $$400\times365+97=146\,097$$

      Or $146\,097=7\times20\,871$ : c'est un multiple de ~7~. Après ~400~ ans, une même date retombe donc le même jour de la semaine. De plus, les années bissextiles reviennent aux mêmes places, car ajouter ~400~ ne change pas le fait d'être multiple de ~4~, de ~100~ ou de ~400~. **Le calendrier se répète tous les ~400~ ans.**
