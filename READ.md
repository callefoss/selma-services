# Selma Services

## Prerequisites

Before you begin, ensure you have the following prerequisites installed on your system:

1. [Python 3.10.x](https://www.python.org/downloads/release) (or later but 3.10 is recommended): Make sure Python is correctly installed and added to your system's PATH.

2. [Visual Studio Code](https://code.visualstudio.com/download): Ensure you have VS Code installed or [PyCharm](https://www.jetbrains.com/pycharm/download/?section=mac) and update to the latest version

3. **Google Cloud Account**: You must have a Google Cloud account. If you don't have one, sign up [here](https://cloud.google.com/).

4. **Google Cloud SDK**: Install the [Google Cloud SDK](https://cloud.google.com/sdk) on your local machine.

5. Initialise Google Cloud on your local machine (`gcloud init`) and add the project id to the config
   ```bash

   gcloud config set project meta-imagery-408610
 
   ```
   Replace 'your-project-id' with your actual Project ID
6. Or update
   ```bash
   gcloud auth application-default set-quota-project meta-imagery-408610
   gcloud config set project meta-imagery-408610
   ```


## Project Setup

1. **Clone the Repository**:
```bash

git clone git@github.com:LuminyAI/luminy_cr.git
cd luminy_cr

```

2. **Create a Virtual Environment** (optional but recommended):

   ```bash

   python -m venv venv
   source venv/bin/activate  # On Windows, use 'venv\Scripts\activate'

   ```

3. **Install Dependencies**:

   ```bash

   pip install -r requirements/base.txt

   ```

## Run Locally

Authenticate with Google Cloud Platform:

```bash
gcloud auth application-default login
```

Run the remote database proxy:

```bash
./cloud-sql-proxy meta-imagery-408610:europe-north1:selma-instance
```

Run the server locally

```bash
USE_CLOUD_SQL_AUTH_PROXY=True DJANGO_READ_DOT_ENV_FILE=True python manage.py runserver || USE_CLOUD_SQL_AUTH_PROXY=True ./manage.py runserver
```

Build front end

```bash
cd taiwind
npm run build
```

or

```bash
npm run watch
```

## Migrate

```bash
manage.py config setting to production
USE_CLOUD_SQL_AUTH_PROXY=True ./manage.py migrate
```

## Collectstatic

```bash
manage.py config setting to production
USE_CLOUD_SQL_AUTH_PROXY=True ./manage.py collectstatic
```

## Deploy

```bash
READ_DOT_ENV_FILE = os.getenv("DJANGO_READ_DOT_ENV_FILE", False)
gcloud auth login
docker build -t europe-north1-docker.pkg.dev/meta-imagery-408610/selma-repo/selma_be:staging .
docker push europe-north1-docker.pkg.dev/meta-imagery-408610/selma-repo/selma_be:staging
```