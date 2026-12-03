# PC-320 · Können Messergebnisse für alle Beobachter zugleich wirklich sein?

**Für ein endliches, vorgegebenes Experiment ist das möglich, wenn man der relationalen Quantenmechanik eine kontextabhängige Regel für tatsächliche Ereignisse hinzufügt.** Der äußere Beobachter kann das gesamte Labor weiterhin unitär beschreiben. Eine intakte Aufzeichnung liefert bei jedem späteren Vergleich denselben Wert. Die Zusatzregel legt außerdem fest, wie ein früherer Wert mit einer späteren Messung zusammenhängt, die seine Aufzeichnung löscht. Fordert man zusätzlich, dass freie Entscheidungen in einem entfernten Labor selbst diese nachträglich unzugänglichen gemeinsamen Wahrscheinlichkeiten unverändert lassen, entsteht ein Widerspruch mit der Quantenmechanik.

Das sind Aussagen unter unterschiedlichen, ausdrücklich genannten Voraussetzungen. Die ursprüngliche Theorie enthält keine Regel, die zwischen den möglichen versteckten Ereignisgeschichten auswählt. Die Konstruktion legt fest, welche Wechselwirkungen und welche physisch realisierten Speicher zum Experiment gehören. Eine fundamentale relativistische Dynamik, die Ort, Zeitpunkt und Basis aller Ereignisse selbst bestimmt, ist weiter offen. [Ereignismodell](history.md) · [Drei-Labor-Test](nogo.md)

| Was im Experiment verlangt wird | Ergebnis |
|---|---|
| Eine Person liest den unveränderten Speicher einer anderen. | Der frühere und der später gelesene Wert stimmen mit Wahrscheinlichkeit eins überein, auch bei verschränkten Laboren. Eine außerhalb des Labors erhaltene Kopie verändert den späteren Interferenzversuch. [Speicher, Kopien und Löschung](history.md) |
| Der frühere Wert ist ein gewöhnliches, unabhängig auslesbares Ergebnis eines Quantenmessgeräts. | Aus der vollständigen Tabelle der Lesefehler lässt sich der kleinstmögliche Einfluss auf das kohärente Labor exakt berechnen. Bei einem zu 99 % richtigen binären Wert beträgt der minimale Kanalabstand 0,40050. Ein geeigneter äußerer Test kann also eine Änderung seiner Ergebniswahrscheinlichkeit um mindestens 40,05 Prozentpunkte sehen. [Beweis und fünf direkte Optimierungen](instrument.md) |
| Man will auch nach dem Löschen frühere und spätere Werte für jede Präparation gemeinsam beschreiben. | Für zwei rechtwinklige scharfe Qubit-Messungen müssen zwei experimentell ununterscheidbare Präparationen versteckte gemeinsame Verteilungen haben, deren statistischer Abstand mindestens √2−1 beträgt. Eine explizite Regel erreicht diese Grenze. [Scharfe Präparationsgrenze](preparations.md) |
| Drei räumlich getrennte Labore sollen frühere Werte unabhängig von den entfernten freien Entscheidungen respektieren. | Für den angegebenen GHZ-Test ist der größte zulässige Messwert 2. Die Quantenmechanik sagt 4 voraus. Selbst mit verringerter Sichtbarkeit bleibt der Widerspruch bestehen, solange sie größer als 1/2 ist. Das Modell bestimmt exakt, bei welchen gemeinsamen historischen Wahrscheinlichkeiten die Ortsunabhängigkeit scheitern muss. [Annahmen und Rechenprobe](nogo.md) |
| Mehrere Teilsysteme sollen als ein einziger Beobachter gemeinsam berichten. | Ein Test mit positiven Matrizen entscheidet, ob die Berichte zusammenpassen. Drei Beispiele mit Sichtbarkeit 2/3 passen paarweise, aber nicht als Dreiergruppe. Das betrifft alternativ gewonnene Berichte. Sind die drei Speicher tatsächlich gleichzeitig und ungestört lesbar, liefert ihre gemeinsame Auslesung die geforderte Verteilung. [Kriterium für zusammengesetzte Beobachter](perspectives.md) |

Die Untersuchung ist ein theoretischer Beitrag mit nachgerechneten endlichen Beispielen. Das Protokoll nennt frühere Resultate und trennt die jeweils geprüften Annahmen voneinander. [Offizielle Aufgabenstellung](https://openrsi.foundation/openrsi-physics/#commons/p/PC-320) · [Adlam und Rovelli](https://arxiv.org/abs/2203.13342) · [Adlams Diskussion der Vollständigkeit von 2026](https://arxiv.org/html/2604.12094v2#S3.SS2) · [Markiewicz und Żukowski](https://arxiv.org/abs/2312.07056)

## Reproduktion

Vom Projektordner aus laufen die drei folgenden Prüfungen mit Python 3 ohne Zusatzpakete.

~~~sh
python3 -I verify_history.py
python3 -I verify_nogo.py
python3 -I verify_perspectives.py
~~~

Die weiteren Programme verwenden numerische Bibliotheken. Mit diesen Befehlen erzeugt man bei Bedarf eine eigene Python-Umgebung, installiert die Pakete darin und startet die Prüfungen.

~~~sh
python3 -m venv .venv-pc320
.venv-pc320/bin/python -m pip install numpy scipy cvxpy clarabel
.venv-pc320/bin/python -I verify_instrument.py
.venv-pc320/bin/python -I verify_preparations.py
~~~

[Protokoll der Ereignisgeschichte](history_output.txt) · [GHZ-Test](nogo_output.txt) · [Zusammengesetzte Beobachter](perspectives_output.txt) · [Quantenmessgeräte](instrument_output.txt) · [Präparationsvergleich](preparations_output.txt) · [Arbeitsprotokoll](log.md)
