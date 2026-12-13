# Chantier `limite-connexion-reseau`

## Reprendre ici

_Chantier clos le 2026-12-13._

- **État** : clos. #3871 et #3872 livrées en 0.147.0 ; limites GoTrue relevées par David (chantier `limite-inscription-classe`) · **Reste hors chantier** : `.max()` absent sur le mot de passe de `loginFormSchema` (audit, non bloquant)

## Historique

- 2026-12-11 : en classe, le prof a reçu « Trop de tentatives de connexion », comme plusieurs élèves. Table `rate_limits` de prod (lecture seule) : seau `login:ip` du réseau de l'établissement à 5/5, plusieurs seaux `login:email` et `signup:email` à 3/3. Correctif : 100 par IP. Le seau par adresse reste la protection contre la devinette d'un mot de passe.
- 2026-12-11 : #3871 mergée. David valide la PR 2 (ne compter que les échecs par adresse).
- 2026-12-11 : #3872 mergée (seuls les échecs consécutifs comptent par adresse).
- 2026-12-13 : vérifié livré en prod, chantier clos, journal archivé.
