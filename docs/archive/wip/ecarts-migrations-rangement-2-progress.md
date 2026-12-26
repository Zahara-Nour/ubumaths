# Lot d'écarts `migrations-rangement-2` (L234)

## Reprendre ici

- **État** : lot fini, #4438 mergée le 2026-12-22 ; L234 barré au registre. Rien à migrer.

## Vérification de l'écart (2026-12-22)

- Réel. Le rollback généré retire nœud et tags sans regarder `status` : un modèle publié depuis
  perdrait son rangement sous les yeux des élèves. Les tags ajoutés à un modèle déjà rangé ne
  vérifient pas non plus que son statut est celui du relevé.
- Règle déjà écrite (`couvrir-un-niveau.md` § 7) : un rollback « garde l'état laissé par la
  migration (nœud, niveaux, statut, tags) ». Le générateur ne la tenait pas pour le statut.
- Les niveaux ajoutés suivent la même garde : sinon le rollback laisserait le tag et retirerait
  le niveau, donc un point d'un niveau que le modèle n'a plus.
- Revue : le rollback verrouille aussi les modèles (`for update`) avant de lire leur statut, sinon
  une publication validée entre deux instructions le laisserait à moitié défait.
