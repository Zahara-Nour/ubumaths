Cette énigme a été popularisée par Martin Gardner en 1959. On choisit au hasard une famille de deux enfants. On note F pour une fille et G pour un garçon, en commençant par l'aîné : FG signifie que l'aîné est une fille et le cadet un garçon.

**Le modèle.** On suppose que FF, FG, GF et GG sont équiprobables. C'est une hypothèse simple : en réalité, il naît un peu plus de garçons que de filles.

On considère les évènements :

- $D$ : « la famille a deux filles » ;
- $A$ : « l'aîné est une fille » ;
- $M$ : « la famille a au moins une fille ».

1. Calculer $P(D)$, $P_A(D)$ et $P_M(D)$. Retrouver les deux dernières en imaginant ~400~ familles, ~100~ de chaque type. Pourquoi sont-elles différentes ?
2. On sonne chez une famille choisie au hasard. L'un des deux enfants, choisi au hasard, ouvre la porte : c'est une fille. Quelle est la probabilité que la famille ait deux filles ? Pourquoi ce résultat n'est-il pas $P_M(D)$ ?
3. Écrire en Python une fonction `frequence(n)` qui simule ~n~ familles. Parmi celles qui ont au moins une fille, elle renvoie la fréquence de celles qui en ont deux. De quel nombre le résultat de `frequence(10000)` devrait-il être proche ?
