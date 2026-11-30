VORLAGE DIESER FASSUNG
=====================

Verwendet wurde die vom Nutzer hochgeladene main.tex aus
OneDrive_1_20.10.2026.zip mit dem zugehörigen FHV-Logo.
Die Originaldatei und ihr Beispiel-PDF liegen unverändert unter
verification/Vorlage_original_main.tex und Vorlage_original_main.pdf.
Sie sind Format- und Strukturreferenzen, keine Ergebnisse der hier
ausgewerteten Versuche.

Übernommen: KOMA-Script scrreprt, A4, 12 pt, zweiseitiger Satz,
8 mm Bindeverlust, ursprünglicher Deckblattaufbau und FHV-Logo,
Kapitelgestaltung, Inhalts-, Tabellen- und Abbildungsverzeichnis.
Die vereinbarte Gliederung nach Messverfahren bleibt erhalten.

Die fachlichen Inhalte stammen aus der vollständig geprüften Version 8.
Breite Tabellen wurden für die Vorlagenbreite angepasst; Messwerte und
Probenzuordnungen bleiben unverändert. Kurze Verzeichniseinträge ergänzen
die vollständigen Bild- und Tabellenunterschriften im Text.

Die Computer-Modern-Schriften der Vorlage bleiben erhalten. Technische
Ergänzungen sind Pakete für die vorhandenen Tabellen und Quellenkennungen; hyperref wird
über pdfx geladen und danach konfiguriert. main.xmpdata enthält die
Metadaten. Die PDF/A-Paketoption der Vorlage ist erhalten; es wird keine
separate externe PDF/A-Konformitätsprüfung behauptet.

WERKSTOFFKUNDE — LABORBERICHT, VERSION 9 — FHV-VORLAGE
======================================

Dieses Projekt enthält den überarbeiteten Bericht und nachvollziehbare
Auswertungsunterlagen. Die Kapitel sind nach Messverfahren gegliedert:
Metallografische Probenpräparation, Zugversuch, Härteprüfung, Lichtmikroskopie,
Funkenspektrometrie (OES) und Röntgenfluoreszenzanalyse (RFA/XRF).
Übergreifender Werkstoffvergleich und Fazit folgen als eigene Kapitel.
Einzelne Proben können in mehreren Kapiteln vorkommen; ihre Zuordnung ist
anhand der dokumentierten Kennzeichnungen und Quellen zu prüfen.

1. PDF ERZEUGEN
---------------

VS Code auf diesem Rechner:
Den gesamten Projektordner in VS Code öffnen, main.tex auswählen und mit
Strg+Alt+B bauen (LaTeX Workshop). Die Projekteinstellungen unter
.vscode/settings.json verwenden pdfLaTeX aus der installierten MiKTeX-
Distribution. latexmk wiederholt den Lauf bei Bedarf automatisch.
Das Ergebnis ist main.pdf direkt im Projektordner; Strg+Alt+V öffnet die
PDF-Vorschau. Diese Datei wird bei jedem erforderlichen Build aktualisiert.
Hilfsdateien liegen getrennt im Ordner build/.
Fehlende LaTeX-Pakete werden beim Build durch MiKTeX nachinstalliert.
Die Compilerpfade gelten für die lokale Installation dieses Rechners.

Manueller Build auf anderen Rechnern:
Voraussetzung ist eine übliche aktuelle TeX-Distribution, beispielsweise
TeX Live oder MiKTeX, mit deutscher Sprachunterstützung und eingebetteten Computer-Modern-Schriften.
Einmal in das Verzeichnis wechseln, das main.tex enthält, dann ausführen:

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

Der zweite Lauf aktualisiert Inhaltsverzeichnis und Querverweise. Falls
LaTeX nach einer Änderung einen weiteren Lauf verlangt, diesen wiederholen.
Das Ergebnis heißt main.pdf. Die mitgelieferten Abbildungen genügen für die
Kompilation; Python ist dafür nicht erforderlich. Eine Internetverbindung
ist bei vollständig installierten LaTeX-Paketen ebenfalls nicht erforderlich.

Verwendete Pakete sind unter anderem babel mit ngerman, fontenc/inputenc,
scrreprt, siunitx, pdfx, graphicx, booktabs, amsmath, geometry, hyperref, array, float,
longtable, tabularx, caption, subcaption, csquotes, acronym, eurosym und placeins. Maßgeblich ist
die Präambel von main.tex. Fehlende Pakete über die TeX-Distribution ergänzen.

2. PROJEKTORDNER
---------------

main.tex
    Hauptdatei des Berichts. Die Abschnittsdateien in sections/ gehören
    zum LaTeX-Projekt und müssen mitgeführt werden.

figures/
    Im Bericht verwendete Fotos, Bildausschnitte, Messgrafiken und
    Auswertungsabbildungen. Die neu dargestellten Zugkurven liegen als
    PDF und PNG vor. Dateien mit "originalausschnitt" im Namen zeigen
    den unveränderten Grafikausschnitt aus dem zugehörigen Original-PDF.

tables/
    Ausgelagerte LaTeX-Tabellen, insbesondere für
    die chemischen Analysen. Sie werden über main.tex eingebunden.

data/
    Maschinenlesbare Abschriften und Auswertungsdaten,
    etwa OES-/XRF-Tabellen. Die CSV-Dateien zug_P1_grafikpunkte.csv,
    zug_P2_grafikpunkte.csv und zug_P3_grafikpunkte.csv enthalten
    extrahierte Grafikpunkte; siehe die wichtige Abgrenzung in Abschnitt 4.

source_reports/
    Unveränderte Originalprüfberichte, unter stabilen Quellenkennungen
    abgelegt. Für die portable Zugkurvenauswertung enthalten:

    Z-060.pdf  = "zu p2 milchig.pdf"; P2 mit alter P1-Ergebniszeile.
    Z-061.pdf  = "zug p1.pdf"; P1.
    Z-062.pdf  = "zug p3 nicht p1 wie es drin steht.pdf";
                 P3 mit alter P2-Ergebniszeile.

    Die Dateinamen im Originalexport und dessen Serienbezeichnung sind
    nicht überall identisch mit der endgültigen Probenzuordnung.

verification/
    Prüfnachweise, Bildaudit, Quellenzuordnung
    und weitere Dokumentation der Kontrolle. Einträge mit Videostichproben
    dokumentieren die tatsächlich geprüften Zeitpunkte und behaupten
    keine lückenlose Bild-für-Bild-Auswertung eines längeren Videos.

scripts/
    Reproduzierbare Auswertungsskripte. extract_zug_curves.py liest
    ausschließlich die drei oben genannten Originalprüfberichte und
    erzeugt getrennte Diagramme, Originalausschnitte, Grafikpunkt-CSV
    sowie die zugehörigen Metadaten.

3. ZUGDIAGRAMME ERNEUT ERZEUGEN
-----------------------------

Erforderlich: Python 3 mit PyMuPDF, numpy und matplotlib. Bei Bedarf in
einer eigenen Python-Umgebung installieren:

    python -m pip install pymupdf numpy matplotlib

Aus dem Projektverzeichnis ausführen:

    python scripts/extract_zug_curves.py

Die Standardpfade werden relativ zum Speicherort des Skripts bestimmt;
das Projekt kann daher verschoben oder auf einen anderen Rechner kopiert
werden. Es werden keine absoluten Pfade aus der Arbeitsumgebung benötigt.
Neue Diagramme und Originalausschnitte werden in figures/ geschrieben,
Grafikpunkt-CSV und Metadaten in data/. Bestehende gleichnamige Ausgaben
werden ersetzt. Die Original-PDFs bleiben unverändert.

Alternative Ein- und Ausgabeordner lassen sich angeben, beispielsweise:

    python scripts/extract_zug_curves.py --source-dir source_reports --figure-dir neue_figuren --data-dir neue_daten

Das Skript prüft die SHA-256-Prüfsummen der drei Original-PDFs. Seine
Farbauswahl und Achsentransformation gelten genau für diese geprüften
Dateien. Wird eine andere PDF-Version eingesetzt, müssen diese Parameter
zuerst anhand ihrer tatsächlichen Achsen und Kurven geprüft werden.

4. WAS DIE ZUGDATEN BEDEUTEN
---------------------------

Die Kurven wurden aus den tatsächlich vorhandenen Vektorpfaden der
Original-PDFs extrahiert, getrennt und neu skaliert. Ihre Grafikpunkte
sind KEINE ursprünglichen Messwertreihen der Prüfmaschine. Auflösung,
Rundung und stufenförmige Liniensegmente des PDF-Exports bleiben erhalten.
Das Skript glättet die Verläufe nicht und ergänzt keine erfundenen Punkte.
P1 und P3 dürfen daher nicht allein wegen der sichtbaren Stufen als
ruckartig geprüft oder stufenweise verformt interpretiert werden.

Die CSV-Spalten bedeuten:

    pdf_path_index             Index des gezeichneten PDF-Pfads
    point_index                Reihenfolge innerhalb dieses Pfads
    pdf_x_pt, pdf_y_pt          Originalkoordinaten in PDF-Punkten
    software_dehnung_percent   Umgerechnete Koordinate der Prozentachse
    force_N                    Umgerechnete Koordinate der Kraftachse

"software_dehnung_percent" übernimmt die Achse "Dehnung [%]" aus dem
Softwareexport. Sie ist keine unabhängig bestimmte lokale Probendehnung.
Die separat tabellierten Delta-L-Werte in den Originalberichten haben
dagegen die Einheit Millimeter. Diese Größen dürfen nicht verwechselt
oder ohne dokumentierte Messlänge ineinander umgerechnet werden.

Für Zahlenwerte haben die Original-Ergebnistabellen Vorrang vor Maxima,
die aus den Grafikpunkten berechnet werden. So sind die protokollierten
Höchstkräfte P1 = 321 N, P2 = 2010 N und P3 = 2130 N. Geringfügige
Abweichungen digitalisierter Grafikmaxima entstehen aus der endlichen
Genauigkeit des exportierten Diagramms.

Die tatsächlichen Prüfgeschwindigkeiten sind P1 = 2 mm/min,
P2 = 100 mm/min und P3 = 2 mm/min. 20 mm/min bezeichnet lediglich
die Geschwindigkeit zum Anfahren der Vorkraft von 1 N.

Die Statistiken mit n = 2 in den P2-/P3-Exporten enthalten jeweils
Ergebnisse verschiedener Proben. Sie sind keine Wiederholungsstatistik
eines einzelnen Materials und dürfen nicht dafür verwendet werden.

5. AUSDRÜCKLICHE ANNAHMEN UND GRENZEN
-----------------------------------

Für die Spannungsabschätzung wird ausdrücklich angenommen, dass alle
drei Zugproben näherungsweise denselben Anfangsquerschnitt besitzen:

    Breite b0 = 16,13 mm
    Dicke  a0 =  2,52 mm
    A0 = 40,6476 mm², gerundet 40,65 mm²

Diese gemeinsame Geometrie ist eine vereinbarte Auswerteannahme.
P2 und P3 wurden nicht einzeln vermessen. Die Breite von P1 ist im Foto
ablesbar. Die Dickenanzeige von 2,52 mm ist auf einem weiteren Foto
neben P1 sichtbar, ohne dass der Messkontakt im selben Bild festgehalten
wurde. Die Software enthält gerundete Eingaben von 16,1 × 2,5 mm.

Aus dem angenommenen Querschnitt und den protokollierten Höchstkräften
folgen angenäherte maximale Spannungen von 7,9 / 49,5 / 52,4 MPa
für P1 / P2 / P3. Dies sind keine unabhängig normgerecht bestimmten
Kennwerte der unbekannten Materialchargen.

Etwa 20 °C und 50 % relative Luftfeuchtigkeit sind ebenfalls
Auswerteannahmen, keine gemessenen Klimawerte. Die Folie auf P3,
der angeschmorte Bereich von P1, unterschiedliche Prüfgeschwindigkeiten
und fehlende Wiederholungsprüfungen sind bei Vergleichen zu beachten.

Herstellerdatenblätter und die fotografierten Handbuchtabellen liefern
Vergleichswerte beziehungsweise Vergleichsmerkmale. Die daraus
abgeleiteten Materialkandidaten sind begründete Hypothesen. Ein
Kennwertvergleich allein beweist die Identität einer Probe nicht.

6. NACHVOLLZIEHBARKEIT
---------------------

Quellenkennungen im Bericht verweisen auf die zugehörigen Originale
beziehungsweise das Quellenregister. Beobachtung, dokumentierter
Messwert, berechneter Wert und zusätzliche Annahme sind getrennt zu
lesen. Der Bericht erläutert auch widersprüchliche Dateinamen und
Beschriftungen. Bei einer späteren Korrektur der Probenzuordnung sollten
Text, Ergebnistabellen, Bildunterschriften und Daten gemeinsam geprüft
werden.

Das LaTeX-Projekt verwendet relative Verweise. Für die Weitergabe oder
Archivierung daher den vollständigen Projektordner mit seinen
Unterordnern erhalten; main.tex allein reicht nicht aus.

7. WEITERE AUSWERTUNGEN
----------------------

python scripts/make_tables.py
    Erzeugt die OES-/XRF-Tabellen und CSV-Abschriften aus den geprüften
    JSON-Datensätzen in data/. Nur Python-Standardbibliothek erforderlich.

python scripts/measure_mikro.py
    Erzeugt die beispielhaften Mikroskopie-Messbilder und Messdatentabellen
    aus den mitgelieferten Original-PNGs in source_images/. Benötigt Pillow.
    Die Messpunkte wurden bewusst manuell ausgewählt. Das Skript segmentiert
    keine Körner und berechnet keine repräsentative mittlere Korngröße.

source_images/
    Enthält die sechs für die Mikroskopieauswertung verwendeten Original-PNGs,
    die elf aus der XRF-Präsentation extrahierten nativen Bildschirmbilder
    und die Zeugnisabbildung.

verification/Bildpruefung_V8.pdf
    Vollständiges separates Prüfprotokoll, einschließlich Umsetzung der
    elf inhaltlichen Kommentare aus der früheren PDF.

Die benötigten Abbildungen und Tabellen sind fertig enthalten; diese Skripte
müssen zum Kompilieren des Berichts nicht ausgeführt werden.
