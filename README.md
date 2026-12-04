# SuQuelMobile — guida di avvio

Questa guida riassume come creare da zero la struttura Django attuale su Windows o Linux e quali passaggi servono per arrivare al login dei dipendenti.

## Stato attuale

- Python 3.15.2 e Django 6.1.4 sono configurati nell'ambiente virtuale `.venv/`.
- `manage.py` e il package Django `config/` sono nella root.
- L'app `accounts/` è stata creata e registrata in `INSTALLED_APPS`.
- `templates/` e `static/` sono configurate in `config/settings.py`.
- Bootstrap CSS è in `static/vendor/bootstrap/css/bootstrap.min.css`.
- `templates/base.html` carica Bootstrap; `templates/registration/login.html` è ancora uno scheletro vuoto.
- Il modello dipendente, la view di login e gli URL applicativi non sono ancora implementati.
- Non sono state eseguite migrazioni e `db.sqlite3` non è ancora stato creato.
- Git è inizializzato nella root e contiene già il commit iniziale.

## 1. Prerequisiti su una macchina nuova

Installare Python 3.15 e Git. Verificare che il terminale trovi Python:

```text
python --version
```

Su Windows si può usare anche il launcher `py`.

## 2. Creare la root e l'ambiente virtuale

### Windows — PowerShell

```powershell
mkdir SuQueLmobile
cd SuQueLmobile
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django==6.1.4
```

### Linux

```bash
mkdir -p SuQueLmobile
cd SuQueLmobile
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Django==6.1.4
```

L'ambiente virtuale tiene i pacchetti Python del progetto separati dagli altri progetti. Per registrarli:

```bash
python -m pip freeze > requirements.txt
```

Su Windows, `python` nel comando sopra funziona dopo aver attivato `.venv`.

## 3. Generare lo scheletro Django

Eseguire questi comandi dalla root, con `.venv` attivo:

```bash
django-admin startproject config .
python manage.py startapp accounts
```

Il punto in `startproject config .` dice a Django di mettere `manage.py` nella cartella corrente e il package `config/` al suo interno.

## 4. Creare le cartelle per HTML e CSS

### Windows — PowerShell

```powershell
New-Item -ItemType Directory -Force -Path templates\registration, static\css, static\vendor\bootstrap\css
```

### Linux

```bash
mkdir -p templates/registration static/css static/vendor/bootstrap/css
```

I template HTML vanno in `templates/`; CSS, Bootstrap, JavaScript e immagini del progetto vanno in `static/`.

## 5. Aggiungere Bootstrap

Scaricare la versione compilata di Bootstrap 5.3 e copiare il file `bootstrap.min.css` in:

```text
static/vendor/bootstrap/css/bootstrap.min.css
```

Bootstrap non si installa con `pip`. Il collegamento già predisposto in `templates/base.html` usa il template tag `{% static %}` per puntare al file locale. Per le schermate semplici di login non occorre includere JavaScript.

## 6. Impostazioni Django

In `config/settings.py` verificare queste impostazioni:

- `accounts.apps.AccountsConfig` dentro `INSTALLED_APPS`;
- `TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']`;
- `STATIC_URL = 'static/'`;
- `STATICFILES_DIRS = [BASE_DIR / 'static']`.

`requirements.txt` permette di ricreare l'ambiente su un'altra macchina:

```bash
python -m pip install -r requirements.txt
```

## 7. Come saranno organizzati gli URL del login

In Django un URL ha un **percorso** visibile nel browser e un **nome** usato dal codice. Per esempio:

```python
path('login/', ..., name='login')
```

`login/` è il percorso; `login` è il nome. Se `config/urls.py` include gli URL di `accounts` sotto il prefisso `accounts/`, il percorso completo diventa `/accounts/login/`. Nei template si usa il nome, per esempio `{% url 'accounts:login' %}`, così il codice non deve ripetere il percorso.

Gli URL di login e logout verranno definiti in `accounts/urls.py` e inclusi da `config/urls.py`. La pagina iniziale `/` dovrà richiedere l'accesso e reindirizzare al login chi non è autenticato.

## 8. Modello dipendente e prima migrazione

Prima di creare le tabelle, definire il modello `Employee` in `accounts/models.py` e impostare `AUTH_USER_MODEL` in `config/settings.py`. Questa scelta va fatta prima della prima migrazione.

Poi, dalla root:

```bash
python manage.py makemigrations accounts
python manage.py migrate
python manage.py createsuperuser
```

`makemigrations` genera i file che descrivono le modifiche ai modelli. `migrate` applica tali modifiche al database e crea le tabelle. `createsuperuser` crea un primo account tecnico: le password vengono gestite dal sistema di autenticazione di Django, non salvate in chiaro.

Per un software interno non serve una registrazione pubblica: gli account dei dipendenti vengono creati da chi gestisce il sistema o dall'area amministrativa.

## 9. Avviare il server locale

```bash
python manage.py runserver
```

Aprire <http://127.0.0.1:8000/> nel browser. In questo momento gli URL applicativi e il login sono ancora da implementare.

## 10. Git

Inizializzare Git dalla root dopo aver creato `.gitignore`, così `.venv/`, `db.sqlite3`, `.env` e i file temporanei non vengono aggiunti al repository. In questa root Git è già inizializzato e il commit iniziale è già presente.
