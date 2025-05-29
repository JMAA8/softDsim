# softDsim

IT Project Management Simulation Web Application

[Dokumentation](https://softdsim-docs.readthedocs.io)

## Abstract

Die SoftDSim ist eine Django-basierte Web-Anwendung zur Simulation von Projektmanagement-Szenarios für den Einsatz im Modul Project Management an der [Frankfurt University of Applied Sciences](https://www.frankfurt-university.de/). Dozenten  können innerhalb der Web-Anwendung Szenarios mit belieben Inhalten definieren, welche dann von Studierenden simuliert werden. Die Studierenden nehmen dabei die Rolle eines Projektmanagers ein und müssen verschiedene Entscheidungen treffen. Beispielhaft genannte Entscheidungen sind *Projektmanagementmethode*, *Anzahl und Erfahrungsniveau der Teammitglieder* oder *Anzahl der Meetings*. Alle Simulationen werden in einer gemeinsamen Datenbank gespeichert. Diese kann vom Dozenten eingesehen werden, sodass die Leistungen der Studierenden evaluiert werden kann.

## Aufsetzen des Projekts

### Empfohlen: Docker

Das Projekt kann am einfachsten mit Docker aufgesetzt werden. Dazu wird ein Docker-Compose-File mitgeliefert, welches die notwendigen Services (Backend, Frontend, Datenbank) konfiguriert und startet.
Siehe dazu die [Docker-Dokumentation](https://softdsim-docs.readthedocs.io/en/latest/documentation/docker_deployment.html).

TLDR:
```bash
docker compose -f docker/docker-compose.yml up -d
```

### Backend & Datenbank

Siehe dazu die [README-Datei](backend/README.md) im Ordner `backend/`.

### Frontend

Siehe dazu die [README-Datei](frontend/README.md) im Ordner `frontend/`.


### Erstellen eines Scenarios

Um ein Scenario zu erstellen, muss dieses in `app/scripts/scenarios/` als eine `.yml` Datei definiert sein. Dann kann mit dem Befehl:

```bash
python manage.py runscript scenario_studio -v2 --script-args <name-der-datei>.yml
```

das Sceanrio erstellt werden. Würde also die Datei `app/scripts/scenarios/test_sc.yml`, eine Scenario-Definition enthählten (siehe Doku), könnte mit dem Befehl:

```bash
python manage.py runscript scenario_studio -v2 --script-args test_sc.yml
```

dieses erstellt werden.

## Entwicklungsworkflow

Für jedes geplante Feature, für jeden Bug, jede Idee etc. wird ein Issue angelegt und idealerweise direkt dem zugehörigen Projekt-Board zugewiesen. Die Liste der Issues ist das Backlog. Issues sollten möglichst kleinteilig geplant werden, sodass ein Issue in kurzer Zeit (wenige Stunden bis 2 Tage) erledigbar ist.^^^

### Branches

Jedes Feature wird in einem eigenen Branch bearbeitet. Das Namensschema ist wie folgt:

```
type/issuenr-kurze-beschreibung
```

wobei ```issuenr``` die Ticketnummer des Issues ist und ```type``` eines von ```feature``` (Implementierung eines neuen Features), ```fix``` (Beheben eines Bugs/Fehlers), ```refactor``` (Umschreiben des Codes ohne neue Funktionalität) oder ```task``` (Alle anderen Arbeiten) ist.  Beispiel:

```
feature/127-Adding-api-delete-endpoint
```

Wäre der passende Branchname für die Implementierung eines Features, dessen Issue die Ticketnummer 127 hat und dessen Inhalt das Hinzufügen eines API Endpoints zum Löschen von Elementen ist.

### Commits

Die Commit-Messages in einen Branch müssen ebenfalls die Issue-Nummer enthalten und haben folgendes Schema:

```
type: #issuenr Kurze Beschreibung

Und optional eine längere Erklärung nach einer Leerzeile.
```

Wichtig ist das Symbol ```#```, da dann der Commit automatisch durch GitHub zum Issue zugeteilt wird. Beispiel commit message: 

```
fix: #71 Removed python path from config
```

### Pull Requests

Sobald ein Issue gelöst wurde, wird ein Pull Request zum Mergen des Branches in den *develop* Branch erstellt. Der PR muss dann mindestens ein Approval bekommen und die Tests bestehen, um dann gemergt zu werden.