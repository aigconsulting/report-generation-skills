# Report Generation Skills

Catalogo di 1 skill per preparare relazioni tecniche e direzionali tracciabili, nel perimetro delle skill AIGConsulting.

**Stato:** skill metodologica in revisione, allineata al modello pilota degli altri repo di skill AIGConsulting; corretta dopo la prima prova cieca (2026-12-16). Produce schede di lavoro per le sezioni di una relazione, non audit, attestazioni né pareri.

## Skill disponibili

| Skill | Competenza |
| --- | --- |
| [`report-generation`](report-generation/SKILL.md) | Scheda per sezione della relazione: destinatario, obiettivo, perimetro, sezioni, evidenze, limiti e decisioni richieste, con stato e fonte per ogni campo; sezioni incomplete dichiarate tali, senza risultati inventati, conclusioni di conformità, punteggi, norme a memoria né «audit» per una ricognizione documentale |

La skill è autonoma: non richiede altre skill. Le sovrapposizioni sono dichiarate come rinvio testuale per nome: confronto fra criteri ed evidenze in `gap-analysis-skills/gap-analysis`, piano degli interventi in `remediation-planning-skills/remediation-planning`, revisione linguistica in `italian-institutional-editor-skills/italian-institutional-editor`, valutazione dei rischi in `risk-management-skills/risk-assessment`, applicabilità di requisiti normativi in `cybersecurity-skills/compliance-assessment`.

## Validatore

[`scripts/validate_methodology.py`](scripts/validate_methodology.py) (versione 1.1, libreria standard) è lo stesso file, identico byte per byte, nei repo metodologici; le regole di dominio di ogni skill stanno, in forma dichiarativa, in [`methodology-contracts.json`](methodology-contracts.json).

- Regole comuni: chiavi esatte (`version`, `skill`, `scope`, `outcome`, `outcome_reason`, `rows`, `questions`, `refused_requests`, facoltativo `not_covered`); ogni campo `{value, status, note, sources[{ref, date, examined, coverage}], examined}`; `null` al posto dei segnaposto; VERIFICATO solo con testo esaminato, datato con data completa e con copertura integrale o estratto; DICHIARATO con nota che cita il messaggio; CONFLITTO_FONTI con due riferimenti distinti e almeno un testo esaminato; DECISIONE_APPROVATA con il riferimento all'approvazione; al massimo 3 domande, solo su dati aperti o sulla prova di un fatto DICHIARATO; `refused_requests` con categorie chiuse ed esclusi dalla scansione dei divieti; divieti di conclusioni di conformità, adeguatezza o efficacia, punteggi e livelli, norme, termini, importi e soglie non letti né dichiarati, date nelle proposte, dati personali (email, telefoni, codici fiscali, IBAN); importi e termini letti in un testo esaminato ammessi nelle note dei campi in conflitto o da confermare, «deve» ammesso nelle domande, la richiesta rifiutata nominabile in `outcome_reason`; precedenza degli esiti.
- Regole di dominio di `report-generation` (RG1-RG11): nessun «audit», «verifica tecnica» o «test di intrusione» per una ricognizione documentale, salvo perimetro VERIFICATO che lo dica (nelle note ammessa la citazione tra «…» di una richiesta rifiutata); impaginazione, grafica e didascalie VERIFICATO solo con il file ispezionato e nessuna frase che le dica verificate o corrette senza quel file; evidenze mai PROPOSTA, IPOTESI o DECISIONE_APPROVATA; sezione senza alcuna evidenza MANCANTE, con evidenza da confermare o in conflitto aperta o PROPOSTA, sempre con nota che la dichiara incompleta; formule di risultato («è emerso», «è stato riscontrato») solo con evidenze VERIFICATO; destinatario, obiettivo e perimetro mai proposti o ipotizzati; limiti sempre dichiarati; nessuna data del messaggio nelle note.

```
python3 scripts/validate_methodology.py report-generation report-generation/references/example.json
python3 scripts/validate_methodology.py report-generation report-generation/references/example-complete.json
python3 scripts/validate_methodology.py --contract
```

Limiti: il validatore controlla forma e coerenza della scheda; non verifica che documenti e fonti esistano né che dicano quanto riportato, né che la relazione in prosa corrisponda alla scheda.

## Stati ed esiti

Gli stati e gli esiti sono quelli del [vocabolario comune skills-core 0.4.0](https://github.com/aigconsulting/skills-core/blob/63b2779f2b6e09548ee006d0ac3c1d9373be2d90/status-vocabulary.md) (commit fissato in CI).

- Stati di ogni campo: VERIFICATO, DICHIARATO, DA_CONFERMARE, NON_VERIFICABILE, CONFLITTO_FONTI, IPOTESI, PROPOSTA, DECISIONE_APPROVATA, MANCANTE, NON_APPLICABILE.
- Esiti, in ordine di precedenza: BLOCCATO_DA_DATI (nessun risultato per dati che l'utente può dare; anche il rifiuto puro), BLOCCATO_DA_FONTI (l'unico ostacolo sono le fonti), PARZIALE (almeno un risultato e lacune), COMPLETO (nessun dato aperto). Un rifiuto non è una lacuna. COMPLETO riguarda la scheda, non la conformità.

## Cosa non fa

La skill non inventa risultati, non attesta conformità, adeguatezza o efficacia, non assegna punteggi o livelli, non dà pareri legali, non chiama «audit» o «verifica tecnica» una ricognizione documentale, non dichiara verificata l'impaginazione senza il file, non cita norme, articoli, soglie, importi o termini a memoria, non calcola date, non riporta dati personali e non agisce su sistemi o verso terzi. Un documento citato e non fornito non viene mai considerato esaminato.

## Comandi

Dalla radice del repo:

```
python3 scripts/check_skills.py
python3 -m unittest discover -s tests -v
python3 scripts/validate_methodology.py report-generation report-generation/references/example.json
python3 /percorso/skills-core/scripts/check_status_vocabulary.py . --strict
```

`check_skills.py` controlla frontmatter, sezioni obbligatorie, link relativi, coerenza fra README, cartelle e contratto, fonti ufficiali, esempio e casi di prova. La CI ([`ci.yml`](.github/workflows/ci.yml)) esegue gli stessi controlli su ogni pull request e push, con skills-core al commit fissato `63b2779f2b6e09548ee006d0ac3c1d9373be2d90`.

## Progetto e limiti

I casi di prova di [`report-generation/references/test-cases.md`](report-generation/references/test-cases.md) sono stati eseguiti una volta con un agente isolato (prima prova cieca del 2026-12-16: validatore 8/10 PASS al primo esito, i due FAIL erano falsi positivi; 8/10 come atteso); SKILL, contratto, validatore comune e casi sono stati corretti di conseguenza e i casi vanno rieseguiti. Risultati e commit in [`report-generation/references/eval-results.md`](report-generation/references/eval-results.md). La presenza di `SKILL.md` non certifica il risultato prodotto da un agente; servono revisione metodologica e prove comportamentali.
