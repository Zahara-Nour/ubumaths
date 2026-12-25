On construit chaque main par des choix successifs, en vérifiant que chaque main est obtenue une seule fois.

1.
   a. L'ordre ne compte pas et les cartes sont toutes différentes : une main est une **combinaison** de ~5~ cartes parmi ~52~.

      $$\dbinom{52}{5}=\dfrac{52\times51\times50\times49\times48}{5\times4\times3\times2\times1}=2\,598\,960$$

   b. On choisit la hauteur des ~4~ cartes (~13~ choix, puis les ~4~ cartes sont imposées), puis la dernière carte parmi les ~48~ autres. D'après le principe multiplicatif, il y a **$13\times48=624$ carrés**. Les mains sont équiprobables, donc la probabilité d'un carré est :

      $$\dfrac{624}{2\,598\,960}=\dfrac{1}{4\,165}\approx0.00024$$

      **C'est ~1~ chance sur $4\,165$.**

2.
   a. On choisit la hauteur des ~3~ cartes (~13~ choix), ~3~ cartes parmi les ~4~ de cette hauteur, la hauteur des ~2~ autres (~12~ choix), puis ~2~ cartes parmi ~4~ :

      $$13\times\dbinom{4}{3}\times12\times\dbinom{4}{2}=13\times4\times12\times6=3\,744$$

      **Il y a $3\,744$ fulls.**
   b. On choisit la hauteur des ~3~ cartes, puis ces cartes. Les deux autres hauteurs forment une combinaison de ~2~ hauteurs parmi les ~12~ restantes. Pour chacune, il y a ~4~ cartes possibles :

      $$\begin{align*} 13\times\dbinom{4}{3}\times\dbinom{12}{2}\times4^2 &= 13\times4\times66\times16 \\ &= 54\,912 \end{align*}$$

      **Il y a $54\,912$ brelans.**

3.
   a. Il la compte **deux fois** : une fois avec les rois comme « première paire » et les 7 comme « seconde paire », une autre fois dans l'ordre inverse. **Son erreur est de donner un ordre aux deux paires**, alors qu'elles jouent le même rôle.
   b. On choisit les deux hauteurs ensemble, sans ordre. Il y a $\dbinom{4}{2}=6$ choix de cartes pour chacune, puis la dernière carte se choisit parmi les $52-8=44$ cartes des autres hauteurs :

      $$\dbinom{13}{2}\times6\times6\times44=78\times6\times6\times44=123\,552$$

      **Il y a $123\,552$ doubles paires**, la moitié du nombre annoncé par l'élève.
   c. Dans un full, les deux hauteurs jouent des **rôles différents** : trois rois et deux 7, ce n'est pas la même main que trois 7 et deux rois. Choisir d'abord l'une, puis l'autre, ne compte donc aucune main deux fois.

4.
   a. La suite commence par l'as, 2, 3, …, 9 ou 10 : il y a ~10~ suites de hauteurs. On choisit la suite, puis la couleur : **il y a $10\times4=40$ quintes flush**.
   b. **Couleurs.** On choisit la couleur, puis ~5~ cartes parmi les ~13~ de cette couleur, et on retire les quintes flush :

      $$4\times\dbinom{13}{5}-40=4\times1\,287-40=5\,108$$

      **Il y a $5\,108$ couleurs.**

      **Quintes.** On choisit la suite, puis une carte parmi ~4~ pour chacune des ~5~ hauteurs, et on retire les quintes flush :

      $$10\times4^5-40=10\,240-40=10\,200$$

      **Il y a $10\,200$ quintes.**

5.
   a. On choisit la hauteur de la paire, ses ~2~ cartes, puis ~3~ hauteurs parmi les ~12~ autres et une carte pour chacune :

      $$\begin{align*} 13\times\dbinom{4}{2}\times\dbinom{12}{3}\times4^3 &= 13\times6\times220\times64 \\ &= 1\,098\,240 \end{align*}$$

      **Il y a $1\,098\,240$ paires.**
   b. On choisit ~5~ hauteurs parmi ~13~ en écartant les ~10~ suites : $\dbinom{13}{5}-10=1\,277$ choix. Pour chacune des ~5~ hauteurs, on choisit une des ~4~ couleurs : $4^5$ façons, dont ~4~ donnent des cartes toutes de la même couleur. On les retire :

      $$1\,277\times(4^5-4)=1\,277\times1\,020=1\,302\,540$$

      On ajoute les neuf nombres :

      $$\begin{align*} &40+624+3\,744+5\,108+10\,200=19\,716 \\ &19\,716+54\,912+123\,552=198\,180 \\ &198\,180+1\,098\,240=1\,296\,420 \\ &1\,296\,420+1\,302\,540=2\,598\,960 \end{align*}$$

      **C'est bien le nombre total de mains.**
   c. On divise chaque nombre par $2\,598\,960$ :

      | Main | Nombre | Probabilité |
      | --- | --- | --- |
      | quinte flush | $40$ | $0.000015$ |
      | carré | $624$ | $0.00024$ |
      | full | $3\,744$ | $0.00144$ |
      | couleur | $5\,108$ | $0.00197$ |
      | quinte | $10\,200$ | $0.0039$ |
      | brelan | $54\,912$ | $0.0211$ |
      | double paire | $123\,552$ | $0.0475$ |
      | paire | $1\,098\,240$ | $0.4226$ |
      | rien | $1\,302\,540$ | $0.5012$ |

      **Plus une main est rare, plus elle est forte.** On remarque aussi que, une fois sur deux environ, on n'a rien.

6.
   a. Il y a $\dbinom{32}{5}=201\,376$ mains. Les suites commencent par 7, 8, 9 ou 10 : il y en a ~4~. On reprend les mêmes calculs avec ~8~ hauteurs.

      | Main | Calcul | Nombre |
      | --- | --- | --- |
      | quinte flush | $4\times4$ | $16$ |
      | carré | $8\times28$ | $224$ |
      | full | $8\times4\times7\times6$ | $1\,344$ |
      | couleur | $4\times\dbinom{8}{5}-16$ | $208$ |

   b. **Oui.** Avec ~32~ cartes, la couleur est plus rare que le full, et même que le carré. Pour suivre la rareté, elle devrait passer devant ces deux mains, juste après la quinte flush.
