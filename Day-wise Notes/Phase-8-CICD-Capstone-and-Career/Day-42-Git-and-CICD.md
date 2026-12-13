# Day 42: Git and CI/CD

AI Test Engineer Course · Phase 8: CI/CD, Capstone and Career

📖 New word? Look it up in the [Glossary](../Glossary.md).

## Day at a glance

Tests that only run on your laptop protect nobody. Today you put your framework and eval suite in Git, run them automatically in a CI/CD pipeline on every change and on a schedule, publish reports as artifacts, and add an eval gate that blocks a release when AI quality drops. You also get the basics of Docker, Kubernetes and cloud test environments.

| Block | Time | What happens |
| --- | --- | --- |
| Concepts | 45 min | Git workflow, CI/CD, GitHub Actions and Jenkins, tests in the pipeline, Docker, Kubernetes, cloud environments, eval gates |
| Hands-on lab | 90 min | Push the framework and eval suite to GitHub and run them in GitHub Actions |
| Recap and assignment | 15 min | Quiz review, assignment brief |

**Learning objectives.** After today you can:

1. Use the everyday Git workflow: branch, commit, push, pull request, merge.
2. Explain CI and CD and where tests run in a pipeline.
3. Write a GitHub Actions workflow that runs Pytest, publishes reports and runs on a schedule.
4. Store secrets safely and add an eval gate.
5. Explain Docker, Kubernetes and cloud test environments at a tester's level.

**Before you start.** A GitHub account and Git installed (`git --version`). Your Day 25 framework and Day 40 eval suite.

## At work: where today's skill is used

> 🏢 **At work.** Every time a developer saves code to GitHub, your tests run automatically, and the change cannot be merged if they fail. Nobody has to remember to run them, and bugs are caught within minutes of being written. Setting this up is called CI, and every product company uses it.

## 1. Git essentials

> 💡 **In plain words:** Git is a time machine plus a shared notebook for code: every saved change (a **commit**) can be seen and undone, and a **branch** lets you try something without disturbing everyone else's copy.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

git init                          # start tracking a folder
git status                        # what changed
git add tests/test_login.py       # stage a file (or: git add .)
git commit -m "Add login data-driven tests"
git remote add origin https://github.com/<you>/saucedemo-framework.git
git push -u origin main

git switch -c feature/checkout-tests    # new branch
# ...work, add, commit...
git push -u origin feature/checkout-tests
# open a pull request on GitHub; after review, merge it

git switch main && git pull       # get the latest main
```

**`.gitignore`** keeps junk and secrets out:

```
.venv/
__pycache__/
reports/
test-results/
auth/
.env
*.log
```

**Workflow most teams use:** a short-lived branch per change → pull request → automatic tests run → code review → merge to `main`. Never commit secrets: if one is committed, rotate (replace) it immediately, because Git history keeps it.

## 2. CI/CD

![CI/CD pipeline](../images/d42-ci.svg)

> 💡 **In plain words:** CI is a quality gate at a factory: every new part is inspected automatically the moment it is made, not at the end of the year. CD then ships the approved parts to customers automatically.

- **Continuous integration (CI):** every change is merged often and automatically built and tested.
- **Continuous delivery / deployment (CD):** every change that passes is automatically ready to release (delivery) or released (deployment).

Where tests run:

```
Commit / PR ──> lint + unit tests ──> API tests ──> UI smoke ──> AI smoke eval ──> merge
Nightly      ──> full UI regression ──> full eval suite ──> report to the team
Before release ──> full regression + full evals + performance check ──> deploy
```

Fast tests on every change, slow and expensive tests on a schedule. A failing test **blocks** the merge or release: that is the whole point.

## 3. GitHub Actions

Workflows are YAML files in `.github/workflows/`. Key words:

| Term | Meaning |
| --- | --- |
| `on` | Triggers: push, pull_request, schedule (cron), workflow_dispatch (manual button) |
| `jobs` | Groups of steps; run in parallel unless `needs:` links them |
| `runs-on` | The machine: `ubuntu-latest`, `windows-latest`, `macos-latest` |
| `steps` | `uses:` a ready-made action, or `run:` a shell command |
| `secrets` | Encrypted values set in repository settings, read as `${{ secrets.NAME }}` |
| `artifacts` | Files kept after the run: reports, screenshots, traces |

### `.github/workflows/tests.yml`

```yaml
name: Tests

on:
  push:
    branches: [main]
  pull_request:
  schedule:
    - cron: "30 1 * * *"          # every day at 01:30 UTC (07:00 IST)
  workflow_dispatch:               # "Run workflow" button

jobs:
  ui-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          python -m playwright install --with-deps chromium
      - name: Run UI tests
        env:
          HEADLESS: "1"
        run: >
          pytest -m "smoke or regression" -n 4
          --junitxml=reports/junit.xml
          --html=reports/report.html --self-contained-html
      - name: Upload reports
        if: always()                # upload even when tests fail
        uses: actions/upload-artifact@v4
        with:
          name: ui-test-reports
          path: |
            reports/
            test-results/

  ai-evals:
    needs: ui-tests                 # run only if the UI tests passed
    if: github.event_name != 'pull_request'   # evals cost money: run on main, nightly and manually
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - name: Run eval gate
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          PROMPT_VERSION: v1
        run: pytest -m eval --junitxml=reports/eval-junit.xml
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: eval-reports
          path: reports/
```

Add the secret: GitHub repository → Settings → Secrets and variables → Actions → New repository secret → `ANTHROPIC_API_KEY`. Pull requests from forks do not get secrets, which is another reason the eval job skips pull requests here.

**Eval gate:** if `pytest -m eval` fails (critical case or threshold, Day 40), the job fails, the workflow is red, and with branch protection (Settings → Branches → require status checks) the change cannot be merged or released.

## 4. Jenkins in brief

Many companies use Jenkins. The same pipeline as a `Jenkinsfile`:

```groovy
pipeline {
  agent any
  triggers { cron('H 1 * * *') }
  environment { HEADLESS = '1' }
  stages {
    stage('Install') { steps { sh 'pip install -r requirements.txt' } }
    stage('UI tests') { steps { sh 'pytest -m "smoke or regression" --junitxml=reports/junit.xml' } }
    stage('AI evals') {
      steps {
        withCredentials([string(credentialsId: 'anthropic-key', variable: 'ANTHROPIC_API_KEY')]) {
          sh 'pytest -m eval --junitxml=reports/eval-junit.xml'
        }
      }
    }
  }
  post {
    always {
      junit 'reports/*.xml'
      archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
    }
  }
}
```

## 5. Docker, Kubernetes and cloud environments

> 💡 **In plain words:** a Docker container is a lunch box packed at home: everything the app needs is inside, so it tastes the same whether you open it at the office, at school or on the train (any computer).

**Docker** packages an application and everything it needs into an **image**; a running image is a **container**. For testers: the same test environment everywhere ("works on my machine" disappears).

```dockerfile
# Dockerfile: a test runner image with Python and Playwright browsers
FROM mcr.microsoft.com/playwright/python:v1.49.0-noble
WORKDIR /tests
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
ENV HEADLESS=1
CMD ["pytest", "-m", "smoke"]
```

```bash
docker build -t saucedemo-tests .
docker run --rm saucedemo-tests
```

Match the image tag to the Playwright version in your `requirements.txt`. **Docker Compose** starts several containers together (an app, its database, and your tests), useful for test environments. **Selenium Grid** runs as Docker containers too, for parallel cross-browser runs.

**Kubernetes (K8s)** runs and scales containers across many machines: pods (running containers), deployments (keep N copies running), services (stable network addresses). Testers meet it when test environments are created per branch ("preview environments") or when large test suites run in parallel pods. Useful commands to recognise: `kubectl get pods`, `kubectl logs <pod>`.

**Cloud test environments (AWS, Azure, GCP):** test environments created on demand from code (infrastructure as code), device and browser clouds (Day 28), managed databases for test data, and cloud-hosted CI runners. Know the names: AWS (EC2, S3, CodeBuild, Device Farm), Azure (DevOps Pipelines, Playwright Testing), GCP (Cloud Build, Firebase Test Lab).

## 6. Hands-on lab (90 min)

1. **Repository (15 min):** create a GitHub repository, add `.gitignore` and `requirements.txt`, push your framework and Day 40 eval suite.
2. **Workflow (25 min):** add `.github/workflows/tests.yml` from section 3. Push and watch the Actions tab. Fix any failures (common ones: missing packages in `requirements.txt`, tests depending on your local files, headless differences).
3. **Artifacts (10 min):** download the report artifact and open it.
4. **Secret and eval gate (20 min):** add the `ANTHROPIC_API_KEY` secret, run the workflow manually, then change `PROMPT_VERSION` to `v2` in a branch and show the eval job failing.
5. **Pull request flow (20 min):** make a branch, break a test on purpose, open a pull request and see the red check. Fix it and see it turn green. Turn on branch protection requiring the check.

## 7. Assignment (due before Day 43)

1. Add a status badge to your `README.md` (Actions → workflow → "Create status badge").
2. Build and run the Docker image locally.
3. Write a one-page CI strategy for your capstone: what runs on each pull request, nightly and before release, and the gates.

## 8. Quiz

<details><summary>1. What is the difference between CI and CD?</summary>

CI automatically builds and tests every change merged often; CD makes every passing change ready to release (delivery) or releases it automatically (deployment).

</details>

<details><summary>2. Why upload reports with `if: always()`?</summary>

So reports and screenshots are kept even when tests fail, which is exactly when you need them.

</details>

<details><summary>3. Where should the API key for evals be stored?</summary>

In the CI system's encrypted secrets (GitHub Actions secrets, Jenkins credentials), never in the repository.

</details>

<details><summary>4. Why not run the full eval suite on every pull request?</summary>

It is slow and costs money per run; run a small smoke eval on pull requests and the full suite nightly and before release.

</details>

<details><summary>5. What is the difference between an image and a container?</summary>

An image is the packaged template; a container is a running instance of an image.

</details>

<details><summary>6. What does a cron expression `30 1 * * *` mean?</summary>

Every day at 01:30 (UTC on GitHub Actions).

</details>

## 9. Interview questions with model answers

<details><summary>1. How do your tests run in CI/CD?</summary>

On every pull request GitHub Actions runs smoke UI and API tests in parallel and headless; nightly it runs the full regression and AI eval suites on a schedule. Reports, screenshots and traces are uploaded as artifacts; JUnit results appear in the run summary; branch protection blocks merges on failures, and an eval gate blocks prompt or model changes that drop quality.

</details>

<details><summary>2. How do you handle secrets in pipelines?</summary>

Encrypted CI secrets injected as environment variables, least-privilege keys per environment, nothing in code or logs, rotation if exposed, and no secrets for untrusted fork builds.

</details>

<details><summary>3. Why use Docker for testing?</summary>

Reproducible environments: the same versions of browsers, drivers and libraries locally and in CI; easy to spin up dependencies like databases or Selenium Grid; and isolated, disposable test environments.

</details>

## 10. Recap

1. Git: branch, commit, push, pull request, review, merge; never commit secrets.
2. CI runs tests on every change; slow suites run on a schedule.
3. GitHub Actions and Jenkins run Pytest, publish artifacts and block failures.
4. Eval gates stop AI quality regressions from reaching users.
5. Docker gives identical test environments; Kubernetes and the cloud scale them.
