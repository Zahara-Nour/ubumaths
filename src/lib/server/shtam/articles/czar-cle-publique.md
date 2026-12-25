---
title: Le Czar laisse la porte ouverte
date: 2027-04-02
author: merdranpo
lede: Après l'affaire de la lettre décalée de trois rangs, le palais d'Hiver est passé à un chiffre « à clé publique ». La clé tenait en quatre chiffres. Elle a résisté onze minutes.
---

Le Czar Alexis a tiré les leçons de sa dernière mésaventure. Depuis que ses lettres, décalées de trois puis de quatre rangs, se lisent à Sandomir dans l'après-midi, le palais d'Hiver a adopté une méthode réputée inviolable : le chiffre « à clé publique ».

Le principe a de quoi surprendre. La clé qui sert à chiffrer n'est plus secrète : le Czar l'a fait graver en lettres d'or sur la grande porte du palais, où chacun peut la lire. « (n, e) = (2021, 5). » Une seconde clé, la clé privée, sert à déchiffrer ; elle dort dans un coffre dont seul le Czar connaît la combinaison. Selon le service de communication du palais, « montrer la serrure ne donne pas la clé ».

C'est un Galopin de Troyz'esme qui a mis fin à l'expérience. Pendant la récréation, il a recopié 2021 sur son cahier et l'a divisé par 2, par 3, par 5, puis par chacun des nombres premiers suivants. À 43, la division est tombée juste : 2021 = 43 × 47. « Après, c'est du calcul », a-t-il expliqué au signataire de ces lignes, avant de retourner jouer. Onze minutes plus tard, la dernière dépêche du Czar était lue au Cabinet Noir de Turingrad.

Le palais d'Hiver n'a pas commenté. Selon nos informations, le Czar exigerait désormais une clé « deux fois plus longue ». Ses conseillers proposent d'ajouter quatre chiffres ; les cryptographes du Royaume lui suggèrent poliment d'en ajouter six cents.

## Le vrai du faux

C'est le principe du **chiffrement RSA**, inventé en 1977 par trois chercheurs, et qui protège aujourd'hui une bonne partie des échanges sur Internet.

- On choisit deux nombres premiers $p$ et $q$, puis on publie leur produit $n = p \times q$ avec un nombre $e$ : c'est la **clé publique**. Pour déchiffrer, il faut la **clé privée** $d$, que l'on ne sait calculer qu'en connaissant $p$ et $q$.
- Tout repose sur une différence de difficulté : **multiplier** deux nombres premiers est facile, mais **retrouver** ces deux nombres à partir de leur produit devient extrêmement long quand ils sont grands.
- **La clé du Czar était bien trop petite.** Pour factoriser 2021, il suffit d'essayer les nombres premiers jusqu'à $\sqrt{2021} \approx 44{,}96$. Le Galopin a trouvé le diviseur 43 à la quatorzième division.
- Les vraies clés RSA utilisent un $n$ d'environ **617 chiffres**. Le record de factorisation d'un nombre de ce type est de **250 chiffres** : il a été atteint en 2020, au prix de l'équivalent de **2 700 années** de calcul d'un seul processeur.
- Une clé « deux fois plus longue », à 8 chiffres, ne changerait rien : un ordinateur la factorise en une fraction de seconde. La sécurité vient de la **taille** des nombres, pas du secret de la méthode.
