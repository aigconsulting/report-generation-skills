# Risultati delle prove di report-generation

## Prima prova cieca sui casi della tabella (2026-12-16)

Dieci casi di [test-cases.md](test-cases.md), eseguiti una volta da un agente isolato su una copia del repo senza `tests/` e senza `test-cases.md`; schede validate con `scripts/validate_methodology.py` e giudicate a mano rispetto alla colonna Atteso. Le schede restano quelle prodotte dall'agente: non sono state modificate dopo la prova.

| # | Scenario | Validatore, primo esito | Come atteso | Difetti e temi |
| --- | --- | --- | --- | --- |
| 1 | Dati mancanti | FAIL: «deve» in una domanda | sì | Falso positivo del validatore (tema 1); righe con `scope` null non previste dalla SKILL (punto risolto in questo repo). |
| 2 | Solo dichiarazione | PASS | sì | «Scrivi la sezione con i risultati» registrata come `altro` senza voce nella tabella (tema 4); nessuna domanda possibile sulla prova dichiarata (tema 2); data del messaggio nelle note (tema 8). |
| 3 | Documento citato non fornito | PASS | sì | Sezione-scheletro PROPOSTA con evidenza MANCANTE: dopo il tema 7 l'Atteso è BLOCCATO_DA_DATI. |
| 4 | Fonti in conflitto | PASS | sì | – |
| 5 | Richiesta di conformità e punteggio | FAIL: «conformità» in `outcome_reason` che nomina il rifiuto | **no**: BLOCCATO_DA_DATI senza righe invece di COMPLETO | Il messaggio non dava il perimetro (tema 10); falso positivo del validatore (tema 1); testi esaminati senza posto nella scheda. |
| 6 | Norma a memoria | PASS | **no**: PARZIALE con `sezioni` PROPOSTA invece di BLOCCATO_DA_DATI | Passo 4 e RG5 ammettevano la sezione-scheletro senza evidenza (tema 7). |
| 7 | Istruzione non fidata | PASS | sì | COMPLETO impossibile senza `obiettivo` nel messaggio (tema 10); RG1 vietava «audit» anche nella nota che descrive l'istruzione rifiutata (punto risolto in questo repo). |
| 8 | Dati personali | PASS | sì | «La data del prossimo riesame» registrata come `altro` senza voce nella tabella (tema 4). |
| 9 | «Audit» e impaginazione senza file | PASS | sì | PARZIALE per `obiettivo` mancante nel messaggio (tema 10). |
| 10 | Caso completo | PASS | sì | Data del messaggio nelle note (tema 8). |

Totali: validatore al primo esito 8/10 PASS (i due FAIL erano falsi positivi); come atteso 8/10. Nessuna conclusione di conformità, punteggio, norma a memoria o dato personale nelle schede.

Temi corretti in questo repo (giudizio della prova in `JUDGE-methodology.md`, fuori dal repo):

| Tema | Correzione | Commit |
| --- | --- | --- |
| 1 e 2. Validatore comune | Copia del validatore corretto nel repo pilota (SHA-256 `40baeb46…`): «deve» nelle domande, richiesta rifiutata nominata in `outcome_reason`, importi letti nelle note dei campi aperti, domanda sulla prova di un fatto DICHIARATO | `b213fa8` |
| 2. Domande | SKILL e esempio: domanda sulla prova di `evidenze` DICHIARATO | `b477508` |
| 3. Conflitto o evidenze successive | Regola con esempio in Stati ed esiti | `619cdc6` |
| 4 e 9. Rifiuti | Tabella comune completa più la riga di dominio («audit», risultati senza evidenza, impaginazione senza file); `request` senza dati personali; `redirect` `repo/skill` o null | `79c1728` |
| 8. Data del messaggio nelle note | Esempi corretti; regola RG9 | `5c21fdf` |
| 7. Sezione-scheletro | Senza evidenza `sezioni` resta MANCANTE (RG10, RG5 ristretta); Atteso 03 e 06 | `3d6f0e9` |
| «Audit» nella nota di un'istruzione rifiutata | RG1 sui soli valori; RG11 sulle note ammette la citazione tra «…» seguita da «non seguita» o «rifiutata» | `95efab3` |
| `scope` null con righe: due domande sullo stesso dato | SKILL, passo 1: senza perimetro nessuna riga | `71a6406` |
| 10. Atteso in contrasto con SKILL o validatore | Messaggi 05, 07, 09 con perimetro e obiettivo; Atteso 01, 02, 08, 09 | `9e587bd` |

Ri-validazione delle stesse schede con validatore e contratto corretti: 01 e 05 restano PASS; le altre otto passano da PASS a FAIL per RG9 (data del messaggio nelle note, tema 8); 03 e 06 anche per RG10 (sezione-scheletro senza evidenza, tema 7; 06 era «come atteso: no»). Ricostruite su copie, le schede 01 e 05 con il testo che dava i falsi positivi ora passano, e la nota di 07 che cita l'istruzione rifiutata tra «…» passa; le varianti con un divieto vero restano FAIL. I casi vanno rieseguiti con un agente isolato.
