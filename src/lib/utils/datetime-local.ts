/**
 * Une date pour un champ `datetime-local` : l'heure du lieu, celle que le prof a tapée.
 * `toISOString().slice(0, 16)` donnerait l'heure UTC, que le champ relit comme une heure locale :
 * chaque enregistrement avancerait la date d'une ou deux heures (L241).
 */
export function toDatetimeLocal(value: string | Date): string {
	const date = new Date(value);
	const pad = (n: number): string => String(n).padStart(2, '0');
	return (
		`${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}` +
		`T${pad(date.getHours())}:${pad(date.getMinutes())}`
	);
}
