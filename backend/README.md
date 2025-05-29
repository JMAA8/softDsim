# Backend

## Python

Eine Installation von [Python 3.10](https://www.python.org/downloads/) ist notwendig. Falls auf dem System verschiedene Python Projekte vorhanden sind, ist es sinnvoll für das *SoftDSim* Projekt ein eigenes Python Environment (siehe [venv](https://docs.python.org/3/library/venv.html) oder [virtualenv](https://pypi.org/project/virtualenv/)) anzulegen.


## Requirements installieren

Die nötigen Pythonabhängigkeiten bzw. zu installierende Bibliotheken befinden sich als `requirements.txt` im *backend* Verzeichnis des Projekts.

Die Installation aller benötigter Bibliotheken geschieht mittels `pip` über den Befehl:

```bash
pip install -r requirements.txt
```
Eines der Requirments ist `mysqlclient`, dieses benötigt einen mysql-cleint auf dem lokalen System. 
[Auf der pypi Seite von mysqlclient]( https://pypi.org/project/mysqlclient/) findet sich dazu eine erklärung. 


## Datenbank

Die Datenbank, die von der Webanwendung genutzt wird, ist die SQL Datenbank [mariaDB](https://mariadb.org/). Die Datenbank läuft nicht zwingender Weise auf demselben Server wie das Backend, sondern ist extern angebunden. Für die Entwicklung ist es erforderlich, dass Entwickler eine eigene Datenbank anbinden. Es gibt mehrere Möglichkeiten, diese zu tun.

### Docker

Siehe die Dokumantation zur [Docker-Installation](https://softdsim-docs.readthedocs.io/en/latest/documentation/docker_deployment.html) für eine einfache Installation der Datenbank mit Docker. Diese ist die empfohlene Variante, da sie am einfachsten zu installieren ist und keine weiteren Abhängigkeiten benötigt.

#### TLDR: Docker-Compose

Um die Datenbank mit Docker Compose schnell zu starten, kann Docker Compose genutzt werden. Dazu führe im *root* Verzeichnis des Projekts den Befehl aus:

```bash
docker compose -f docker/docker-compose.yml up -d maria_application_db mongo_template_db
```

## Projekt Konfiguration

Die Environment Variablen enthalten wichtige Informationen über die lokale Konfiguration. Sie werden in der Datei `.env` im *root* Verzeichnis des Projekts definiert. Zu setzen sind:

- `SECRET_KEY` Dies ist der Schlüssel, den Django zu Verschlüsselung nutzt. Dieser kann frei definiert werden und kann z. B. mit [djecrety.ir](https://djecrety.ir/) generiert werden.
- `DATABASE_NAME` Der Name der Datenbank, die Django in der mariaDB erstellt. Muss identisch sein zum DB Namen der in der docker-compose angegeben wurde (im develop-Branch ist das `maria_application_db`). 
- `DATABASE_HOST` Den Host der Datenbank. Dieser ist essenziell und hängt von der Konfiguration der Datenbank ab. Wird zur Entwicklung wir die Datenbank auf dem localhost gehostet (zb mit Docker), dann ist der Host `127.0.0.1`. Bei einer Cloud gehosteten Datenbank kann der Host über das Cloud-Dashboard eingesehen werden.
- `DATABASE_PORT` Der Port, auf dem die Datenbank läuft. MongoDB sollte i.d.R. auf dem Port `3306` laufen. Läuft die DB auf eine Cloud-Datenbank, dessen URI keinen Port enthält, dann muss diese Variable weggelassen werden.
- `DATABASE_USER` Der Username des Datenbank-Users. Bei der Nutztung von der docker-compose Datei ist dies der dort unter `MYSQL_USER` angegebene Name (deafult ist `demo`). Bei einer Cloud Datenbank muss auf Atlas ein User erzeugt werden und der name dann hier eingetragen werden.
- `DATABASE_PASS` Das Passwort des Datenbank-Users. Bei der Nutztung von der docker-compose Datei ist dies der dort unter `MYSQL_PASSWORD` angegebene Passwort (deafult ist `demo`)`

Dies wäre eine beispielhafte `.env` Datei, wenn die MongoDB mit docker compose erzeugt wurde.

```env
SECRET_KEY=ea2n+r$^@4px1c4gqim+l^m=@ew04hc-lupx^c&p(fy48)ma=0
DATABASE_NAME=maria_application_db
DATABASE_HOST=127.0.0.1
DATABASE_PORT=3306
DATABASE_USER=demo
DATABASE_PASS=demo
```

## Erstes Starten der Webanwendung

Zum Starten der Anwendung wird der Befehl

```bash
python manage.py runserver
```

> Achtung: In dieser Readme werden alle python Aufrufe mit dem Befehl `python` beschreiben. Je nach der Python Konfiguration auf deinem System muss dies nicht so sein, häufig verwenden MacOS oder Linux Systeme den Alias `python3`

Dann wird die Webanwendung lokal gehostet und ist unter http://127.0.0.1:8000/ zu erreichen.

Die Adresse kann im Browser geöffnet werden, dort wird nun die Login-Seite angezeigt. Um einen ersten (Super-)Nutzer zu erstellen, muss zurück in das Terminal (Eingabeaufforderung) gewechselt werden. Vor dem ersten Gebrauch muss die Datenbank, für die Speicherung von Nutzern, initialisiert werden. Dies geschieht über die zwei Befehle:

```bash
python manage.py makemigrations
python manage.py migrate
```

Danach kann ein Superuser (Nutzer mit Admin-Rechten) mit dem Befehl

```bash
python manage.py createsuperuser
```

erstellt werden. Der definierten Username und das Passwort können zur Anmeldung auf der Loginseite der Webapplikation genutzt werden.