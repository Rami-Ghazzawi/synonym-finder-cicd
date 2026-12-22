# Synonym Finder: CI/CD with GitHub, Jenkins and Docker

UNIX Environment and Tools, course project (An-Najah National University, Dr. Ahmed Awad).

**Team:** 
1. `Rami Ghazzawi: DevOps` 
2. `Momen Rabi: Backend and Database` 
3. `Watheq Jaber: Frontend`

A small web application that returns the synonym of a word, deployed through an automated pipeline: a push to GitHub triggers Jenkins, which builds a Docker image and redeploys the application container.

## 1. Architecture

```
Client (VSCode Remote-SSH) ──SSH──► dev-server container   (where the code is written)
                                          │
                                   push.sh (bash)
                                          ▼
                                       GitHub
                                          │  Jenkins
                                          ▼
                                  Jenkins container ──► docker build ──► synonym-app container
```

Three kinds of containers run on one Docker host:

| Container     | Created by              | Purpose                                                                |
| ------------- | ----------------------- | ---------------------------------------------------------------------- |
| `dev-server`  | `docker-compose.yml`    | Development server with SSH and the full-stack toolchain               |
| `jenkins`     | `docker-compose.yml`    | CI/CD server. It controls the host's Docker through the mounted socket |
| `synonym-app` | Jenkins (`Jenkinsfile`) |                                                                        |

Compose manages the infrastructure. Jenkins manages the application. They are kept separate on purpose, so that every deployment of the app comes from the pipeline.

## 2. Repository layout

```
.
├── app
│   ├── Dockerfile
│   └── index.html
├── dev-server
│   ├── authorized_key
│   ├── docker-compose.yml
│   ├── Dockerfile
│   └── jenkins
├── docs
│   ├── QAs
│   └── README.md
├── .gitignore
├── Jenkinsfile
├── scripts
│   └── push.sh
└── ssh_key.txt

```
## 3. Prerequisites

- Docker and Docker Compose
- Git
- VSCode with the **Remote - SSH** extension
- Free host ports: **2222**, **8040**, **8081** (see the ports table)

## 4. Ports

| Service | Host port | Container port | Purpose | Defined in |
|---|---|---|---|---|
| dev-server | 2222 | 22 | SSH (VSCode Remote-SSH) | `docker-compose.yml` |
| jenkins | 8040 | 8080 | Jenkins web UI | `docker-compose.yml` |
| synonym-app | 8081 | 80 | The deployed application | `Jenkinsfile` |

If a host port is already taken on your machine, change only the **left** number. For the app, that means the `-p` option in the `Jenkinsfile`.

## 5. Quick start

```bash
	git clone https://github.com/Rami-Ghazzawi/synonym-finder-cicd
cd synonym-finder-cicd/dev-server
docker compose up -d --build
docker compose ps
```

Both `dev-server` and `jenkins` should show `Up`.

## 6. Connect with VSCode (SSH)

1. The project key pair is stored in /dev-server/authorized_key.
2. On Linux , restrict the private key: `chmod 600 <path-to-private-key>`.
3. Test from a terminal first:
   ```bash
   ssh -i <path-to-private-key> -p 2222 dev@localhost
   ```
4. Add this to `~/.ssh/config`:
   ```
   Host unix-dev
       HostName localhost
       Port 2222
       User dev
       IdentityFile <path-to-private-key>
   ```
5. In VSCode: **Remote-SSH: Connect to Host → unix-dev**, then open `/home/dev/workspace`.

**Warning "REMOTE HOST IDENTIFICATION HAS CHANGED":** the container's host key changes when the image is rebuilt. Remove the old entry with `ssh-keygen -R "[localhost]:2222"` and connect again.

## 7. Set up Jenkins (first run)

1. Read the admin password:
   ```bash
   docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```
2. Open `http://localhost:8040`, paste the password, choose **Install suggested plugins**, create the admin user.
3. If the repo is private: **Manage Jenkins → Credentials → (global) → Add Credentials**, kind "Username with password" (GitHub username and a read-only personal access token).
4. **New Item → Pipeline**, named `synonym-app`. Under **Pipeline** choose **Pipeline script from SCM**, SCM **Git**, the repo URL, the credentials, branch `*/main`, Script Path `Jenkinsfile`. Save.
5. Click **Build Now** once. This runs the pipeline and registers the polling trigger.
6. Open `http://localhost:8081` to see the application.

Jenkins keeps its data in a Docker volume. `docker compose down` keeps it, while `docker compose down -v` **deletes** it and Jenkins starts empty again.

## 8. The pipeline (`Jenkinsfile`)

| Stage | What it does |
|---|---|
| Checkout | Pulls the latest code from GitHub |
| Docker Build | Builds the application image from `app/Dockerfile` |
| Deploy | Removes the old `synonym-app` container and starts a new one from the new image |

`<TODO: add the Test stage here if you add one>`

The pipeline polls GitHub every 2 minutes (`pollSCM('H/2 * * * *')`). Polling is used instead of a webhook because Jenkins runs on a private machine that GitHub cannot reach.

## 9. Uploading code: `push.sh`

Each team member uploads the part they are responsible for:

```bash
./scripts/push.sh <path> "<commit message>"
# example
./scripts/push.sh app/backend "Add synonym endpoint"
```

The script checks its arguments, stages only the given path, skips the commit if nothing changed, runs `git pull --rebase` and then `git push`, and stops with a clear error message if any step fails.

## 10. The application

- Stack: `Flask + HTML,CSS,JavaScript + SQLite`
- Database: a table of words and their synonyms.
- GUI: a page with one input for a word
- Endpoint: `<TODO: for example GET /synonym?word=...>` returns the synonyms

## 11. How the automatic deployment was verified

1. Change visible text in `app/index.html`.
2. Upload it with `push.sh`.
3. Without touching Jenkins, a new build starts within about two minutes and `http://localhost:8081` shows the change.

## 12. Design decisions and known trade-offs

- **The SSH key pair in the repo is a throwaway key.**

## 13. Troubleshooting

| Problem | Cause and fix |
|---|---|
| App port refuses the connection | Jenkins has not deployed yet. Run **Build Now** and check `docker ps` for `synonym-app` |
| `permission denied` on `docker.sock` inside Jenkins | The Jenkins user cannot access the socket. See section 12 |
| `port is already allocated` | Another container or program uses the port. Remove it or change the host port |
| Jenkins shows the unlock screen again | The volume was deleted (`down -v`). Repeat section 7 |
| Dockerfile not found in the pipeline | The path in `docker build` does not match the repo layout |
