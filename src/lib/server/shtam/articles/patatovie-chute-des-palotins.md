---
title: La Garde joue les dominos
date: 2027-01-21
author: giron
lede: Un Palotin a trébuché, toute la Garde est tombée. Le Capitaine Bordure veut savoir qui a fait tomber qui, en interrogeant un Palotin à la fois.
---

Le Capitaine Bordure voulait une parade digne de ce nom. Pour la fête du Royaume, il a aligné tous les Palotins de la Garde sur une seule file, au garde-à-vous, si serrés qu'on n'aurait pas glissé une feuille entre deux d'entre eux. La file traversait toute la place de Cracovenn.

Merdranpo fermait la marche. Au premier pas, il s'est pris les pieds dans ses propres pieds, comme à son habitude, et il est tombé en avant, sur le Palotin de devant. Qui est tombé sur le suivant. Qui est tombé sur le suivant. Une minute plus tard, la Garde entière était à plat ventre, du dernier rang jusqu'au premier.

Le Capitaine a ouvert une enquête sur-le-champ. Il a interrogé le Palotin de tête : « Celui de derrière m'est tombé dessus. » Puis le deuxième : « Celui de derrière m'est tombé dessus. » Puis le troisième, qui a donné la même réponse, mot pour mot. « Ils se sont donné le mot », a grondé le Capitaine, qui a continué.

Le Docteur Faustroll, venu en voisin, a tenté de lui épargner la peine. « Deux faits suffisent, Capitaine. Merdranpo est tombé. Et tout Palotin qui tombe fait tomber celui de devant. Vous savez donc déjà que toute la Garde est tombée, et pourquoi. » Le Capitaine est tombé des nues. Puis il a remercié le Docteur, et il est passé au Palotin suivant. Il en est au quatorzième.

Merdranpo, lui, a été décoré par Père Ubu : c'est le seul Palotin de la Garde à être tombé de sa propre initiative.

## Le vrai du faux

C'est l'image du **raisonnement par récurrence**, qu'on compare souvent à un **effet domino**. Pour démontrer qu'une propriété est vraie pour **tous** les entiers ~n~ à partir de 1, il suffit de deux étapes :

- **Initialisation** : la propriété est vraie pour le premier entier (Merdranpo tombe).
- **Hérédité** : si elle est vraie pour un entier ~n~, alors elle est vraie pour ~n+1~ (tout Palotin qui tombe fait tomber celui de devant).
- Ces deux étapes suffisent : la propriété est alors vraie pour **tous** les entiers, sans qu'on ait besoin de les vérifier un par un. C'est exactement ce que le Capitaine n'a pas compris.
- **Un exemple** : on démontre ainsi que $1 + 2 + \ldots + n = \frac{n(n+1)}{2}$ pour tout entier ~n~. Pour ~n = 100~ : $1 + 2 + \ldots + 100 = \frac{100 \times 101}{2} = 5\,050$.
- **Les deux étapes sont indispensables** : si Merdranpo n'avait pas trébuché, toute la Garde serait restée debout, même si chaque Palotin fait tomber celui de devant quand il tombe.
