"""Calendario e testi Instagram Ursova - dicembre 2026."""

TAGS_BASE = ["#gestionale", "#softwaregestionale", "#pmi", "#pmiitaliane",
             "#digitalizzazione", "#softwaresumisura", "#imprenditori", "#ursova"]

CTA_TXT = "👉 Scrivici in DM o vai su ursova.it"

POSTS = [
    # ---------------- REEL 1 ----------------
    dict(id="2026-12-02-reel-segnali", date="2026-12-02", type="reel",
         title="Se in ufficio succede questo, ti serve un gestionale",
         scenes=[
             dict(kind="hook", big=["SE IN UFFICIO", "SUCCEDE QUESTO,"], hl="TI SERVE UN GESTIONALE.", dur=3.0),
             dict(kind="point", n="01", big=["LO STESSO ORDINE", "SCRITTO 3 VOLTE"], sub="Email → Excel → contabilità.", dur=3.0),
             dict(kind="point", n="02", big=["IL FILE SI CHIAMA"], code="listino_DEF_finale_2.xlsx", sub="E nessuno sa qual è quello giusto.", dur=3.2),
             dict(kind="point", n="03", big=["PER TROVARE UN DDT", "SI APRE L'ARCHIVIO"], sub="E si spera.", dur=3.0),
             dict(kind="point", n="04", big=["SOLO UNA PERSONA", "SA COME FUNZIONA"], sub="Quando è in ferie, si ferma tutto.", dur=3.2),
             dict(kind="cta", dur=3.2),
         ],
         caption=("Ti riconosci in almeno uno di questi? 👀\n\n"
                  "Ordini ricopiati, file con cinque versioni, DDT da cercare in archivio: "
                  "spesso non è disorganizzazione, è un'azienda cresciuta più dei suoi strumenti.\n\n"
                  "Ursova costruisce gestionali su misura per le PMI italiane, a prezzo fisso.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#excel", "#automazione"]),

    # ---------------- CAROSELLO 1 ----------------
    dict(id="2026-12-04-car-excel", date="2026-12-04", type="carousel",
         title="5 segnali che la tua azienda ha superato Excel",
         slides=[
             dict(kind="cover", label="5 SEGNALI", big=["LA TUA AZIENDA", "HA SUPERATO", "EXCEL?"], sub="Contali mentre scorri."),
             dict(kind="point", n="01", big=["PIÙ PERSONE MODIFICANO", "LO STESSO FILE"], sub="E nessuno sa qual è la versione giusta."),
             dict(kind="point", n="02", big=["SCRIVI GLI STESSI DATI", "IN PIÙ POSTI"], sub="Ordine, DDT e fattura: tre volte la stessa riga."),
             dict(kind="point", n="03", big=["PER SAPERE LE SCORTE", "DEVI CHIEDERE A QUALCUNO"], sub="Invece di aprire una schermata."),
             dict(kind="point", n="04", big=["I REPORT DEL MESE", "RICHIEDONO GIORNI"], sub="E quando sono pronti, sono già vecchi."),
             dict(kind="point", n="05", big=["SE UNA PERSONA MANCA,", "IL LAVORO SI FERMA"], sub="Perché le regole sono nella sua testa, non nel sistema."),
             dict(kind="cta", big=["NE HAI CONTATI", "ALMENO 2?"], sub="Parliamone: ti mostriamo come sarebbe il tuo lavoro con un gestionale su misura."),
         ],
         caption=("Quanti di questi 5 segnali riconosci nella tua azienda? Scrivilo nei commenti 👇\n\n"
                  "Excel va benissimo per iniziare. Ma quando più persone lavorano sugli stessi dati, "
                  "inizia a rallentarti.\n\n"
                  "Salva il post e giralo a chi in ufficio combatte con i file ogni giorno.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#excel", "#gestioneaziendale"]),

    # ---------------- REEL 2 ----------------
    dict(id="2026-12-07-reel-pronto-misura", date="2026-12-07", type="reel",
         title="Gestionale pronto o su misura? 3 differenze",
         scenes=[
             dict(kind="hook", big=["GESTIONALE PRONTO", "O SU MISURA?"], hl="ECCO 3 DIFFERENZE.", dur=3.0),
             dict(kind="vs", n="01", head="CHI SI ADATTA", left="Tu ti adatti al programma.", right="Il programma si adatta a te.", dur=3.6),
             dict(kind="vs", n="02", head="FUNZIONI", left="Uguali per tutti i clienti.", right="Costruite su come lavori tu.", dur=3.6),
             dict(kind="vs", n="03", head="PREZZO", left="Spesso un canone per ogni utente.", right="Con Ursova: prezzo fisso, deciso prima.", dur=3.8),
             dict(kind="cta", dur=3.2),
         ],
         caption=("Pronto o su misura? Dipende da quanto il tuo lavoro è diverso da quello degli altri.\n\n"
                  "Un gestionale pronto va bene se i tuoi processi sono standard. "
                  "Se invece ti ritrovi a fare giri strani per farlo funzionare, "
                  "è il programma che dovrebbe adattarsi a te.\n\n"
                  "Da Ursova il preventivo è a prezzo fisso, con tutte le voci scritte.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#gestionalesumisura", "#software"]),

    # ---------------- CAROSELLO 2 ----------------
    dict(id="2026-12-09-car-costi", date="2026-12-09", type="carousel",
         title="Quanto costa un gestionale su misura: le 4 voci",
         slides=[
             dict(kind="cover", label="PRIMA DI FIRMARE", big=["QUANTO COSTA", "UN GESTIONALE", "SU MISURA?"], sub="Le 4 voci da guardare in ogni preventivo."),
             dict(kind="point", n="01", big=["SVILUPPO"], sub="Il lavoro per costruirlo. Chiedi un prezzo fisso, non un conto a ore senza tetto."),
             dict(kind="point", n="02", big=["SERVER"], sub="Dove gira il programma. È un costo che torna ogni anno: chiedi quanto."),
             dict(kind="point", n="03", big=["MANUTENZIONE"], sub="Correzioni e aggiornamenti. Chiedi cosa è incluso e per quanto tempo."),
             dict(kind="point", n="04", big=["MODIFICHE"], sub="Le richieste nuove dopo la consegna. Fatti dire la tariffa prima, non dopo."),
             dict(kind="point", n="+1", big=["DI CHI È", "IL CODICE?"], sub="Domanda da fare sempre. La risposta cambia molto il valore di quello che compri."),
             dict(kind="cta", big=["PREVENTIVI", "SENZA SORPRESE"], sub="Da Ursova ogni voce è scritta nel preventivo, a prezzo fisso."),
         ],
         caption=("Il prezzo di un gestionale non è solo lo sviluppo. 💶\n\n"
                  "Prima di firmare controlla sempre queste 4 voci (più una domanda che in pochi fanno).\n\n"
                  "Salva il post: ti servirà quando confronterai i preventivi.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#preventivo", "#gestionalesumisura"]),

    # ---------------- REEL 3 ----------------
    dict(id="2026-12-11-reel-flusso", date="2026-12-11", type="reel",
         title="Dal preventivo alla fattura senza riscrivere niente",
         scenes=[
             dict(kind="hook", big=["QUANTE VOLTE", "RISCRIVI", "LO STESSO DATO?"], hl="", dur=2.8),
             dict(kind="flow", steps=["PREVENTIVO", "ORDINE", "DDT", "FATTURA", "SDI"], sub="Lo inserisci una volta. Il resto segue.", dur=6.5),
             dict(kind="cta", dur=3.2),
         ],
         caption=("Preventivo, ordine, DDT, fattura elettronica: in molte aziende sono quattro programmi "
                  "(o quattro file) e la stessa riga viene riscritta ogni volta.\n\n"
                  "In un gestionale fatto bene il dato si inserisce una volta sola e passa da un documento all'altro, "
                  "fino all'invio allo SDI.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#fatturazioneelettronica", "#automazione"]),

    # ---------------- CAROSELLO 3 ----------------
    dict(id="2026-12-14-car-checklist", date="2026-12-14", type="carousel",
         title="Checklist: prima di chiedere un gestionale",
         slides=[
             dict(kind="cover", label="CHECKLIST", big=["PRIMA DI CHIEDERE", "UN GESTIONALE"], sub="6 cose da preparare. Salvala per la prossima riunione."),
             dict(kind="point", n="01", big=["SCRIVI I PASSAGGI", "DEL LAVORO"], sub="Dall'ordine del cliente all'incasso, in ordine."),
             dict(kind="point", n="02", big=["CHI FA COSA"], sub="Chi inserisce, chi controlla, chi deve solo guardare."),
             dict(kind="point", n="03", big=["RACCOGLI I DOCUMENTI"], sub="Preventivi, DDT, listini, report: un esempio per tipo."),
             dict(kind="point", n="04", big=["ELENCA I FILE", "DA IMPORTARE"], sub="Clienti, articoli, prezzi: dove sono oggi?"),
             dict(kind="point", n="05", big=["SCEGLI 3 PRIORITÀ"], sub="Cosa ti fa perdere più tempo oggi? Si parte da lì."),
             dict(kind="point", n="06", big=["BUDGET E DATA"], sub="Un tetto di spesa e quando ti serve. Aiuta a decidere cosa fare prima."),
             dict(kind="cta", big=["HAI LA LISTA?", "IL RESTO LO FACCIAMO NOI"], sub="Con questi 6 punti il preventivo diventa preciso."),
         ],
         caption=("Più arrivi preparato, più il preventivo è preciso (e meno sorprese ci sono dopo). ✅\n\n"
                  "Ecco i 6 punti da preparare prima di chiedere un gestionale. "
                  "Salva il post e portalo alla prossima riunione.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#checklist", "#organizzazioneaziendale"]),

    # ---------------- REEL 4 ----------------
    dict(id="2026-12-16-reel-excel-vs", date="2026-12-16", type="reel",
         title="Excel contro gestionale",
         scenes=[
             dict(kind="hook", big=["EXCEL", "CONTRO", "GESTIONALE"], hl="CHI VINCE?", dur=2.6),
             dict(kind="vs", n="01", head="SCORTE", left="Le conti a mano a fine settimana.", right="Aggiornate a ogni movimento.", lt="EXCEL", rt="GESTIONALE", dur=3.6),
             dict(kind="vs", n="02", head="ORDINI", left="Copiati dalle email.", right="Inseriti una volta sola.", lt="EXCEL", rt="GESTIONALE", dur=3.6),
             dict(kind="vs", n="03", head="REPORT", left="Mezza giornata a fine mese.", right="Pronti quando li apri.", lt="EXCEL", rt="GESTIONALE", dur=3.6),
             dict(kind="cta", dur=3.2),
         ],
         caption=("Excel non è il nemico: è lo strumento con cui quasi tutti iniziano. 📊\n\n"
                  "Il problema arriva quando l'azienda cresce e i file non tengono il passo: "
                  "scorte contate a mano, ordini ricopiati, report che richiedono mezza giornata.\n\n"
                  "Tu da che parte stai oggi?\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#excel", "#gestionemagazzino"]),

    # ---------------- CAROSELLO 4 ----------------
    dict(id="2026-12-18-car-chi-siamo", date="2026-12-18", type="carousel",
         title="Chi è Ursova e come lavora",
         slides=[
             dict(kind="cover", label="PIACERE", big=["CHI È", "URSOVA"], sub="E come lavoriamo, in 5 passi."),
             dict(kind="point", n="→", big=["COSA FACCIAMO"], sub="Programmi su misura per gestire ordini, magazzino, clienti e fatture. Al posto di Excel e carta."),
             dict(kind="point", n="→", big=["PER CHI"], sub="PMI italiane: rivendite, produttori, distributori, studi e aziende di servizi."),
             dict(kind="steps", big=["COME LAVORIAMO"], steps=["Una call per capire come lavori", "Una bozza cliccabile da provare", "Un preventivo a prezzo fisso", "Sviluppo e consegna", "Assistenza dopo la consegna"]),
             dict(kind="point", n="→", big=["PERCHÉ UNA", "BOZZA CLICCABILE"], sub="Vedi e provi il programma prima di decidere. Niente acquisti a scatola chiusa."),
             dict(kind="cta", big=["TI RICONOSCI?", "PARLIAMONE"], sub="Raccontaci come lavori oggi: ti diciamo cosa si può semplificare."),
         ],
         caption=("Piacere, siamo Ursova 👋\n\n"
                  "Costruiamo gestionali su misura per le PMI italiane: prima ti facciamo provare una bozza cliccabile, "
                  "poi ti diamo un preventivo a prezzo fisso.\n\n"
                  "Se in azienda usate ancora Excel e carta per gestire ordini, magazzino o documenti, scrivici.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#softwarehouse", "#chisiamo"]),

    # ---------------- REEL 5 ----------------
    dict(id="2026-12-21-reel-mentre-dormi", date="2026-12-21", type="reel",
         title="3 cose che un gestionale fa mentre dormi",
         scenes=[
             dict(kind="hook", big=["3 COSE CHE", "UN GESTIONALE FA"], hl="MENTRE DORMI.", dur=3.0),
             dict(kind="point", n="01", big=["TI AVVISA", "DELLE SCADENZE"], sub="Pagamenti, consegne, rinnovi: prima che sia tardi.", dur=3.2),
             dict(kind="point", n="02", big=["TI DICE COSA", "RIORDINARE"], sub="Quando un articolo scende sotto la scorta minima.", dur=3.2),
             dict(kind="point", n="03", big=["PREPARA I REPORT", "DEL LUNEDÌ"], sub="Li trovi pronti quando accendi il computer.", dur=3.2),
             dict(kind="cta", dur=3.2),
         ],
         caption=("Il lavoro ripetitivo non dovrebbe farlo una persona. 🌙\n\n"
                  "Avvisi sulle scadenze, riordini sotto scorta, report pronti il lunedì mattina: "
                  "sono cose che un gestionale su misura può fare da solo, tutti i giorni.\n\n"
                  "Quale ti farebbe risparmiare più tempo?\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#automazione", "#produttività"]),

    # ---------------- CAROSELLO 5 ----------------
    dict(id="2026-12-23-car-propositi", date="2026-12-23", type="carousel",
         title="Propositi 2027 per la tua azienda",
         slides=[
             dict(kind="cover", label="BUONE FESTE", big=["PROPOSITI 2027", "PER LA TUA", "AZIENDA"], sub="Quattro, semplici."),
             dict(kind="point", n="01", big=["MENO EXCEL"], sub="Un posto solo per i dati, invece di dieci file."),
             dict(kind="point", n="02", big=["MENO CARTA"], sub="Documenti che si trovano in due secondi."),
             dict(kind="point", n="03", big=["MENO TEMPO", "A CERCARE"], sub="Scorte, ordini e scadenze a portata di clic."),
             dict(kind="point", n="04", big=["PIÙ TEMPO", "PER I CLIENTI"], sub="Quello che resta quando il resto va da solo."),
             dict(kind="cta", big=["BUONE FESTE", "DA URSOVA"], sub="Ci risentiamo a gennaio. Se vuoi partire col piede giusto, scrivici."),
         ],
         caption=("Buone feste da tutti noi di Ursova! 🎄\n\n"
                  "Quattro propositi per il 2027 della tua azienda. Quale scegli?\n\n"
                  "Ci risentiamo a gennaio.\n\n" + CTA_TXT),
         tags=TAGS_BASE + ["#buonefeste", "#2027"]),
]


# Dicembre: tolti per fare spazio ai progetti veri (restano di scorta per gennaio)
SCORTA_IDS = {"2026-12-11-reel-flusso", "2026-12-14-car-checklist", "2026-12-21-reel-mentre-dormi"}
SCORTA = [p for p in POSTS if p["id"] in SCORTA_IDS]
POSTS = [p for p in POSTS if p["id"] not in SCORTA_IDS]

# Progetti veri: in attesa degli screen
POSTS += [
    dict(id="2026-12-11-reel-dama-bianca", date="2026-12-11", type="reel", status="attesa_screen",
         title="Progetto vero: Dama Bianca Student Residence (sito, prenotazioni, gestionale posti letto)"),
    dict(id="2026-12-14-car-dama-bianca", date="2026-12-14", type="carousel", status="attesa_screen",
         title="Caso Dama Bianca con screen da telefono e PC"),
    dict(id="2026-12-21-reel-puntodivista", date="2026-12-21", type="reel", status="attesa_screen",
         title="Progetto vero: il gestionale di PuntoDiVista"),
]
POSTS.sort(key=lambda p: p["date"])


# Voce (Giancarlo, Cartesia via Speko): un file per scena in tools/voice
VOCI = {
    "2026-12-02-reel-segnali": ["r1-s1.wav", "r1-s2.wav", "r1-s3.wav", "r1-s4.wav", "r1-s5.wav", "cta.wav"],
    "2026-12-07-reel-pronto-misura": ["r2-s1.wav", "r2-s2.wav", "r2-s3.wav", "r2-s4.wav", "cta.wav"],
    "2026-12-16-reel-excel-vs": ["r3-s1.wav", "r3-s2.wav", "r3-s3.wav", "r3-s4.wav", "cta.wav"],
}
for _p in POSTS:
    for _sc, _v in zip(_p.get("scenes", []), VOCI.get(_p["id"], [])):
        _sc["voice"] = _v
