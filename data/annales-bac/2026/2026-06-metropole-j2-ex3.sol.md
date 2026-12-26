1. **Affirmation 1 : vraie.**

   L'énoncé donne $P(O)=0{,}52$, $P_O(F)=0{,}32$ et $P(F)=0{,}2$. On cherche la probabilité de $O$ sachant $F$.

   On calcule d'abord :

   $$P(O\,\cap\,F)=P(O)\times P_O(F)$$

   donc $P(O\,\cap\,F)=0{,}52\times0{,}32=0{,}1664$. On en déduit :

   $$P_F(O)=\dfrac{P(O\,\cap\,F)}{P(F)}=\dfrac{0{,}1664}{0{,}2}=0{,}832.$$
2. On répète $5\,000$ fois, de manière indépendante, la même épreuve : choisir une personne et regarder si c'est un musicien professionnel. La probabilité de succès est $0{,}062$. La variable $X$ compte les succès : elle suit donc la loi binomiale de paramètres $n=5\,000$ et $p=0{,}062$.

   **Affirmation 2 : fausse.**

   À la calculatrice, $P(X\leqslant340)\approx0{,}962$, soit $1{,}0$ en arrondissant au dixième, et non $0{,}4$.

   *Vérification :* l'espérance de $X$ est $5\,000\times0{,}062=310$. La valeur $340$ est au-dessus de cette moyenne, donc une probabilité nettement plus grande que $0{,}4$ n'est pas surprenante.

   **Affirmation 3 : vraie.**

   L'espérance de $X$ est $E(X)=np=310$. Sa variance est :

   $$V(X)=np(1-p)=310\times0{,}938=290{,}78$$

   Comme $230=310-80$ et $390=310+80$, l'évènement $230<X<390$ signifie que l'écart entre $X$ et $310$ est strictement inférieur à $80$. L'évènement contraire est donc $|X-310|\geqslant80$.

   L'inégalité de Bienaymé-Tchebychev, avec $\delta=80$, donne :

   $$P(|X-310|\geqslant80)\leqslant\dfrac{290{,}78}{80^2}$$

   Or $\dfrac{290{,}78}{6\,400}\approx0{,}0454$, qui est inférieur à $0{,}046$. En passant à l'évènement contraire :

   $$P(230<X<390)\geqslant1-0{,}046$$

   Cette probabilité est donc supérieure ou égale à $0{,}954$. Il y a bien plus de 95 % de chance que le nombre de musiciens professionnels soit strictement compris entre 230 et 390.
3. **Affirmation 4 : vraie.**

   Pour former une équipe, on choisit 2 musiciens professionnels parmi 4, puis 3 personnes parmi les 6 autres. L'ordre ne compte pas : on dénombre des combinaisons.

   Le nombre de choix des 2 musiciens est :

   $$\dfrac{4\times3}{2\times1}=6$$

   Pour les 3 autres joueurs, il est égal à :

   $$\dfrac{6\times5\times4}{3\times2\times1}=20$$

   D'après le principe multiplicatif, on peut former $6\times20=120$ équipes différentes.

   *Remarque :* on compte ici les équipes possibles, comme le demande l'affirmation, et non les matchs. Quand une équipe est choisie, les 5 personnes restantes forment l'équipe adverse, qui compte bien 2 musiciens et 3 autres joueurs. Chaque match réunit deux de ces 120 équipes, il y a donc 60 matchs possibles.
