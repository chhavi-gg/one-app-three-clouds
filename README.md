# One App, Three Clouds

![One small app in the middle, with AWS, Azure and Google Cloud around it](docs/cover.jpg)

The same small API, ready for AWS Lambda, Azure Functions and Google Cloud Run. Put the three folders side by side to see what is really different: about ten lines.

Send it some text and it tells you the reading time:

```json
{"text": "one two three"}   →   {"words": 3, "minutes": 1}
```

```mermaid
flowchart LR
    L[aws/lambda_function.py] --> A[app.py]
    Z[azure/function_app.py] --> A
    G[google/main.py] --> A
```

[app.py](app.py) holds the real work and knows nothing about any cloud. Each cloud gets a thin file that translates.

## Test it, no account needed

```bash
pip install azure-functions functions-framework
python -m unittest
```

The same nine requests go through all three versions, including empty, broken and far too long ones.

## Put it online

Set a [budget alert](https://github.com/chhavi-gg/cloud-learning-path#0-set-a-budget-alert) first. Then run `python copy_app.py`, which copies `app.py` into each folder.

<details>
<summary><b>AWS</b></summary>

Needs the [SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html). The address is public, limited to 5 requests a second.

```bash
cd aws
sam build
sam deploy --guided
```

Remove it: `sam delete`
</details>

<details>
<summary><b>Azure</b></summary>

Needs the [Functions Core Tools](https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local) and a Function App, which you can [create with this guide](https://learn.microsoft.com/en-us/azure/azure-functions/create-first-function-cli-python). Callers need a function key.

```bash
cd azure
func azure functionapp publish YOUR_APP_NAME
```

Remove it: `az group delete --name YOUR_GROUP`. This deletes everything in that group.
</details>

<details>
<summary><b>Google Cloud</b></summary>

Needs the [gcloud CLI](https://docs.cloud.google.com/run/docs/quickstarts/functions/deploy-functions-gcloud). Callers must be signed in, and it never runs more than one copy.

```bash
cd google
gcloud run deploy reading-time --source . --function reading_time --base-image python313 --region us-central1 --no-allow-unauthenticated --max-instances 1
```

Remove it: `gcloud run services delete reading-time --region us-central1`
</details>

The tests cover the code and the AWS template, not the deploy commands. Those follow each cloud's own guide and need your account.

[MIT licence](LICENSE)
