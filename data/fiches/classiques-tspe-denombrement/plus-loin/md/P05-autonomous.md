On réunit six personnes. Deux personnes sont soit amies, soit inconnues l'une de l'autre. Peut-on être sûr qu'il y a parmi elles trois personnes amies deux à deux, ou trois personnes inconnues deux à deux ?

**Le dessin.** On représente chaque personne par un point, et on relie tous les points deux à deux : en bleu et en trait plein si les deux personnes sont amies, en orange et en pointillés si elles sont inconnues. Un groupe de personnes est **uni** si tous les traits qui les relient sont de la même couleur. On cherche donc un groupe uni de trois personnes.

**Le principe des tiroirs.** On range des objets dans des tiroirs. Si ~5~ objets sont rangés dans ~2~ tiroirs, l'un des tiroirs en contient au moins ~3~ : sinon, chacun en contiendrait au plus ~2~, ce qui ferait au plus ~4~ objets. Ici, les objets seront les traits qui partent d'une même personne, et les tiroirs les deux couleurs.

1. **Six personnes.** Démontrer que, parmi six personnes, il y a toujours un groupe uni de trois personnes. On pourra choisir une personne et étudier les traits qui en partent.
2. **Cinq personnes.** Trouver un coloriage pour cinq personnes où aucun groupe de trois personnes n'est uni. On pourra placer les points aux sommets d'un pentagone.
3. **Dix personnes.** Démontrer que, parmi dix personnes, il y a toujours trois personnes amies deux à deux, ou **quatre** personnes inconnues deux à deux. On pourra montrer que chaque personne a au moins ~4~ amis ou au moins ~6~ inconnus parmi les autres.
4. **Prouver grâce au hasard.** On cherche maintenant une assemblée de ~100~ personnes où aucun groupe de ~10~ personnes n'est uni. Pour chaque paire de personnes, on tire la couleur du trait à pile ou face, avec une pièce équilibrée et des lancers indépendants.

   *Un outil.* Pour deux évènements ~E~ et ~F~, $P(E\cup F)=P(E)+P(F)-P(E\cap F)$, donc $P(E\cup F)\leqslant P(E)+P(F)$. En ajoutant les évènements un par un, on obtient que la probabilité que l'un au moins de plusieurs évènements se réalise est inférieure ou égale à la somme de leurs probabilités. Par exemple, si trois évènements ont chacun une probabilité de ~0.2~, l'un au moins se réalise avec une probabilité d'au plus ~0.6~.

   Calculer la probabilité qu'un groupe donné de ~10~ personnes soit uni. On donne $\dbinom{100}{10}=17\,310\,309\,456\,440$. En déduire qu'une telle assemblée existe. A-t-on trouvé un exemple ?
