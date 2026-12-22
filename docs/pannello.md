# Il pannello

[← Torna al README](../README.md)

Dopo l'installazione compare la voce **Axios Famiglia** nella barra laterale di Home Assistant. Non serve nessuna configurazione né nessun file YAML: il pannello si costruisce da solo a partire dalle entità dell'integrazione.

![Home del pannello, tema chiaro](images/home-light.png)

## La Home

### L'intestazione

- **Menu** (in alto a sinistra): apre e chiude la barra laterale di Home Assistant.
- **Pallino di stato** (in alto a destra), con tre colori:

| Colore | Significato |
|---|---|
| Verde | Dati aggiornati. |
| Arancione | L'ultima lettura risale a più di 6 ore fa. |
| Rosso | Una o più entità principali (comunicazioni, assenze, compiti, ultimo aggiornamento) non sono disponibili. |

- **Impostazioni** (icona a cursori): tema e lingua, vedi [più sotto](#impostazioni-del-pannello).
- **Selettore degli studenti** e **orologio**.

### La barra dei riepiloghi

Sotto l'intestazione compaiono solo i numeri diversi da zero tra: comunicazioni non lette, compiti, verifiche, annotazioni e note disciplinari. Se non c'è nulla da segnalare, la barra mostra "tutto in ordine".

### Gli studenti

Un riquadro per ogni studente, con l'iniziale, lo stato (**Aggiornato**, **Non aggiornato**, **Non disponibile**), da quanto tempo sono stati letti i dati e, se ce ne sono, il numero di comunicazioni non lette. Toccando un riquadro si passa a quello studente.

### I widget

Ogni widget mostra un numero, una barretta a segmenti e una didascalia. Toccandolo si apre la sezione corrispondente.

| Widget | Numero | Didascalia | Apre |
|---|---|---|---|
| **Comunicazioni** | non lette | "non lette su N" oppure "tutte lette" | Comunicazioni |
| **Compiti** | giorni con compiti | "ultimi N giorni" | Compiti e verifiche |
| **Verifiche** | giorni con verifiche | la verifica più recente | Compiti e verifiche |
| **Annotazioni** | giorni con annotazioni | l'annotazione più recente | Annotazioni e note |
| **Note disciplinari** | giorni con note | la nota più recente | Annotazioni e note |
| **Assenze** | assenze totali | l'ultima voce in Assenze | Assenze e uscite |
| **Ritardi** | ritardi totali | – | Assenze e uscite |
| **Uscite anticipate** | uscite totali | – | Assenze e uscite |
| **% assenze** | percentuale | – | Assenze e uscite |
| **Voti** | numero di voti dell'anno | l'ultimo voto, per esempio «GEOGRAFIA: OTTI» | Voti |
| **Argomenti** | numero di argomenti nella finestra di giorni | l'inizio degli argomenti più recenti | Argomenti |

Sotto il titolo "Widget" una riga riassume quanti widget **richiedono attenzione**. Lo sono, ed escono evidenziati con un alone colorato, le **comunicazioni non lette** e le **note disciplinari**.

## La barra in basso

È sempre visibile in fondo alla pagina, qualunque sia la quantità di contenuto, e ogni voce ha un colore. La voce attiva è evidenziata. Il titolo di ogni pagina è **identico** al nome della voce nella barra.

| Voce (italiano) | Voce (inglese) | Contenuto |
|---|---|---|
| Home | Home | Riepilogo e widget |
| Comunicazioni | Communications | Circolari e comunicazioni della scuola |
| Compiti e verifiche | Homework and tests | Compiti e verifiche del registro |
| Argomenti | Lesson topics | Argomenti svolti a lezione |
| Voti | Grades | Valutazioni di tutti i quadrimestri, con tipo, osservazioni e docente |
| Assenze e uscite | Absences and exits | Assenze, ritardi e uscite anticipate |
| Annotazioni e note | Annotations and notes | Annotazioni dei docenti e note disciplinari |

![Comunicazioni, tema chiaro](images/communications-light.png)

### Come si leggono le liste

Ogni voce ha un riquadro con il **giorno e il mese**, un'**etichetta** del tipo (per esempio "Circolare", "Compiti", "Uscita"), il **giorno della settimana** e il testo. Le voci sono ordinate dalla più recente.

- Le **comunicazioni non lette** hanno un bordo colorato a sinistra, la scritta "NON LETTA" e il pulsante con il segno di spunta per registrare la lettura senza aprire l'allegato.
- Le assenze non conteggiate dal portale riportano "non conteggiata".
- Negli **argomenti** i nomi delle materie sono in grassetto.
- Nei **voti** l'etichetta è la materia; sotto il giorno compaiono la valutazione e il tipo (per esempio «OTTI · Orale»), poi osservazioni e docente.

![Argomenti svolti](images/topics-light.png)

## Segnare una comunicazione come letta senza aprirla

Nella scheda **Comunicazioni**, le comunicazioni non lette mostrano a destra un pulsante con il segno di spunta, sopra l'icona di apertura.

Toccando il segno di spunta:

- la comunicazione viene segnata come letta sul portale Axios senza aprire o scaricare alcun allegato;
- la lettura viene registrata con data e ora, a nome del genitore che ha effettuato l'accesso, ed è visibile alla scuola;
- dopo la conferma del portale, la scritta **NON LETTA** e il pulsante scompaiono subito dal pannello;
- il contatore delle comunicazioni non lette viene aggiornato e i dati vengono poi riallineati con il portale.

Il pulsante non compare sulle comunicazioni già lette. L'icona di apertura resta disponibile per aprire gli allegati.

## Aprire gli allegati

Nella scheda **Comunicazioni** ogni riquadro è cliccabile, e a destra compare l'icona di apertura. Toccando una comunicazione, o premendo Invio o Spazio quando è selezionata, il pannello cerca gli allegati sul portale e li apre.

| Situazione | Cosa succede |
|---|---|
| La comunicazione ha **un allegato** | Si apre una nuova scheda del browser sul PDF. |
| Ha **più allegati** | Compare un elenco: scegli quello da aprire. |
| **Non ha allegati** | Compare l'avviso "Questa comunicazione non ha allegati". |
| Il portale **non risponde** | Compare l'avviso "Impossibile aprire l'allegato". Riprova più tardi. |
| Il browser **blocca** la nuova scheda | Compare un avviso con il link "Apri l'allegato": toccalo per aprire il PDF. |

### Marcatura automatica quando apri un allegato

Di base, aprire un allegato dal pannello fa quello che fa il clic sull'allegato nel sito: **la comunicazione viene segnata come letta sul portale**, con data e ora, a nome del genitore che ha fatto l'accesso. La scuola può quindi vedere che è stata letta.

- Succede solo quando un allegato viene **davvero aperto**. Vedere l'elenco o scegliere tra più allegati non registra nulla.
- Con più allegati, la lettura riguarda quello che apri.
- Subito dopo l'apertura il pannello aggiorna i dati, quindi il contatore delle non lette si abbassa in pochi secondi.
- Se la registrazione della lettura non riesce, l'allegato si apre comunque, e la comunicazione resta non letta.

**Per aprire gli allegati senza segnare la lettura**, apri le impostazioni del pannello (icona a cursori in alto a destra) e spegni **Segna come letta all'apertura**, nella sezione *Comunicazioni*. Da quel momento, su quel dispositivo, gli allegati si aprono ma la comunicazione resta com'è sul portale. La scelta vale per il dispositivo e il browser in cui la fai: su un altro dispositivo va fatta di nuovo.

Se la voce è grigia e riporta "Non disponibile: la registrazione della lettura è disattivata nell'integrazione", chi gestisce Home Assistant ha spento la registrazione per tutti: vedi più sotto.

### Spegnere la registrazione della lettura per tutti

Per impedire che la lettura venga mai registrata, da qualunque dispositivo, imposta `MARK_AS_READ = False` in `custom_components/axios_famiglia/api.py` e riavvia Home Assistant. L'interruttore nelle impostazioni del pannello diventa non disponibile e gli allegati si aprono senza registrare nulla. La modifica va rifatta dopo ogni aggiornamento, perché il file viene sostituito.

### Come funziona

- L'integrazione chiede al portale un **link temporaneo**. Dopo pochi minuti il link non funziona più, quindi ogni apertura ne chiede uno nuovo.
- Il PDF viene scaricato dal tuo browser **direttamente dal sito che lo ospita**. Non passa da Home Assistant e non viene salvato.
- Il sito che ospita il file non riceve l'indirizzo di Home Assistant.
- Ogni apertura fa alcune richieste in più al portale con le tue credenziali.

### Chi può aprire gli allegati e segnare le comunicazioni come lette

Per impostazione predefinita il pannello è visibile a tutti gli utenti di Home Assistant. Chiunque possa aprirlo può quindi aprire gli allegati e usare il pulsante per segnare una comunicazione come letta sul portale. Se l'interruttore **Segna come letta all'apertura** è attivo, anche l'apertura di un allegato registra la lettura. Per limitare il pannello e queste funzioni agli amministratori imposta `PANEL_REQUIRE_ADMIN = True` in `custom_components/axios_famiglia/panel.py` e riavvia Home Assistant. L'interruttore delle impostazioni è disponibile a tutti gli utenti del pannello, perché vale solo per il dispositivo di chi lo usa.

### Il PDF si scarica invece di aprirsi

Dipende da come il sito che ospita i file consegna il documento: alcuni lo mostrano nel browser, altri lo scaricano. Se vuoi provare a chiedere l'apertura nel browser, in `custom_components/axios_famiglia/api.py` imposta `OPEN_PDF_INLINE = True` e riavvia Home Assistant. L'opzione non è garantita per tutti i siti: se l'allegato non si apre più, rimettila a `False`.

## Impostazioni del pannello

| Impostazione | Valori |
|---|---|
| **Tema** | Sistema, Chiaro, Scuro |
| **Lingua** | Sistema, English, Italiano |
| **Segna come letta all'apertura** | Attivo (predefinito), Spento |

- Con **Sistema** il tema segue quello chiaro o scuro di Home Assistant, e la lingua segue quella del tuo profilo.
- **Segna come letta all'apertura** decide se aprire un allegato registra anche la lettura sul portale: vedi [Aprire gli allegati](#aprire-gli-allegati).
- Le preferenze valgono **solo per il dispositivo e il browser** in cui le imposti e non cambiano il profilo di Home Assistant. Su telefono e computer vanno scelte separatamente.
- Gli **amministratori** trovano nel menu anche il collegamento alle [opzioni dell'integrazione](configurazione.md#opzioni).
- Il menu si chiude con la X, toccando fuori oppure con il tasto Esc.

<table>
  <tr>
    <td><img src="images/settings-light.png" alt="Impostazioni, tema chiaro"></td>
    <td><img src="images/settings-dark.png" alt="Impostazioni, tema scuro"></td>
  </tr>
</table>

## Tema scuro

![Home del pannello, tema scuro](images/home-dark.png)

![Comunicazioni, tema scuro](images/communications-dark.png)

## Da telefono

Su schermi stretti il pannello si adatta: i widget passano su due colonne, i riquadri degli studenti si allargano a tutta la riga e le impostazioni si aprono dal basso. La barra in basso scorre in orizzontale se le voci non entrano tutte.

<img src="images/mobile-home.png" alt="Pannello su telefono" width="320">

## Chi può vedere il pannello

Per impostazione predefinita il pannello è visibile a **tutti gli utenti** di Home Assistant. Contiene dati scolastici di un minore: se vuoi limitarlo agli amministratori:

1. Apri il file `custom_components/axios_famiglia/panel.py`.
2. Imposta `PANEL_REQUIRE_ADMIN = True`.
3. Riavvia Home Assistant.

Se aggiorni l'integrazione, la modifica va rifatta, perché il file viene sostituito.

## Da dove arrivano i dati

Il pannello **non ha un proprio accesso al portale** e non scrive nulla: legge soltanto le [entità](entita.md) dell'integrazione, che hanno il prefisso `axios_<nome>_`.

- Le liste di comunicazioni, compiti, annotazioni, note e assenze arrivano dagli attributi dei sensori, quindi mostrano solo ciò che l'integrazione legge: l'ultima finestra di giorni di registro e le ultime N comunicazioni scelte nelle [opzioni](configurazione.md#opzioni).
- I **voti** arrivano dai sensori `grades` (fino a 40 voti, i più recenti).
- Gli **argomenti** arrivano dal calendario *Argomenti*. Se il calendario non risponde, il pannello ripiega sul sensore *Ultimi argomenti* e mostra solo l'ultimo giorno.
- L'elenco degli studenti viene chiesto all'integrazione. Se la richiesta non riesce, il pannello lo ricava dai nomi delle entità.

## Limiti

- Il pannello cerca le entità dal loro ID standard (`sensor.axios_<nome>_...`). Se rinomini un'entità, quel dato non compare più nel pannello.
- Tema e lingua non si sincronizzano tra dispositivi diversi.
- Il pannello può segnare le comunicazioni come lette sul portale, tramite il pulsante dedicato o automaticamente all'apertura di un allegato. Non permette di inviare comunicazioni o altri contenuti al portale.
