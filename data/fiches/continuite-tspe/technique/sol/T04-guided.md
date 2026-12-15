1. **Vrai.** C'est un théorème du cours : une fonction dérivable en ~a~ est continue en ~a~.
2. **Faux.** Contre-exemple : la fonction valeur absolue $x\mapsto|x|$ est continue en ~0~, mais elle n'est pas dérivable en ~0~ (son taux d'accroissement en ~0~ vaut ~-1~ à gauche et ~1~ à droite : voir l'exercice « La valeur absolue en 0 »).
3. **Vrai.** C'est la contraposée de l'affirmation 1) : si ~f~ était dérivable en ~a~, elle serait continue en ~a~.
4. **Faux.** La fonction racine carrée est bien continue en ~0~ : $\lim\limits_{x\to 0^+}\sqrt{x}=0=\sqrt{0}$. Mais pour ~h>0~, son taux d'accroissement en ~0~ est

   $$\dfrac{\sqrt{0+h}-\sqrt{0}}{h}=\dfrac{\sqrt{h}}{h}=\dfrac{1}{\sqrt{h}}$$

   et $\lim\limits_{h\to 0^+}\dfrac{1}{\sqrt{h}}=+\infty$. Le taux d'accroissement n'a pas de limite finie : la fonction racine carrée n'est pas dérivable en ~0~.
