# Chantier `parcours-inscription`

## Reprendre ici

_Mis à jour le 2026-12-27, PR 5 mergée._

- **État** : tout est codé. PR 1 à 3 **déployées** (0.184.0) ; PR 4 (#4724, compte existant) et PR 5 (#4725, nom de la classe) mergées, migrations `20261227123721` et `20261227131312` en prod, code à déployer. Dernière PR ouverte : politique de confidentialité 1.11 (`fix/parcours-inscription-confidentialite`)
- **Prochaine action** : une fois cette PR mergée, clore : `status: clos`, journal déplacé dans `docs/archive/wip/` (le durable est déjà dans `docs/systeme/`)
- **En attente de David** : rien (`deploy:prod` quand il voudra)
- **Pièges en cours** : ajouter un élève à un groupe existant active le carnet de tout le groupe ; une classe au nom d'un identifiant (`JADE123`) n'est pas proposée ; retour arrière de la PR 2 : la migration ferme les inscriptions de la classe `e6fe9732-254c-4e3d-a949-3691b9885499` ; retour arrière du code de la PR 4 : annuler d'abord les passages ouverts ; écarts laissés hors lot : L280, E126
- **Worktree / branche** : `ubumaths-wt-parcours-inscription-confidentialite`, `fix/parcours-inscription-confidentialite`

## Demande de David (2026-12-27)

Mettre à plat tous les parcours d'inscription, les rendre fluides et simples. Ne pas mélanger les
élèves qu'il a **en classe** dans son travail et ceux qu'il suit **en cours particulier** (école
Akadada). Pour ces derniers, il lui faut l'adresse des parents, à tout âge, pour leur rendre des
comptes. L'âge compte aussi, mais après cette première distinction.

## Décisions de David

- **D1** : première distinction = en classe ou en cours particulier ; l'âge vient ensuite.
- **D2** : cours particulier = adresse d'un parent toujours demandée, quel que soit l'âge.
- **D3** (Q1, connexion) : un élève qui a une adresse personnelle se connecte **au choix** avec elle ou
  avec son identifiant (les 3 chiffres de l'identifiant se retiennent mal).
- **D4** (Q2, mot de passe oublié ; posée pour les 15 ans et plus) : le lien part à l'**élève** s'il a
  donné son adresse, sinon au parent.
- **D5** (Q3) : D4 vaut à **tout âge**, une seule règle. Pour un élève de moins de 15 ans, c'est le parent
  qui décide de donner ou non l'adresse de l'enfant. L'adresse est facultative et ne sert qu'une fois
  confirmée par un clic (proposé à David avec Q3, sans objection).
- **D6** (Q4) : l'adresse de l'élève est saisie par le **parent** à la création (champ facultatif), puis
  ajoutée ou corrigée par **David** depuis la fiche de l'élève. L'élève ne peut pas le faire lui-même.
- **D7** (Q5) : passage en cours particulier d'un élève qui a **déjà un compte** : bouton sur sa fiche
  (adresse du parent, niveau, nouvelle adresse de l'élève si besoin). Le passage **attend le clic du
  parent** ; d'ici là, rien ne change pour l'élève (école, classe). Il garde son compte et son travail.
- **D8** (Q7) : dans Akadada, **aucune inscription par code** de classe (toujours fermée, code non
  affiché) ; on n'y entre que par le parent. L'invitation propose « nouvelle classe » ou une classe
  existante, pour un petit groupe (amende la décision 5 de l'invitation).
- **D9** (Q6) : cours particulier = **la même case d'accord du parent à tout âge**, avec un texte qui
  convient à tous (« Je suis le parent ou le responsable légal de <prénom>. J'accepte qu'il ou elle
  utilise Chiphre pour ses cours particuliers. », à affiner). Aucune question d'âge, même en Seconde.
- **D10** (Q8) : en cours particulier, le **carnet de liaison est activé d'office** ; le parent reçoit
  son lien dès que le compte est créé ou validé. Le mot du prof après chaque séance n'est pas retenu
  dans ce chantier.
- **D11** (Q9) : élèves en classe, l'adresse du parent reste saisie par **David**, transmise par les
  parents eux-mêmes ; jamais par l'élève, qui pourrait mettre la sienne et se donner l'accord. La
  « PR 4 / décision 10 » du chantier `inscription-parent`, reportée, est donc **abandonnée**.

## Phase 0 : comportements (validés par David le 2026-12-27)

**S1. Élève en classe.** Lien ou QR code de la classe → l'élève s'inscrit avec son adresse. Le parent
qui choisit « J'inscris mon enfant » depuis ce lien garde la classe : plus de code à retaper.

**S2. Nouvel élève particulier.** L'admin saisit prénom, niveau, adresse du parent, et « nouvelle
classe » (par défaut) ou une classe d'Akadada. Le parent ouvre le lien (7 jours), choisit le mot de
passe, donne s'il veut l'adresse de l'élève, accepte les CGU et coche l'accord (même texte à tout
âge). Le compte et la classe sont créés, le carnet est actif ; un seul courriel final au parent :
identifiant et lien du carnet.

**S3. Élève qui a déjà un compte.** Sur sa fiche, « Passer en cours particulier » : adresse du parent,
niveau, classe, nouvelle adresse de l'élève si besoin. Le parent reçoit un lien et coche l'accord ;
**alors** seulement : école, classe, carnet, et anciennes classes archivées. Travail et mot de passe
conservés. En attendant, la fiche affiche « en attente du parent », avec Renvoyer et Annuler.

**S4. Adresse de l'élève.** Ajoutée ou changée par David sur la fiche ; un courriel de confirmation
part à la nouvelle adresse. Une fois confirmée : connexion possible avec elle (en plus de
l'identifiant s'il y en a un) et « mot de passe oublié » envoyé là. Avant : rien ne change.

**Limites**

- Akadada : inscriptions par code toujours fermées, code non affiché, y compris pour les classes déjà là.
- Adresse de l'élève identique à celle du parent : refusée (on la laisse vide).
- Frères et sœurs : même adresse de parent acceptée, un compte par enfant.
- Élève déjà dans Akadada sans classe : S3 marche aussi pour lui.
- Ancien compte Google : mot de passe provisoire donné par David (bouton existant).

**Erreurs**

- Adresse de l'élève déjà prise par un autre compte : David est prévenu sur la fiche ; sur la page du
  parent, le compte est créé sans elle, sans dire qu'elle est prise.
- Lien expiré, annulé ou déjà utilisé : « ce lien n'est plus valable », sans rien révéler.
- Échec au milieu : tout est défait, le lien reste valable. Courriel non parti : affiché, à renvoyer.

**Question d'accès (tranchée le 2026-12-27)** : l'adresse personnelle de l'élève et celle du parent sont lues par
David (prof et admin) seulement ; l'élève voit la sienne ; ni les autres élèves, ni le parent.

## Découpage proposé

- **PR 1** : S1 (lien de classe gardé côté parent).
- **PR 2** : S2 sans l'adresse de l'élève (texte, tous âges, choix de classe, carnet, codes fermés).
- **PR 3** : S4 (adresse de l'élève : confirmation, connexion, mot de passe oublié) et son champ dans S2.
- **PR 4** : S3 (compte existant).
- **PR 5** : S5 (nom de la classe neuve), ajoutée le 2026-12-27.

PR 2 à 4 : tests d'intégration, `code-reviewer` et `security-auditor`.

## PR 3 : choix techniques

- **Compte à identifiant** : l'adresse du compte reste fictive ; l'adresse confirmée vit dans la table
  `student_emails` et se traduit en adresse du compte à la connexion et au « mot de passe oublié ».
  Écarté : mettre la vraie adresse dans le compte, car l'identifiant se lit dans `profiles.email`
  partout (listes, courriels, choix d'un identifiant libre).
- **Compte à vraie adresse** : la nouvelle remplace l'ancienne (`auth.users`, `profiles.email`) au clic.
- La page du lien ne confirme rien à l'ouverture : il faut le bouton (antivirus de messagerie).
- « Retirer » l'adresse est possible sur la fiche (elle est facultative, D5).

### Revues (2026-12-27) : ce qui a changé

- `search_path` des deux fonctions fini par `pg_temp` (garde `test:definer-guard`).
- Compte ouvert **après coup** avec l'adresse confirmée d'un élève : confirmé, il l'emporte à la
  connexion ; non confirmé, il ne change rien.
- Limite de connexion comptée sur l'adresse **tapée** : un compteur commun reliait une adresse à un
  identifiant.
- Adresse prise, donnée par le parent : gardée sans lien (`pending_taken`), la fiche le dit.
- « Annuler » une demande garde l'adresse déjà confirmée.
- `profiles.email` compte comme « prise » ; profil en échec → l'ancienne adresse est remise.
- Contrôles refaits au clic (adresse d'un parent), et avant l'envoi du lien de mot de passe.
- Lien de mot de passe masqué dans la mesure d'audience (défaut antérieur).
- `pending_taken`, `email_sent_at`, `confirm_attempts` fermés aux comptes connectés : le parent, qui a le
  mot de passe de l'enfant, aurait appris qu'une adresse a déjà un compte.
- Laissé : si un compte ouvert après coup prend l'adresse d'un élève, sa fiche ne le dit pas.

### Adresse mal tapée (décision de David, 2026-12-27)

Sans garde-fou, un inconnu qui reçoit le courriel confirme, demande « mot de passe oublié » et entre
dans le compte.

- **Compte à identifiant** : la page de confirmation demande l'**identifiant**, que le courriel ne
  contient pas. **5 essais**, puis le lien ne marche plus et la fiche le dit, avec « Renvoyer ». La page
  dit où le retrouver : courriel reçu par le parent, sinon le prof.
- **Compte à vraie adresse** : un courriel prévient l'**ancienne adresse** une fois la nouvelle confirmée.

## PR 4 : choix techniques

- Une demande de passage est une invitation avec `transfer_student_id` : lien, renvoi, annulation,
  plafonds et purge existants resservent. Le passage est **une** fonction SQL : tout ou rien.
- Bouton réservé à l'**admin** (compte ou élévation), comme « Inviter un élève ».
- Classe neuve nommée « JADE L. », jamais l'identifiant : elle peut donc devenir un groupe.
- Le parent ne voit ni l'identifiant (adresse mal tapée) ni la nouvelle adresse de l'élève.
- L'accord ne redemande ni CGU ni mot de passe : le compte les a déjà.

### Revues (2026-12-27) : ce qui a changé

- Réponse perdue après l'accord : le serveur relit et finit (carnet, courriels).
- Refus à la demande : invitation ordinaire ouverte (second compte), deux adresses de parents déjà
  actives (pas de carnet), prénom qui n'en est pas un (l'élève peut le changer).
- Élève mis dans une classe d'Akadada entre-temps : il y reste. Adresse du parent devenue celle de
  l'élève : lien refusé. Adresse de l'élève corrigée depuis : jamais écrasée.
- Le niveau de la demande l'emporte sur celui du groupe (un trigger recopie celui de la classe).
- « Mot de passe oublié » : 10 demandes par jour pour tous les identifiants d'un même prénom ; sans
  cela, 1 000 essais suffisaient à l'inconnu qui tient une adresse mal tapée (défaut antérieur).
- Fiche des utilisateurs : l'école n'est envoyée que si elle a été changée.
- Laissé : un parent qui avait déjà donné son accord n'est pas prévenu quand l'accord d'un autre
  parent le remplace pour « mot de passe oublié » (aucun élève dans ce cas en prod).

## PR 5 (S5) : nom de la classe neuve

Validé par David le 2026-12-27 (« comment m'y retrouver avec beaucoup d'élèves du même prénom, en
collectant le moins possible ? ») :

- **Identifiant** : inchangé, automatique, pour se connecter seulement.
- **Nom de la classe** : champ prérempli « Jade 4e », modifiable, à l'invitation et au passage d'un
  élève qui a déjà un compte. Déjà pris → l'admin ajoute un repère (« Jade 4e mardi »).
- Les classes déjà créées gardent leur nom.

Choix techniques : nom vérifié à l'envoi (classes actives et invitations ouvertes), jamais au clic du
parent, qui n'est pas bloqué. Colonne `class_name` fermée aux comptes connectés : la liste de l'admin
se lit en service role après `requireAdmin`. Ménage des orphelins : la classe se retrouve par ce nom,
avec les mêmes gardes (seul élève, ou vide et née avec le compte), jamais le groupe choisi.

## Constats (code et prod lus le 2026-12-27)

1. L'invitation se dit réservée aux moins de 15 ans mais accepte tous les niveaux, et sert déjà pour
   des élèves de 1re et de Terminale. La case de consentement y est toujours exigée.
2. Rien pour faire passer en cours particulier un élève qui a **déjà un compte** : changer l'école,
   créer la classe et l'y mettre se fait à la main ; l'adresse du parent n'est demandée nulle part.
3. Aucun écran ne change l'adresse d'un compte. Elle est à deux endroits (`auth.users` et
   `profiles.email`), sans synchronisation.
4. On entre dans une classe d'Akadada avec un simple code de classe, donc sans adresse de parent.
5. Anciens comptes créés par Google : connexion Google coupée, il leur faut un mot de passe.
6. Aujourd'hui, le lien « mot de passe oublié » d'un compte à identifiant part toujours au parent, et
   l'adresse fictive du compte est sa seule adresse de connexion.
7. Le carnet de liaison suit déjà le travail pour les parents (sans les notes), mais s'active classe
   par classe.
