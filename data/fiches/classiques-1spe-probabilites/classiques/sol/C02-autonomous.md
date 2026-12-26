A reçoit ~64~ pistoles s'il l'emporte, et rien sinon. Si ~p~ est la probabilité qu'il l'emporte, l'espérance de la somme qu'il reçoit est $64\times p+0\times(1-p)=64p$. Il suffit donc de calculer ~p~ pour chaque score.

1. Il reste au plus deux parties. Si A gagne la première, le jeu est fini. Sur l'arbre, on note le gagnant de chaque partie.

   ```probtree
   A:1/2
   B:1/2
     A:1/2
     B:1/2
   ```

   $$p=\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{3}{4}$$

   Comme $64\times\dfrac{3}{4}=48$, le partage juste est **~48~ pistoles pour A et ~16~ pour B**.

2. **À 2 à 0.** Si A gagne la partie suivante, il l'emporte. Si B la gagne, le score est 2 à 1, et A l'emporte alors avec la probabilité $\dfrac{3}{4}$. D'après la formule des probabilités totales :

   $$p=\dfrac{1}{2}\times1+\dfrac{1}{2}\times\dfrac{3}{4}=\dfrac{7}{8}$$

   Comme $64\times\dfrac{7}{8}=56$, le partage juste est **~56~ pistoles pour A et ~8~ pour B**.

   **À 1 à 0.** Après la partie suivante, le score est 2 à 0 ou 1 à 1. À 1 à 1, les deux joueurs sont dans la même situation : A l'emporte avec la probabilité $\dfrac{1}{2}$. Donc :

   $$p=\dfrac{1}{2}\times\dfrac{7}{8}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{11}{16}$$

   Comme $64\times\dfrac{11}{16}=44$, le partage juste est **~44~ pistoles pour A et ~20~ pour B**.

3. À 1 à 0, A a besoin de ~2~ victoires et B de ~3~. En ~4~ parties, si A en gagne au moins ~2~, B en gagne au plus ~2~ : A l'emporte. Si A en gagne au plus une, B en gagne au moins ~3~ : B l'emporte. **Un seul joueur peut donc atteindre son but en ~4~ parties** : jouer des parties inutiles ne change pas le vainqueur.

   Il y a ~2^4=16~ issues. Elles sont équiprobables, car les parties sont équitables et indépendantes. A gagne au plus une partie dans ~1+4=5~ issues : aucune partie gagnée, ou une seule, à l'une des ~4~ places. Il en gagne au moins ~2~ dans les ~11~ autres. On retrouve $p=\dfrac{11}{16}$ et le partage **~44~ et ~20~**.

4. À 2 à 1, A perd seulement s'il perd deux parties de suite, avec la probabilité $\left(\dfrac{1}{3}\right)^2=\dfrac{1}{9}$. Donc $p=\dfrac{8}{9}$ et :

   $$64\times\dfrac{8}{9}=\dfrac{512}{9}\approx56.89$$

   Le partage juste est **environ ~56.89~ pistoles pour A et ~7.11~ pour B**.

   Le partage proportionnel donnerait à A les deux tiers de la somme, soit environ ~42.67~ pistoles, quelle que soit la force des joueurs. C'est moins que sa part juste, même entre joueurs de même force (~48~) : ce partage regarde les parties passées, et non les chances de l'emporter.
