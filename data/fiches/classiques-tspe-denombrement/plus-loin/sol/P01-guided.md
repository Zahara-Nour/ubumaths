Compter directement les coupes est difficile, car les répétitions gênent. L'idée est de coder chaque coupe par un mot de deux lettres différentes : compter ces mots revient à choisir des places.

1.
   a. Un triplet de parfums est un ~3~-uplet d'éléments d'un ensemble à ~5~ éléments. D'après le principe multiplicatif, il y en a **$5^3=125$**.

   b. Son résultat est $\dfrac{125}{3!}=\dfrac{125}{6}\approx20.83$. **Un nombre de coupes est un entier** : ce résultat est donc faux.

   c. Pour les parfums ~1~, ~2~ et ~3~, on compte les permutations de trois parfums distincts : **$3!=6$ triplets**. Pour deux boules du parfum ~1~ et une du parfum ~2~, on choisit seulement la place du parfum ~2~ : **~3~ triplets**. Pour trois boules du parfum ~1~ : **~1~ seul triplet**.

      Diviser par ~6~ serait juste si chaque coupe provenait de ~6~ triplets. **Ce n'est pas le cas des coupes où un parfum est répété.**

2.
   a. Le mot BEBEBBE commence par une barre : aucune boule du parfum ~1~. On lit ensuite une boule du parfum ~2~, une du parfum ~3~, aucune du parfum ~4~, une du parfum ~5~. C'est la coupe **« parfums ~2~, ~3~ et ~5~ »**.

      Pour trois boules du parfum ~4~, on passe trois bacs, on prend trois boules, puis on passe au dernier bac : **BBBEEEB**.

   b. Une coupe est connue dès que l'on connaît le nombre de boules de chaque parfum. Ces cinq nombres donnent un mot et un seul : on écrit autant de E que de boules du parfum ~1~, une barre, puis de même pour les parfums suivants. Ce mot contient ~3~ lettres E et ~4~ lettres B.

      Réciproquement, dans un tel mot, les ~4~ barres délimitent ~5~ zones, une par parfum. Le nombre de E de chaque zone donne la coupe. La correspondance fonctionne donc dans les deux sens : il y a autant de coupes que de mots.

      Un tel mot a ~7~ lettres. Il est déterminé par les places de ses ~3~ lettres E, c'est-à-dire par une combinaison de ~3~ places parmi ~7~ :

      $$\dbinom{7}{3}=\dfrac{7\times6\times5}{3\times2\times1}=35$$

      **On peut commander ~35~ coupes différentes.**

   c. On sépare trois cas disjoints. D'après le principe additif, on ajoute les trois nombres : **$10+20+5=35$**. On retrouve bien le résultat.
      - Trois parfums différents : une combinaison de ~3~ parfums parmi ~5~, soit $\dbinom{5}{3}=10$ coupes.
      - Exactement deux parfums : on choisit celui qui est pris deux fois (~5~ choix), puis l'autre (~4~ choix), soit ~20~ coupes.
      - Un seul parfum : ~5~ coupes.

3.
   a. On écrit une lettre E par objet, donc ~k~ lettres E. Pour séparer ~n~ sortes, il faut ~n-1~ barres. Le mot a donc ~n+k-1~ lettres.

      Comme à la question 2) b), les choix correspondent exactement à ces mots, et chaque mot est déterminé par les places de ses ~k~ lettres E parmi les ~n+k-1~ places. **Le nombre de choix est $\dbinom{n+k-1}{k}$.**

   b. Un domino est un choix de ~k=2~ nombres parmi ~n=7~ (les nombres de ~0~ à ~6~), répétitions permises, sans ordre. Il y en a :

      $$\dbinom{8}{2}=\dfrac{8\times7}{2}=28$$

      **Le jeu contient ~28~ dominos.**

   c. Les bonbons sont identiques : une distribution est connue dès que l'on sait combien chaque enfant en reçoit. Ces quatre nombres sont des entiers naturels dont la somme est ~10~. Réciproquement, chaque solution $(x_1\,;x_2\,;x_3\,;x_4)$ décrit une distribution. Il y a donc autant de distributions que de solutions.

      Chaque bonbon « choisit » un enfant : on fait ~k=10~ choix parmi ~n=4~ enfants, avec répétition et sans ordre. Le nombre de distributions est :

      $$\dbinom{13}{10}=\dbinom{13}{3}=\dfrac{13\times12\times11}{6}=286$$

      **Il y a ~286~ distributions.**

   d. On donne d'abord un bonbon à chaque enfant : il n'y a qu'une façon de le faire, puisque les bonbons sont identiques. Il reste ~6~ bonbons à distribuer librement à ~4~ enfants. Avec ~n=4~ et ~k=6~ :

      $$\dbinom{9}{6}=\dbinom{9}{3}=\dfrac{9\times8\times7}{6}=84$$

      **Il y a ~84~ distributions où chaque enfant reçoit au moins un bonbon.**

4.
   a. Un résultat est un choix de ~k=3~ nombres parmi ~n=6~, répétitions permises, sans ordre. Il y en a :

      $$\dbinom{8}{3}=\dfrac{8\times7\times6}{6}=56$$

   b. Avec trois couleurs, l'univers est l'ensemble des triplets de nombres de ~1~ à ~6~ : il y en a **$6^3=216$, équiprobables**, car les dés sont équilibrés et indépendants. On compte les triplets favorables.
      - Trois ~1~ : un seul triplet, donc une probabilité de **$\dfrac{1}{216}$**.
      - Deux ~1~ et un ~2~ : le ~2~ peut être sur l'un des trois dés, donc **$\dfrac{3}{216}=\dfrac{1}{72}$**.
      - Un ~1~, un ~2~ et un ~3~ : $3!=6$ triplets, donc **$\dfrac{6}{216}=\dfrac{1}{36}$**.

   c. Il y a bien ~56~ résultats, mais **ils ne sont pas équiprobables** : on vient de voir que « ~1~, ~2~, ~3~ » est six fois plus probable que « ~1~, ~1~, ~1~ ». On ne divise par le nombre de résultats que s'ils ont tous la même probabilité. Les combinaisons avec répétition comptent des résultats ; elles ne donnent pas directement des probabilités.

5.
   a. On ajoute ~0~, ~1~ et ~2~ :
      - $(1\,;1\,;3)$ donne **$(1\,;2\,;5)$** ;
      - $(2\,;4\,;4)$ donne **$(2\,;5\,;6)$** ;
      - $(5\,;5\,;5)$ donne **$(5\,;6\,;7)$**.

   b. Pour ~i~ de ~1~ à ~k-1~ :

      $$\begin{align*} b_{i+1}-b_i &= (a_{i+1}+i)-(a_i+i-1) \\ &= a_{i+1}-a_i+1 \end{align*}$$

      Comme $a_{i+1}\geqslant a_i$, cette différence est supérieure ou égale à ~1~ : **les nombres $b_i$ sont rangés dans l'ordre strictement croissant**.

      Le plus petit est $b_1=a_1\geqslant1$. Le plus grand est $b_k=a_k+k-1\leqslant n+k-1$. **Ils sont donc tous compris entre ~1~ et ~n+k-1~.**

   c. Si une telle liste existe, elle vérifie $a_i=b_i-i+1$ pour tout ~i~ : il y en a donc au plus une. Vérifions que cette formule convient.

      Les $b_i$ sont des entiers et $b_{i+1}>b_i$, donc $b_{i+1}\geqslant b_i+1$. Alors :

      $$a_{i+1}-a_i=b_{i+1}-b_i-1\geqslant0$$

      Les $a_i$ sont donc rangés dans l'ordre croissant. De plus, $a_1=b_1\geqslant1$ et $a_k=b_k-k+1\leqslant n$ : tous les $a_i$ sont compris entre ~1~ et ~n~.

      Il y a donc autant de choix de ~k~ objets que de listes strictement croissantes de ~k~ entiers compris entre ~1~ et ~n+k-1~. Une telle liste revient à choisir ~k~ entiers distincts parmi ~n+k-1~, sans ordre, puisqu'il n'y a qu'une façon de les ranger. **On retrouve $\dbinom{n+k-1}{k}$.**

6.
   a. Le deuxième numéro est au moins égal au premier, et le troisième au moins égal au deuxième.

      ```python
      total = 0
      for p1 in range(1, 6):
          for p2 in range(p1, 6):
              for p3 in range(p2, 6):
                  total = total + 1
      print(total)
      ```

      Le programme affiche **~35~** : c'est le nombre de coupes trouvé à la question 2).

   b. Un dé donne un nombre de ~1~ à ~6~ : on remplace les trois `6` par `7`, car `range(1, 7)` s'arrête à ~6~. Le programme affiche alors **~56~**.
