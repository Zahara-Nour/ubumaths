# Chantier `limite-inscription-classe`

## Reprendre ici

_Mis à jour le 2026-12-12, après #3887._

- **État** : #3887 mergée (inscription 100 / h par IP), PAS déployée ; limites GoTrue relevées par David dans le tableau de bord · **Prochaine action** : proposée, non tranchée : message « Identifiants invalides » complété par « Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail » · **En attente de David** : `pnpm deploy:prod`, réponse sur le message · **Pièges en cours** : un essai de connexion avant le clic du lien compte comme un échec (3 de suite = adresse bloquée 15 min) · **Worktree / branche** : aucun

## Historique

- 2026-12-12 : vérification après la classe du 2026-12-11 (15 élèves). Prod en lecture seule : 13 comptes créés, tous confirmés ; le blocage venait de la connexion (5 / 15 min par IP, corrigé par #3871 et #3872, livrés en 0.147.0). Pour 35 élèves : inscription par IP 40 / h trop juste (chaque envoi validé compte, essais ratés compris) → 100 / h. Connexion : 100 / 15 min par IP, 3 échecs de suite par adresse, OAuth 100 / 15 min : suffisants. Journaux d'Auth : jusqu'à 22 requêtes POST en 5 min depuis une même IP de sortie Vercel avec 15 élèves ; à 35, la limite GoTrue « sign-ups and sign-ins » (30 / 5 min par IP par défaut) peut être atteinte → à relever dans le tableau de bord, comme la limite des courriels envoyés par heure.
- 2026-12-12 : #3887 mergée. David a relevé les limites Supabase Auth (connexions et inscriptions / 5 min par IP, courriels / h).
