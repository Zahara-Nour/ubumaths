# Chantier `limite-inscription-classe`

## Reprendre ici

_Mis à jour le 2026-12-12, avant la PR._

- **État** : limite d'inscription par IP portée de 40 à 100 / h (classe de 35 élèves) · **Prochaine action** : PR, CI, merge · **En attente de David** : réglages Supabase Auth du tableau de bord (courriels envoyés / h, connexions et inscriptions / 5 min par IP), `pnpm deploy:prod` · **Pièges en cours** : GoTrue voit les IP de sortie de Vercel, pas celle de l'établissement · **Worktree / branche** : `ubumaths-wt-limite-inscription-classe` / `fix/limite-inscription-classe`

## Historique

- 2026-12-12 : vérification après la classe du 2026-12-11 (15 élèves). Prod en lecture seule : 13 comptes créés, tous confirmés ; le blocage venait de la connexion (5 / 15 min par IP, corrigé par #3871 et #3872, livrés en 0.147.0). Pour 35 élèves : inscription par IP 40 / h trop juste (chaque envoi validé compte, essais ratés compris) → 100 / h. Connexion : 100 / 15 min par IP, 3 échecs de suite par adresse, OAuth 100 / 15 min : suffisants. Journaux d'Auth : jusqu'à 22 requêtes POST en 5 min depuis une même IP de sortie Vercel avec 15 élèves ; à 35, la limite GoTrue « sign-ups and sign-ins » (30 / 5 min par IP par défaut) peut être atteinte → à relever dans le tableau de bord, comme la limite des courriels envoyés par heure.
