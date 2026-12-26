Le papyrus Rhind est un texte égyptien d'environ 1550 av. J.-C., copié par le scribe Ahmès. Son problème 24 cherche une quantité qui, ajoutée à son septième, donne ~19~.

Le papyrus n'écrit pas d'équation. On essaie un nombre commode, puis on corrige le résultat : c'est la **méthode de la fausse position**.

1. La méthode du papyrus.
   a. On essaie ~7~. Calculer la somme de ~7~ et de son septième. Par quel nombre faut-il multiplier ce résultat pour obtenir ~19~ ?
   b. Multiplier l'essai ~7~ par ce même nombre. Vérifier que la quantité obtenue répond au problème.
   c. Le problème 26 cherche une quantité qui, ajoutée à son quart, donne ~15~. Le résoudre de la même façon, avec l'essai ~4~.
2. Avec une équation. On note ~x~ la quantité cherchée dans le problème 24, où ~x~ est un nombre réel.
   a. Traduire le problème par une équation.
   b. Résoudre cette équation et comparer avec la question 1) b).
3. Pourquoi cela marche. Les équations des deux problèmes peuvent s'écrire $ax=c$, avec ~a~ non nul.
   a. Donner les valeurs de ~a~ et de ~c~ pour le problème 24, puis pour le problème 26.
   b. On essaie un nombre ~t~ non nul. Quel résultat obtient-on ? Par quel nombre faut-il le multiplier pour obtenir ~c~ ?
   c. Montrer que la méthode donne toujours la solution de l'équation, quel que soit l'essai ~t~.
4. Où la méthode échoue.
   a. On applique la méthode à l'équation $x+\dfrac{x}{7}+3=19$, avec l'essai ~7~. Quel nombre obtient-on ? Est-ce la solution ? Résoudre l'équation.
   b. On cherche un nombre ~x>0~ tel que ~x^2=100~. Quel nombre la méthode donne-t-elle avec l'essai ~5~ ? Est-ce la solution ?
   c. Pourquoi la preuve de la question 3) ne s'applique-t-elle pas à ces deux équations ?
5. La méthode des deux essais. Elle résout les équations $ax+b=c$, avec ~a~ non nul. On fait deux essais différents $x_1$ et $x_2$. On note leurs écarts $E_1=ax_1+b-c$ et $E_2=ax_2+b-c$. La solution est alors :

   $$\dfrac{x_1E_2-x_2E_1}{E_2-E_1}$$

   a. On reprend l'équation $x+\dfrac{x}{7}+3=19$. Calculer les écarts des essais $x_1=7$ et $x_2=21$, puis appliquer la formule.
   b. On revient au cas général. Montrer que $E_2-E_1=a(x_2-x_1)$. Pourquoi ce nombre n'est-il pas nul ?
   c. Montrer que $x_1E_2-x_2E_1=(x_1-x_2)(b-c)$.
   d. En déduire que la formule donne bien la solution de l'équation $ax+b=c$.
6. On veut résoudre ~5x-8=2x+31~ avec deux essais. La fonction `ecart(x)` calcule la différence entre les deux membres. La fonction `double_essai(x1, x2)` doit renvoyer la solution.

   ```python
   def ecart(x):
       return 5 * x - 8 - (2 * x + 31)

   def double_essai(x1, x2):
       E1 = ecart(x1)
       E2 = ......
       return ......
   ```

   a. Développer et réduire l'écart. Expliquer pourquoi la méthode des deux essais s'applique.
   b. Compléter les pointillés.
   c. Calculer à la main ce que renvoie `double_essai(10, 20)`. Vérifier que c'est la solution.
   d. Que se passe-t-il si on exécute `double_essai(10, 10)` ?
