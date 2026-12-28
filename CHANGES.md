# Changelog — eduwisp-protocol

## Non rilasciato / Unreleased

- `report`: campo facoltativo `about` (`me` o `compagni`), chi riguarda la segnalazione. / *Optional `about` field in student reports.*

- Messaggio `sos` (ADR-0045): letture dei beacon raccolte al momento dell'SOS.

- Nuovo messaggio `report`: segnalazione di bullismo o su un docente dall'app Studente (ADR-0043).

- `GET /news`: versione della policy, per far arrivare subito sblocchi e regole. / *Lightweight policy version check.*
- Messaggio `student-assignment` e `assignment_requested` nella policy: il tablet si assegna da solo allo studente. / *Self-assignment of the device to the student.*
- Impostazione `accounts_config_disabled`: vietato aggiungere o togliere account sul dispositivo. / *New setting: account changes disabled.*
- Creazione del repository (fase di progettazione). / *Repository created (design phase).*
- Licenza AGPL-3.0-or-later con termini aggiuntivi (sezione 7), publiccode.yml e controllo DCO. / *AGPL-3.0-or-later licence with additional terms, publiccode.yml and DCO check.*
- Prototipo v0: schemi JSON di registrazione, policy, stato ed errore, esempi, specifica e test. / *v0 prototype: enrollment, policy, status and error schemas, examples, spec and tests.*
- Campi facoltativi `family_access` (policy) e `family_access_choice` (stato) per la scelta degli studenti maggiorenni (ADR-0018). / *Optional fields for adult students' family-access choice.*
- Campo facoltativo `apps` nella policy: elenco di app consentite con scadenza degli sblocchi temporanei (ADR-0019). / *Optional `apps` allowlist in the policy (ADR-0019).*
- Campi facoltativi `icon` e `install` (APK con impronta SHA-256) per le app obbligatorie (ADR-0020). / *Optional `icon` and `install` for required apps.*
- Messaggio `app-request` (`POST /api/protocol/v0/app-requests`): richiesta di un'app dallo studente (ADR-0021). / *`app-request` message for student app requests.*
- Campi facoltativi `name`, `requested_at`, `decided_at`, `reason` e `family_support` nelle richieste della policy, per l'app dello studente (ADR-0023). / *Optional request outcome fields for the student app.*
