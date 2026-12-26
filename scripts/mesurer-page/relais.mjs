/**
 * Relais HTTP/2 + brotli devant `vite preview`, pour mesurer un build local comme en prod
 * (en HTTP/1.1 sans compression, 6 connexions et des fichiers bruts faussent tout).
 *
 *   node scripts/mesurer-page/relais.mjs <port du serveur> <port du relais> <clé.pem> <certificat.pem>
 *
 * Certificat de test : openssl req -x509 -newkey rsa:2048 -nodes -days 2 -subj /CN=localhost
 *   -keyout cle.pem -out certificat.pem
 */
import { readFileSync } from 'node:fs';
import { request } from 'node:http';
import { createSecureServer } from 'node:http2';
import { brotliCompressSync, constants } from 'node:zlib';

const [cible, port, cle, certificat] = process.argv.slice(2);
if (!certificat) {
	console.error('Usage : relais.mjs <port du serveur> <port du relais> <clé.pem> <certificat.pem>');
	process.exit(1);
}

const TEXTE = /javascript|css|html|json|svg/;
const INTERDITS_EN_HTTP2 = ['connection', 'keep-alive', 'transfer-encoding', 'content-length'];
/** Fichiers déjà compressés : le temps de brotli ne doit compter qu'une fois */
const compresses = new Map();

function brotli(chemin, corps) {
	const garde = chemin.startsWith('/_app/immutable/');
	if (garde && compresses.has(chemin)) return compresses.get(chemin);
	const rendu = brotliCompressSync(corps, { params: { [constants.BROTLI_PARAM_QUALITY]: 5 } });
	if (garde) compresses.set(chemin, rendu);
	return rendu;
}

createSecureServer({ key: readFileSync(cle), cert: readFileSync(certificat) }, (req, res) => {
	const entetes = Object.fromEntries(
		Object.entries(req.headers).filter(([nom]) => !nom.startsWith(':'))
	);
	const amont = request(
		{
			host: 'localhost',
			port: cible,
			path: req.url,
			method: req.method,
			headers: { ...entetes, host: `localhost:${cible}`, 'accept-encoding': 'identity' }
		},
		(reponse) => {
			const morceaux = [];
			reponse.on('data', (m) => morceaux.push(m));
			reponse.on('end', () => {
				let corps = Buffer.concat(morceaux);
				const sortie = { ...reponse.headers };
				for (const nom of INTERDITS_EN_HTTP2) delete sortie[nom];
				if (corps.length > 0 && TEXTE.test(sortie['content-type'] ?? '')) {
					corps = brotli(req.url, corps);
					sortie['content-encoding'] = 'br';
				}
				res.writeHead(reponse.statusCode, sortie);
				res.end(corps);
			});
		}
	);
	amont.on('error', () => {
		res.writeHead(502);
		res.end();
	});
	req.pipe(amont);
}).listen(Number(port), () => console.log(`relais https://localhost:${port} → ${cible}`));
