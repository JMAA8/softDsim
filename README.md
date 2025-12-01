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
