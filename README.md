# Axios Famiglia per Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/fede87GitHub/ha-axios-famiglia/main/custom_components/axios_famiglia/brand/icon@2x.png" alt="Axios Famiglia" width="128">
</p>

Integrazione **non ufficiale** per [Home Assistant](https://www.home-assistant.io/) che legge il registro elettronico **Axios Famiglia** (portale `registrofamiglie.axioscloud.it`) e porta in casa le informazioni della scuola: comunicazioni, assenze, ritardi, compiti e verifiche, annotazioni, note disciplinari e argomenti svolti.

[![Validate](https://github.com/fede87GitHub/ha-axios-famiglia/actions/workflows/validate.yml/badge.svg)](https://github.com/fede87GitHub/ha-axios-famiglia/actions/workflows/validate.yml)
[![HACS Custom](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://hacs.xyz)
[![Licenza MIT](https://img.shields.io/badge/licenza-MIT-blue.svg)](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/LICENSE)

> **Avviso.** Questo progetto non è affiliato, approvato né supportato da Axios Italia. Non usa un'API pubblica documentata ma le pagine web del portale: se Axios le modifica, l'integrazione può smettere di funzionare fino a un aggiornamento. Usala a tuo rischio.

![Pannello Axios Famiglia, tema scuro](https://raw.githubusercontent.com/fede87GitHub/ha-axios-famiglia/main/docs/images/home-dark.png)

<sub>Le schermate di questa documentazione usano dati di esempio inventati. Quella del calendario è un'illustrazione della pagina di Home Assistant.</sub>

### Anche nel calendario di Home Assistant

Cinque calendari separati, uno per ogni tipo di voce: assenze e uscite, compiti e verifiche, annotazioni e note, comunicazioni, argomenti svolti.

![I cinque calendari nella pagina Calendario di Home Assistant](https://raw.githubusercontent.com/fede87GitHub/ha-axios-famiglia/main/docs/images/calendar-dark.png)

Dettagli e tema chiaro in [Entità](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/entita.md#calendari).

## Cosa offre

| | |
|---|---|
| **Pannello nella barra laterale** | Una plancia dedicata, con tema chiaro e scuro, in italiano e in inglese, che funziona anche da telefono. |
| **Comunicazioni e allegati** | Un clic sulla comunicazione apre il PDF allegato. Sulle comunicazioni non lette compare anche un pulsante dedicato per segnarle come lette senza aprire o scaricare il documento. L'apertura dell'allegato può segnare automaticamente la comunicazione come letta, secondo l'impostazione del pannello. |
| **Sensori** | Conteggi e elenchi: comunicazioni (anche non lette), assenze, ritardi, uscite anticipate, percentuale di assenze, compiti, annotazioni, note disciplinari, ultimi argomenti. |
| **Calendari** | Cinque calendari: assenze e uscite, compiti e verifiche, annotazioni e note, comunicazioni, argomenti svolti. |
| **Evento per le notifiche** | Un'entità che scatta a ogni novità, con un messaggio già pronto da inviare su Telegram, sul telefono o dove preferisci. |
| **Più studenti** | Una voce di configurazione per ogni studente, ciascuna con il proprio dispositivo e le proprie opzioni. |
| **Opzioni modificabili** | Intervallo di aggiornamento, giorni di registro, numero di comunicazioni e timeout si cambiano senza rifare il login. |
| **Più studenti sullo stesso accesso**: una voce per ogni figlio, ciascuna con il proprio dispositivo e le proprie entità. |

## Avvio rapido

1. In **HACS** aggiungi come repository personalizzato `https://github.com/fede87GitHub/ha-axios-famiglia`, categoria **Integrazione**, poi scarica e **riavvia Home Assistant**.
2. Vai su **Impostazioni → Dispositivi e servizi → Aggiungi integrazione**, cerca **Axios Famiglia** e inserisci nome dello studente, codice cliente, utente e password del portale.
3. Apri **Axios Famiglia** dalla barra laterale.

Tutti i passaggi, con i dettagli, sono nella [guida all'installazione](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/installazione.md).

## Documentazione

| Pagina | Contenuto |
|---|---|
| [Installazione](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/installazione.md) | HACS, installazione manuale, aggiornamento e rimozione |
| [Configurazione e opzioni](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/configurazione.md) | Aggiungere uno o più studenti e regolare le opzioni |
| [Il pannello](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/pannello.md) | Come si legge e si usa la plancia, con le schermate |
| [Entità](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/entita.md) | Sensori, calendari ed evento: nomi, valori e attributi |
| [Notifiche e automazioni](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/notifiche.md) | Come funziona l'evento, esempi per Telegram e per Node-RED |
| [Risoluzione dei problemi](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/risoluzione-problemi.md) | Messaggi d'errore, log e come segnalare un problema |

## Limiti noti

- I dati arrivano dall'analisi delle pagine web del portale, quindi dipendono dalla loro struttura.
- Sono lette solo le sezioni **Comunicazioni**, **Assenze**, **Registro di classe** e **Valutazioni**. I **voti** (sensori `grades`, `grades_average`, `last_grade` e novità `new_grade`) sono supportati in modo **sperimentale**: il formato delle righe è stato scritto senza averne visto uno reale. Pagelle e altre sezioni non sono ancora supportati.
- Del registro di classe sono considerati solo gli ultimi giorni scelti nelle opzioni (14 di default, al massimo 90).
- Ogni voce di configurazione legge **un solo studente**. Con più studenti sullo stesso accesso si aggiunge una voce per ciascuno, e ogni voce accede al portale per conto suo.
- Il pannello trova le entità dal loro ID standard: se rinomini un'entità, il pannello non la legge più.
- Tema e lingua del pannello sono salvati per dispositivo e non si sincronizzano.
- Gli allegati si aprono solo per le comunicazioni che ne hanno. Se la comunicazione ha più allegati, viene registrata la lettura solo per quello che apri.

## Privacy e sicurezza

- Le credenziali del portale restano nella configurazione locale di Home Assistant e vengono inviate **solo ad Axios**, per l'accesso.
- Per impostazione predefinita il pannello è visibile a **tutti gli utenti** di Home Assistant. Contiene dati scolastici di un minore: se vuoi limitarlo agli amministratori, leggi [Il pannello](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/pannello.md).
- Quando apri una segnalazione **non incollare mai** password, cookie, token, catture di rete (HAR) né dati personali dello studente o dei docenti.
- Segnare una comunicazione come letta dal pannello registra la lettura **sul portale**, con data e ora, a nome del genitore che ha effettuato l'accesso. La scuola può vederlo. Lo stesso avviene, per impostazione predefinita, quando si apre un allegato; la marcatura automatica all'apertura può essere disattivata dalle impostazioni del pannello. Chi può vedere il pannello può usare queste funzioni: per limitarle agli amministratori leggi [Il pannello](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/docs/pannello.md#chi-puo-aprire-gli-allegati-e-segnare-le-comunicazioni-come-lette).
- Il file arriva **direttamente dal sito che lo ospita** al tuo browser, senza passare da Home Assistant e senza essere salvato.

## Contribuire

Segnalazioni e pull request sono benvenute: apri una [issue](https://github.com/fede87GitHub/ha-axios-famiglia/issues) indicando la versione dell'integrazione, quella di Home Assistant e le righe rilevanti del log, con i dati personali rimossi.

## Ringraziamenti
La UI del pannello è stata ispirata dal progetto [gdahome](https://github.com/danigio15/gdahomeapp)

## Licenza

Distribuito con licenza [MIT](https://github.com/fede87GitHub/ha-axios-famiglia/blob/main/LICENSE).
