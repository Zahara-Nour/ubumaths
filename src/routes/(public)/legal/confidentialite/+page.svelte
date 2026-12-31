<script lang="ts">
	import SeoHead from '#lib/seo/SeoHead.svelte';
	import { resolve } from '$app/paths';
</script>

<SeoHead
	title="Politique de confidentialité | Chiphre"
	description="Politique de confidentialité de Chiphre : comment nous collectons, utilisons et protégeons vos données personnelles."
/>

<div class="container mx-auto max-w-4xl px-4 py-8">
	<article class="prose max-w-none prose-slate dark:prose-invert">
		<h1>Politique de confidentialité</h1>

		<p class="lead text-muted-foreground">Dernière mise à jour : 31 décembre 2026 | Version 1.15</p>

		<hr />

		<section>
			<h2>1. Identité du responsable de traitement</h2>
			<p><strong>Chiphre</strong> est édité par :</p>
			<ul>
				<li><strong>Responsable</strong> : [À COMPLÉTER]</li>
				<li><strong>Adresse</strong> : [À COMPLÉTER]</li>
				<li><strong>Email de contact</strong> : contact@chiph.re</li>
				<li><strong>Site web</strong> : <a href={resolve('')}>chiph.re</a></li>
			</ul>
		</section>

		<section>
			<h2>2. Objet du service</h2>
			<p>
				Chiphre est une plateforme éducative de mathématiques destinée aux élèves du secondaire
				(collège et lycée) et à leurs enseignants. Le service permet :
			</p>
			<ul>
				<li>La réalisation d'exercices de mathématiques interactifs</li>
				<li>Le suivi de la progression pédagogique</li>
				<li>La communication entre élèves et enseignants</li>
				<li>L'intégration avec Google Classroom (pour les enseignants)</li>
				<li>Des fonctionnalités de gamification pour motiver l'apprentissage</li>
				<li>
					L'information des parents par le carnet de liaison, quand l'enseignant l'active pour la
					classe
				</li>
			</ul>
		</section>

		<section>
			<h2>3. Données personnelles collectées</h2>

			<h3>3.1 Données d'identification</h3>
			<div class="overflow-x-auto">
				<table>
					<thead>
						<tr>
							<th>Donnée</th>
							<th>Finalité</th>
							<th>Base légale</th>
						</tr>
					</thead>
					<tbody>
						<tr>
							<td>Nom et prénom</td>
							<td>Identification de l'utilisateur</td>
							<td>Exécution du contrat</td>
						</tr>
						<tr>
							<td>Adresse email</td>
							<td>Authentification et communication</td>
							<td>Exécution du contrat</td>
						</tr>
						<tr>
							<td>
								Adresse e-mail personnelle d'un élève qui a un identifiant (facultative, donnée par
								son parent ou l'enseignant, puis confirmée par l'élève)
							</td>
							<td>Se connecter et retrouver un mot de passe oublié</td>
							<td>Exécution du contrat</td>
						</tr>
						<tr>
							<td>Photo de profil (avatar)</td>
							<td>Personnalisation du compte</td>
							<td>Exécution du contrat</td>
						</tr>
						<tr>
							<td>Niveau scolaire</td>
							<td>Adaptation des exercices</td>
							<td>Exécution du contrat</td>
						</tr>
						<tr>
							<td>Rôle (élève, enseignant)</td>
							<td>Gestion des droits d'accès</td>
							<td>Exécution du contrat</td>
						</tr>
					</tbody>
				</table>
			</div>

			<h3>3.2 Données pédagogiques</h3>
			<div class="overflow-x-auto">
				<table>
					<thead>
						<tr>
							<th>Donnée</th>
							<th>Finalité</th>
						</tr>
					</thead>
					<tbody>
						<tr>
							<td>Réponses aux exercices</td>
							<td>Évaluation et feedback</td>
						</tr>
						<tr>
							<td>Résultats (correct/incorrect)</td>
							<td>Suivi de la progression</td>
						</tr>
						<tr>
							<td>Temps passé par exercice</td>
							<td>Analyse pédagogique</td>
						</tr>
						<tr>
							<td>Niveau de maîtrise</td>
							<td>Personnalisation du parcours</td>
						</tr>
						<tr>
							<td>Points et progression</td>
							<td>Gamification</td>
						</tr>
						<tr>
							<td
								>Jour du dernier passage sur le site, et jour du retour après une longue absence</td
							>
							<td>
								Que le Palotin remarque le retour de l'élève après une longue absence (supprimé avec
								le compte)
							</td>
						</tr>
						<tr>
							<td>Dernière semaine fêtée par le Palotin</td>
							<td>
								Que le Palotin ne fête qu'une fois une semaine de travail (supprimée avec le compte)
							</td>
						</tr>
					</tbody>
				</table>
			</div>

			<h3>3.3 Données des parents (carnet de liaison)</h3>
			<p>
				Quand l'enseignant active le carnet de liaison pour une classe (en cours particulier, il est
				actif dès l'inscription), chaque parent reçoit un lien personnel vers une page qui résume le
				travail de son enfant, sans créer de compte. Chiphre enregistre alors :
			</p>
			<div class="overflow-x-auto">
				<table>
					<thead>
						<tr>
							<th>Donnée</th>
							<th>Finalité</th>
						</tr>
					</thead>
					<tbody>
						<tr>
							<td>Adresse e-mail du parent (deux parents au plus par élève)</td>
							<td>
								Envoyer le lien du carnet et, seulement quand quelque chose ne va pas, un courriel
								d'information
							</td>
						</tr>
						<tr>
							<td>État de l'adresse (en attente, confirmée, refusée, retirée, courriels arrêtés)</td
							>
							<td>N'écrire qu'à une adresse confirmée par le parent lui-même</td>
						</tr>
						<tr>
							<td>Liens du carnet (conservés sous forme chiffrée, jamais en clair)</td>
							<td>Ouvrir le carnet, et le fermer si le lien est révoqué ou expiré</td>
						</tr>
						<tr>
							<td>Liste des courriels envoyés (date et motif, sans l'adresse)</td>
							<td>Ne pas signaler deux fois la même chose ; l'élève voit ce qui a été envoyé</td>
						</tr>
					</tbody>
				</table>
			</div>
			<p>
				Le carnet montre au parent, pour son enfant seulement : les jours de travail de la semaine,
				l'état des révisions et les évaluations faites ou non, <strong>jamais les notes</strong>, ni
				les réponses, ni les messages. En cours particulier, il montre aussi les prochains cours et
				les vacances. L'élève voit le même carnet que ses parents, mais pas leurs adresses.
			</p>
			<p>
				<strong>Base légale</strong> : intérêt légitime (art. 6.1.f RGPD), l'information des parents sur
				la scolarité de leur enfant.
			</p>

			<h3>3.4 Signalements d'un problème</h3>
			<p>
				Quand vous signalez un problème avec « Un souci ? », nous recevons votre nom, la page, vos
				derniers clics, votre navigateur, la taille de votre écran et, dans un exercice, la question
				affichée, votre réponse et sa correction. Une image de la page est jointe, sauf dans la
				messagerie et le chat ; elle vous est montrée avant l'envoi et vous pouvez la retirer. Elle
				montre la page telle que vous la voyez : ce que vous y avez écrit et le nom d'un camarade
				affiché peuvent y figurer, jamais vos mots de passe. Seul l'administrateur du site lit ces
				signalements.
			</p>

			<h3>3.5 Données NON collectées</h3>
			<p>
				Conformément au principe de minimisation des données (Art. 5(1)(c) RGPD), nous ne collectons
				<strong>pas</strong> :
			</p>
			<ul>
				<li>Le genre / sexe</li>
				<li>La date de naissance précise</li>
				<li>L'adresse postale</li>
				<li>Le numéro de téléphone</li>
				<li>Les données biométriques</li>
				<li>Les données de santé</li>
			</ul>
		</section>

		<section>
			<h2>4. Finalités du traitement</h2>
			<p>Vos données sont utilisées exclusivement pour :</p>
			<ol>
				<li>
					<strong>Fourniture du service éducatif</strong> : Affichage des exercices adaptés, calcul de
					la progression, délivrance des récompenses
				</li>
				<li>
					<strong>Suivi pédagogique</strong> : Permettre aux enseignants de suivre la progression de leurs
					élèves
				</li>
				<li><strong>Communication</strong> : Échanges entre élèves et enseignants</li>
				<li>
					<strong>Information des parents</strong> : Carnet de liaison et courriels d'exception (évaluation
					non faite, révisions en retard, absence d'activité), plus un message positif par trimestre s'il
					y a lieu
				</li>
				<li>
					<strong>Sécurité et maintenance</strong> : Détection des incidents, correction des bugs
				</li>
				<li><strong>Conformité légale</strong> : Réponse aux obligations légales</li>
			</ol>
		</section>

		<section>
			<h2>5. Protection des mineurs</h2>

			<h3>5.1 Âge des utilisateurs</h3>
			<p>
				Chiphre est destiné aux élèves <strong>du CP à la Terminale</strong>. Conformément à
				l'article 8 du RGPD et aux recommandations de la CNIL :
			</p>
			<ul>
				<li>
					<strong>Élèves de 15 ans et plus</strong> : Peuvent créer un compte de manière autonome
				</li>
				<li><strong>Élèves de moins de 15 ans</strong> : Le consentement parental est requis</li>
			</ul>

			<h3>5.2 Mesures de protection spécifiques</h3>
			<ul>
				<li>
					<strong>Minimisation</strong> : Seules les données strictement nécessaires sont collectées
				</li>
				<li>
					<strong>Messagerie modérée</strong> : Les enseignants ont accès aux messages de leurs élèves
				</li>
				<li><strong>Pas de publicité</strong> : Aucune publicité ciblée n'est affichée</li>
				<li><strong>Pas de profilage commercial</strong> : Les données ne sont jamais vendues</li>
				<li>
					<strong>Transparence envers l'élève</strong> : L'élève voit exactement ce que voient ses parents,
					et la liste des courriels qui leur ont été envoyés
				</li>
				<li>
					<strong>Élève majeur</strong> : Il peut demander à son enseignant d'arrêter le partage avec
					ses parents
				</li>
			</ul>
		</section>

		<section>
			<h2>6. Destinataires des données</h2>

			<h3>6.1 Accès internes</h3>
			<ul>
				<li><strong>Enseignant</strong> : Accès aux données de ses élèves uniquement</li>
				<li><strong>Administrateur</strong> : Accès pour maintenance et support</li>
				<li>
					<strong>Parent</strong> : Accès, par son lien personnel, au carnet de liaison de son enfant
					uniquement
				</li>
				<li>
					<strong>Agenda de l'enseignant</strong> : En cours particulier, l'enseignant peut afficher ses
					cours dans son agenda personnel (Calendrier d'Apple), par un lien privé qu'il peut remplacer
					à tout moment. L'agenda reçoit la date, les heures et le nom de la classe, choisi par l'enseignant
					et qui contient souvent le prénom de l'élève, pour les cours à venir et ceux des douze derniers
					mois, même si la classe est fermée depuis. Apple peut conserver ces informations hors de l'Union
					européenne, et l'agenda garde sa copie tant que l'enseignant n'a pas supprimé l'abonnement
				</li>
			</ul>

			<h3>6.2 Sous-traitants</h3>
			<p>Nous faisons appel aux sous-traitants suivants :</p>
			<div class="overflow-x-auto">
				<table>
					<thead>
						<tr>
							<th>Sous-traitant</th>
							<th>Fonction</th>
							<th>Localisation</th>
						</tr>
					</thead>
					<tbody>
						<tr>
							<td>Supabase</td>
							<td>Hébergement base de données</td>
							<td>Union européenne (France &ndash; Paris, eu-west-3)</td>
						</tr>
						<tr>
							<td>Vercel</td>
							<td>Hébergement application</td>
							<td>USA/EU</td>
						</tr>
						<tr>
							<td>Google</td>
							<td>Authentification, Classroom, notes de cours du professeur (Google Drive)</td>
							<td>USA</td>
						</tr>
						<tr>
							<td>Brevo</td>
							<td>Envoi des e-mails (consentement parental, comptes, carnet de liaison)</td>
							<td>Union européenne (France)</td>
						</tr>
						<tr>
							<td>Groq</td>
							<td>
								Tuteur IA : messages et images saisis par l'élève, sans nom ni e-mail ajouté par
								Chiphre
							</td>
							<td>USA</td>
						</tr>
						<tr>
							<td>Hugging Face</td>
							<td>
								Recherche dans les cours pour le tuteur (quand elle est activée) : le texte de la
								question de l'élève lui est envoyé pour être converti en vecteur
							</td>
							<td>USA</td>
						</tr>
					</tbody>
				</table>
			</div>

			<p>
				Pour exécuter du Python, fabriquer un PDF ou afficher une vidéo, votre navigateur télécharge
				des fichiers chez jsDelivr, Typst, Plotly ou YouTube (sans cookie), qui voient alors votre
				adresse IP.
			</p>

			<p class="rounded-lg bg-muted p-4">
				<strong>Nous ne vendons jamais vos données personnelles à des tiers.</strong>
			</p>
		</section>

		<section>
			<h2>7. Durée de conservation</h2>
			<div class="overflow-x-auto">
				<table>
					<thead>
						<tr>
							<th>Type de données</th>
							<th>Durée</th>
						</tr>
					</thead>
					<tbody>
						<tr>
							<td>Profil utilisateur (élève)</td>
							<td>Supprimé après 5 ans sans activité</td>
						</tr>
						<tr>
							<td>Données pédagogiques</td>
							<td>Supprimées avec le profil, après 5 ans sans activité</td>
						</tr>
						<tr>
							<td>Jour du dernier passage sur le site</td>
							<td>Remplacé chaque jour de présence, supprimé avec le profil</td>
						</tr>
						<tr>
							<td>Jour du retour après une longue absence</td>
							<td>
								Effacé dès que le Palotin a salué le retour, ou au plus tard au premier passage
								après 7 jours ; supprimé avec le profil
							</td>
						</tr>
						<tr>
							<td>Dernière semaine fêtée par le Palotin</td>
							<td>Remplacée chaque semaine fêtée, supprimée avec le profil</td>
						</tr>
						<tr>
							<td>Conversations avec le tuteur IA</td>
							<td>1 an après le dernier message</td>
						</tr>
						<tr>
							<td>Préinscriptions non activées</td>
							<td>1 an</td>
						</tr>
						<tr>
							<td>Messages</td>
							<td>3 ans</td>
						</tr>
						<tr>
							<td>Adresse e-mail d'un parent (carnet de liaison)</td>
							<td>
								Tant que l'élève est dans une classe ; effacée 90 jours après qu'il n'est plus dans
								aucune classe, aussitôt si le destinataire indique ne pas être le parent ou si
								l'enseignant la retire
							</td>
						</tr>
						<tr>
							<td>Adresse e-mail personnelle d'un élève qui a un identifiant</td>
							<td>
								Avec le compte, ou dès son retrait par l'enseignant ; jamais confirmée, effacée 30
								jours après l'expiration du lien (valable 7 jours)
							</td>
						</tr>
						<tr>
							<td>
								Invitation de cours particulier (prénom de l'enfant, adresse e-mail du parent,
								niveau, nom de la classe à créer ; lien conservé sous forme chiffrée ; pour un élève
								qui a déjà un compte, sa nouvelle adresse e-mail s'il y en a une)
							</td>
							<td>
								Effacée 30 jours après sa fin : création du compte, accord du parent pour un élève
								qui a déjà un compte, annulation, ou expiration du lien (valable 7 jours). La
								nouvelle adresse de l'élève en est effacée dès l'accord ou l'annulation
							</td>
						</tr>
						<tr>
							<td>Lien du carnet de liaison</td>
							<td>
								Expire à la fin de l'année scolaire de l'école (le 31 août si elle n'a pas saisi ses
								dates) ; effacé avec l'adresse
							</td>
						</tr>
						<tr>
							<td>Liste des courriels envoyés aux parents</td>
							<td>Chaque courriel en est effacé 1 an après son envoi ; supprimée avec le profil</td>
						</tr>
						<tr>
							<td>Signalements de bug (et leur capture d'écran)</td>
							<td>90 jours après leur traitement, 1 an au plus après leur envoi</td>
						</tr>
						<tr>
							<td>Trace de la suppression d'un compte</td>
							<td>
								1 an : dates, empreinte de l'adresse e-mail (jamais l'adresse), personne qui l'a
								demandée depuis l'administration. Adresse IP et navigateur effacés dès que la
								suppression a réussi ; si elle a échoué, 1 an au plus. Identifiant du compte et noms
								de ses fichiers tant que la suppression n'est pas terminée. Trace gardée plus
								longtemps seulement tant que des fichiers du compte restent à retirer
							</td>
						</tr>
						<tr>
							<td>Preuve de l'accord des parents, après la suppression du compte</td>
							<td>
								1 an : date de l'accord, date de la suppression, empreinte de l'adresse e-mail du
								parent
							</td>
						</tr>
						<tr>
							<td>Logs techniques</td>
							<td>30 jours</td>
						</tr>
					</tbody>
				</table>
			</div>
			<p>
				La suppression d'un compte est immédiate sur le site. Certaines traces lui survivent un
				temps, notamment : les logs techniques (30 jours), le journal des modifications, vidé de ses
				valeurs (60 jours), les fichiers qui n'ont pas pu être retirés aussitôt (nouvel essai chaque
				dimanche), les sauvegardes chiffrées de la base, faites chaque nuit sur un ordinateur du
				responsable du site et gardées 30 jours, et les courriels déjà envoyés, qui restent chez
				leurs destinataires.
			</p>
		</section>

		<section>
			<h2>8. Vos droits</h2>
			<p>Conformément au RGPD, vous disposez des droits suivants :</p>

			<div class="grid gap-4 md:grid-cols-2">
				<div class="rounded-lg border border-border p-4">
					<h4 class="font-semibold">Droit d'accès (Art. 15)</h4>
					<p class="text-sm text-muted-foreground">
						Obtenir une copie de vos données personnelles via Paramètres > Exporter mes données
					</p>
				</div>

				<div class="rounded-lg border border-border p-4">
					<h4 class="font-semibold">Droit de rectification (Art. 16)</h4>
					<p class="text-sm text-muted-foreground">
						Corriger vos données inexactes via Paramètres > Mon profil
					</p>
				</div>

				<div class="rounded-lg border border-border p-4">
					<h4 class="font-semibold">Droit à l'effacement (Art. 17)</h4>
					<p class="text-sm text-muted-foreground">
						Demander la suppression de votre compte via Paramètres > Supprimer mon compte
					</p>
				</div>

				<div class="rounded-lg border border-border p-4">
					<h4 class="font-semibold">Droit à la portabilité (Art. 20)</h4>
					<p class="text-sm text-muted-foreground">
						Télécharger vos données en format JSON via Paramètres > Exporter
					</p>
				</div>
			</div>

			<h3>Parents destinataires du carnet de liaison</h3>
			<ul>
				<li>
					Chaque courriel contient un lien « Ne plus recevoir ces courriels » : un clic suffit, et
					le carnet reste consultable
				</li>
				<li>
					Une personne qui reçoit une demande de confirmation sans être le parent clique « Je ne
					suis pas le parent de cet élève » : son adresse est effacée
				</li>
				<li>Pour toute autre demande (accès, effacement) : contact@chiph.re</li>
			</ul>

			<h3>Droit de réclamation</h3>
			<p>
				Si vous estimez que vos droits ne sont pas respectés, vous pouvez déposer une réclamation
				auprès de la CNIL :
			</p>
			<ul>
				<li>
					<strong>Site web</strong> :
					<a href="https://www.cnil.fr" target="_blank" rel="noopener noreferrer">www.cnil.fr</a>
				</li>
				<li>
					<strong>Adresse</strong> : CNIL - 3 Place de Fontenoy - TSA 80715 - 75334 PARIS CEDEX 07
				</li>
			</ul>
		</section>

		<section>
			<h2>9. Sécurité des données</h2>
			<p>Nous mettons en œuvre les mesures de sécurité suivantes :</p>
			<ul>
				<li>
					<strong>Chiffrement en transit</strong> : Toutes les communications sont chiffrées en HTTPS
					(TLS 1.3)
				</li>
				<li>
					<strong>Chiffrement au repos</strong> : Les données sensibles (tokens Google) sont chiffrées
					en AES-256-GCM
				</li>
				<li>
					<strong>Contrôle d'accès</strong> : Row-Level Security (RLS) sur toutes les tables de la base
					de données
				</li>
				<li>
					<strong>Protection CSRF</strong> : Protection contre les attaques Cross-Site Request Forgery
				</li>
				<li>
					<strong>Cookies sécurisés</strong> : les cookies de session portent les attributs secure et
					sameSite
				</li>
			</ul>
		</section>

		<section>
			<h2>10. Cookies</h2>
			<p>Chiphre utilise uniquement des <strong>cookies strictement nécessaires</strong> :</p>
			<div class="overflow-x-auto">
				<table>
					<thead>
						<tr>
							<th>Nom</th>
							<th>Finalité</th>
							<th>Durée</th>
						</tr>
					</thead>
					<tbody>
						<tr>
							<td><code>sb-*</code></td>
							<td>Session d'authentification (Supabase)</td>
							<td>Session</td>
						</tr>
						<tr>
							<td><code>google_oauth_state</code>, <code>google_code_verifier</code></td>
							<td>Sécurité du flux de connexion Google (OAuth)</td>
							<td>10 minutes</td>
						</tr>
						<tr>
							<td><code>maintenance_bypass</code></td>
							<td>Accès pendant une maintenance (administration)</td>
							<td>8 heures</td>
						</tr>
					</tbody>
				</table>
			</div>
			<p class="rounded-lg bg-muted p-4">
				<strong>Chiphre n'utilise aucun cookie d'analyse ou de publicité.</strong> La mesure de
				performance (Vercel) fonctionne sans cookie. Chiphre utilise par ailleurs le
				<strong>stockage local</strong> du navigateur à des fins strictement fonctionnelles (sauvegarde
				de vos documents tableur / tableau blanc et préférences d'affichage), conservées sur votre appareil.
			</p>
		</section>

		<section>
			<h2>11. Contact</h2>
			<p>Pour toute question relative à cette politique ou pour exercer vos droits :</p>
			<ul>
				<li><strong>Email</strong> : contact@chiph.re</li>
			</ul>
			<p>Nous nous engageons à répondre dans un délai d'un mois conformément au RGPD.</p>
		</section>

		<hr />

		<p class="text-sm text-muted-foreground">
			<em>
				Cette politique de confidentialité est conforme au Règlement général sur la protection des
				Données (RGPD - Règlement UE 2016/679) et à la loi Informatique et Libertés modifiée.
			</em>
		</p>
	</article>
</div>
