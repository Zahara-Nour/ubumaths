# Chantier `parcours-inscription`

## Reprendre ici

_Mis à jour le 2026-12-27 : conception en cours, rien n'est codé._

- **État** : phase 0, les décisions se prennent une par une avec David (ci-dessous) · **Prochaine action** : trancher Q9 (la dernière), puis écrire les comportements (nominal / limite / erreur) et les faire valider **avant de coder** · **En attente de David** : Q9 · **Pièges en cours** : ce chantier amende l'invitation de cours particulier (journal archivé `docs/archive/wip/invitation-cours-particulier-progress.md`, décisions 1, 5 et 6) · **Worktree / branche** : aucun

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

## Questions

- **Q9 (posée)** : élèves en classe : l'écran d'inscription doit-il mieux séparer élève et parent ?

⚠️ Question d'accès à poser avant tout SQL : qui pourra lire l'adresse personnelle de l'élève et celle
du parent ?
