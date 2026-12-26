On construit chaque main par des choix successifs, en vérifiant que chaque main est obtenue une seule fois.

1. L'ordre ne compte pas et les cartes sont toutes différentes : une main est une **combinaison** de ~5~ cartes parmi ~52~. Il y en a :

   $$\dbinom{52}{5}=\dfrac{52\times51\times50\times49\times48}{5\times4\times3\times2\times1}=2\,598\,960$$

   On applique ensuite le principe multiplicatif.

   **Quinte flush.** La suite commence par l'as, 2, 3, …, 9 ou 10 : ~10~ suites, puis ~4~ couleurs. Il y en a $10\times4=40$.

   **Carré.** ~13~ hauteurs, puis ~48~ choix pour la dernière carte. Il y en a $13\times48=624$.

   **Full.** On choisit la hauteur des ~3~ cartes, ces cartes, la hauteur des ~2~ autres, puis ces cartes :

   $$13\times\dbinom{4}{3}\times12\times\dbinom{4}{2}=13\times4\times12\times6=3\,744$$

   **Couleur.** On choisit la couleur, puis ~5~ cartes parmi les ~13~ de cette couleur, et on retire les quintes flush :

   $$4\times\dbinom{13}{5}-40=4\times1\,287-40=5\,108$$

   Les mains sont équiprobables : on divise par $2\,598\,960$.

   | Main | Nombre | Probabilité |
   | --- | --- | --- |
   | quinte flush | $40$ | $0.000015$ |
   | carré | $624$ | $0.00024$ |
   | full | $3\,744$ | $0.00144$ |
   | couleur | $5\,108$ | $0.00197$ |

   **L'ordre du poker suit la rareté des mains.** Un carré, par exemple, c'est ~1~ chance sur $4\,165$.

2. L'élève compte la main « deux rois, deux 7 et un as » **deux fois** : avec les rois comme première paire et les 7 comme seconde, puis dans l'ordre inverse. **Son erreur est de donner un ordre aux deux paires**, alors qu'elles jouent le même rôle.

   On choisit donc les deux hauteurs ensemble, sans ordre. Il y a $\dbinom{4}{2}=6$ choix de cartes pour chacune, puis $52-8=44$ choix pour la dernière carte :

   $$\dbinom{13}{2}\times6\times6\times44=78\times6\times6\times44=123\,552$$

   **Il y a $123\,552$ doubles paires**, la moitié du nombre annoncé.

   Dans un full, les deux hauteurs jouent des **rôles différents** : trois rois et deux 7, ce n'est pas la même main que trois 7 et deux rois. Choisir l'une, puis l'autre, ne compte donc aucune main deux fois.

3. Il y a $\dbinom{32}{5}=201\,376$ mains équiprobables : il suffit de comparer les nombres de mains. Les suites commencent par 7, 8, 9 ou 10 : il y en a ~4~, donc $4\times4=16$ quintes flush.

   | Main | Calcul | Nombre |
   | --- | --- | --- |
   | couleur | $4\times\dbinom{8}{5}-16$ | $208$ |
   | carré | $8\times28$ | $224$ |
   | full | $8\times4\times7\times6$ | $1\,344$ |

   **Oui, il faudrait changer l'ordre.** Avec ~32~ cartes, la couleur est plus rare que le full, et même que le carré : elle devrait battre ces deux mains.
