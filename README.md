# One App, Three Clouds

![One app, a thin file for each cloud, and the same answer from all three](docs/cover.jpg)

The same small API, ready for AWS Lambda, Azure Functions and Google Cloud Run. Put the three folders side by side to see what is really different: about ten lines.

| Before you start | |
| --- | --- |
| **Who it's for** | People who know one cloud a little and wonder about the others |
| **Know first** | Simple Python, and one finished project from [the cloud path](https://github.com/chhavi-gg/cloud-learning-path) |
| **Why it matters** | If the real work of your app is kept apart from the cloud, moving later is much easier |
| **At the end** | The same app, ready for three clouds, and proof of how little is different |
| **Time and cost** | About 1 hour to read and test, free. Putting it online may cost a little |

Send it some text and it tells you the reading time:

```json
{"text": "one two three"}   →   {"words": 3, "minutes": 1}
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

## Three ideas to try

- **Easy:** Make it count sentences too, in one place, and see all three clouds change.
- **Medium:** Put it online on two clouds and compare the steps you needed.
- **Harder:** Add a database, keep the cloud parts thin, and write down what got harder.

## Where this is used at work

Architects are often asked "how hard would it be to move?". This shows what an honest answer looks like.

## Next step

Look up more matching services in the [Cloud Service Finder](https://chhavi-gg.github.io/cloud-service-finder/), or go on with [the cloud path](https://github.com/chhavi-gg/cloud-learning-path).
