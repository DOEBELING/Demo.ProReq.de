# Draft of the 14 examples for #2284; NOT part of the book until the maintenance lock is on.
# (number for the trial only, folder, header without id/source/status/links, links, German body, English title, English statement, English body)
Q = "de/Lasten_und_Pflichtenheft/Anforderungen_an_die_Qualitaet"
def q(sub, title, statement, desc, title_en, statement_en, desc_en, links=None):
    return dict(folder=Q, head=dict(type="requirement", title=title, kind="quality", subkind=sub, statement=statement,
                description=desc, level="software", classification="stakeholder", effectivity=">=v2"),
                links=links or {}, body="", en=dict(title=title_en, statement=statement_en, description=desc_en))

EXAMPLES = [
 q("functional_suitability", "Die Texterkennung liest Kennzeichen und Tatzeit richtig",
   "Die Fuhrpark-App muss aus einem lesbaren Foto eines Strafzettels Kennzeichen und Tatzeit richtig übernehmen.",
   "Funktionale Korrektheit. Nachweis: Die Strafzettel aus dem Test werden mit den erkannten Werten von Hand verglichen.",
   "The text recognition reads number plate and time correctly",
   "The fleet app must take over number plate and time of the offence correctly from a readable photo of a penalty ticket.",
   "Functional correctness. Evidence: the tickets of the test are compared with the recognised values by hand.", links={"fulfils": ["oem"]}),
 q("compatibility", "Kalender der Fuhrparkleitung bleibt nutzbar",
   "Die Fuhrpark-App muss Reservierungen im Format iCalendar ausgeben, sodass der Kalender des Kurierdienstes sie ohne Zusatzprogramm anzeigt.",
   "Interoperabilität. Die Disposition plant Werkstatttermine im Kalender. Nachweis: Abonnement im Testkalender.",
   "The calendar of the fleet manager stays usable",
   "The fleet app must provide reservations in the iCalendar format, so that the calendar of the courier service shows them without an extra program.",
   "Interoperability. Dispatch plans workshop dates in the calendar. Evidence: subscription in a test calendar."),
 q("reliability", "Eine begonnene Übernahme übersteht einen Absturz",
   "Die Fuhrpark-App muss eine begonnene Fahrzeugübernahme nach einem Absturz oder Neustart mit allen Eingaben fortsetzen.",
   "Wiederherstellbarkeit. Fotos vom Schaden soll niemand zweimal machen. Nachweis: App während der Übernahme beenden und neu öffnen.",
   "A started handover survives a crash",
   "The fleet app must continue a started vehicle handover with all entries after a crash or a restart.",
   "Recoverability. Nobody shall take the photos of a damage twice. Evidence: close the app during the handover and open it again."),
 q("flexibility", "Ein neues Diensthandy ist ohne Einrichtung nutzbar",
   "Die Fuhrpark-App muss auf einem neuen Diensthandy nach der Anmeldung ohne weitere Einrichtung nutzbar sein.",
   "Austauschbarkeit. Ein Ersatzgerät aus dem Büro soll sofort helfen. Nachweis: Anmeldung auf einem frischen Gerät.",
   "A new work phone works without a set-up",
   "The fleet app must be usable on a new work phone after signing in, without any further set-up.",
   "Replaceability. A spare device from the office shall help at once. Evidence: sign-in on a fresh device.", links={"fulfils": ["replacement", "reserve"]}),
 q("safety", "Keine Bedienung während der Fahrt",
   "Die Fuhrpark-App muss Eingaben sperren, solange sich das Fahrzeug schneller als Schrittgeschwindigkeit bewegt.",
   "Gefahrenvermeidung: Niemand soll am Steuer tippen (§ 23 Abs. 1a StVO). Nachweis: Testfahrt mit Beifahrer.",
   "No operation while driving",
   "The fleet app must block input while the vehicle moves faster than walking pace.",
   "Risk avoidance: nobody shall type at the wheel (section 23 (1a) of the German road traffic regulations). Evidence: test drive with a passenger."),
 dict(folder="de/Kommunikationsstrategie/Ausgeschlossene_Bedarfstraeger", head=dict(type="person_group", title="Versicherer und Datenhändler", kind="excluded_need_owner", subkind="influencer"), links={},
      body="Sie wüssten gern, wer wann wie schnell gefahren ist. Die Fuhrpark-App bedient diesen Wunsch nicht: Die Fahrtdaten dienen allein dem Kurierdienst, und nichts davon wird weitergegeben oder verkauft.",
      en=dict(title="Insurers and data brokers", body="They would like to know who drove how fast and when. The fleet app does not serve this wish: the trip data serve the courier service alone, and none of it is passed on or sold.")),
 dict(folder="de/Kommunikationsstrategie/Indirekte_Bedarfstraeger", head=dict(type="person_group", title="Einkauf des Kurierdienstes", kind="indirect_need_owner", subkind="buyer", priority=3), links={"has_need": ["replacement", "reserve"], "has_motive": [1143]},
      body="Eine Person kauft die Geräte und schließt die Verträge mit Lieferanten. Sie nutzt die Fuhrpark-App nicht selbst. Sie achtet auf Laufzeit, Preis und darauf, dass sich ein Vertrag kündigen lässt.",
      en=dict(title="Purchasing of the courier service", body="One person buys the devices and makes the contracts with suppliers. They do not use the fleet app themselves. They look at the term, the price and whether a contract can be cancelled.")),
 dict(folder="de/Kommunikationsstrategie/Bedarfe", head=dict(type="need", title="Eine fertige Texterkennung in die App einbauen", kind="requirement_need", subkind="oem"), links={},
      body="Die Agentur Rautenfink Digital baut die Texterkennung für Strafzettel nicht selbst. Sie braucht einen fertigen Baustein, der Teil ihrer App wird und den der Kurierdienst nicht gesondert bemerkt.",
      en=dict(title="Build a ready text recognition into the app", body="The agency Rautenfink Digital does not build the text recognition for penalty tickets itself. It needs a ready component that becomes part of its app and that the courier service does not notice separately.")),
 dict(folder="de/Kommunikationsstrategie/Bedarfe", head=dict(type="need", title="Ein kaputtes Diensthandy ersetzen", kind="requirement_need", subkind="replacement"), links={},
      body="Fällt ein Handy vom Armaturenbrett, braucht die fahrende Person am selben Tag ein neues, auf dem die Fuhrpark-App ohne neue Einrichtung läuft.",
      en=dict(title="Replace a broken work phone", body="If a phone falls off the dashboard, the driver needs a new one on the same day, on which the fleet app runs without a new set-up.")),
 dict(folder="de/Kommunikationsstrategie/Bedarfe", head=dict(type="need", title="Ein Ersatzhandy im Büro bereithalten", kind="requirement_need", subkind="reserve"), links={},
      body="Die Disposition will zwei geladene Handys auf Vorrat haben, damit eine Schicht nicht ausfällt, wenn ein Gerät streikt.",
      en=dict(title="Keep a spare phone in the office", body="Dispatch wants two charged phones in stock, so that no shift is lost when a device fails.")),
 dict(folder="de/Corporate_Identity/Grundelemente", head=dict(type="design_element", title="Bleifuß-Orange"), links={},
      body="Die Akzentfarbe der Marke: das Orange von Logo, aktivem Reiter in der App und Streifen am Fahrzeug. Ihre Farbwerte stehen in der Farbpalette auf der Seite „Logo, Farben und Schrift“, ihr Einsatz folgt RQ#1790.",
      en=dict(title="Bleifuß orange", body="The accent colour of the brand: the orange of the logo, of the active tab in the app and of the stripe on the vehicle. Its colour values are in the palette on the page “Logo, colours and typeface”; RQ#1790 says how it is used.")),
]
# Links that name a subkind stand for the number of that new need.
# Changes of existing elements: has_need [oem] on PE#1896 (Projektteam), and the classification:
SUBKINDS = {1040: "definition_of_done", 1041: "definition_of_ready"}
# related_to: the new offline requirement (higher number) is built together with an existing requirement of the handover.
