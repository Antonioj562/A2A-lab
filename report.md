# CPP - CS4680: Report

## Set Up Instructions
1. Clone Repository
```
git clone <your-repo-url>
cd a2a-lab
```
2. Create Virtual Environment
```
python -m venv .venv
```
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

3. Install Dependencies
```
pip install -r server/requirements.txt
pip install httpx google-cloud-aiplatform google-auth requests
```
#### Running Locally
Start A2A Server
```
uvicorn server.main:app --reload --port 8000
```
Test Endpoints
```
curl http://localhost:8000/.well-known/agent.json

curl -X POST http://localhost:8000/tasks/send \
-H "Content-Type: application/json" \
-d "{\"id\":\"t1\",\"message\":{\"role\":\"user\",\"parts\":[{\"type\":\"text\",\"text\":\"Hello\"}]}}"
```

#### Running the Client

Update client/demo.py with your deployed URL, then run:
```
python client/demo.py
```

#### Cloud Run Deployment

Deploy using:
```
bash cloud/deploy_cloud_run.sh
```
#### Cloud Run Service URL
https://<your-service-name>-<hash>-uc.a.run.app

Example (replace with your actual one):

https://echo-a2a-agent-xxxxx-uc.a.run.app

This URL is used by the A2A client to:
Fetch the Agent Card
Send tasks to /tasks/send

## Task 4:
26. Why does the request use a client-generated id rather than a server-generated one?
What problem does this solve in distributed systems?

A: A client-generated ID ensures a safe retry with the same request without duplicated work. This alows the server to detect when a client processes more than one request at a time.
This ensure the problem of avoiding duplicated requests and improves reliability.

27. The status.state can be 'working'. Under what circumstances would a server return this
state in a non-streaming call, and how should a client react?

A: A 'working' state may appear if the server usses a long running tasks. If the server is still processing a tasks but updates the status to working state. A client can react by treat 'working' as an incomplete tasks to either retry at a later time or wait for the backend to finish processing the request.

28. What is the purpose of the sessionId field? Give a concrete example of two related tasks
that should share a session.

A: A sessionId field groups related tasks/prompts into a shared conversation. Two related tasks that could share this sessionId would be to summarize a PDF and the next task to be to extract specific details from the sumamry.

29. The parts array supports types text, file, and data. Describe a realistic multi-agent
workflow where all three part types appear in a single conversation.

A: For a realistic multi-agent workflow. Different agents can cover different tasks. From a parser that handles text and files which is a form of data. This first agent can create instructions for the next agent to process this data next. To a summary agent generator which processes the evaluation of the model summary for creating data and outputing text summary based on the previously parsed text from the first agent

## Task 5:
#### Subtask 37:
(a) what the --allow-unauthenticated flag does and its security implications, 

A: This flag allows the Google Cloud Run service to be publicaly accessible over the internet without authentication. This would meany anyone can send requests to the service and contain risk of potential abuse from spam or denial-of-service. 

(b) how Cloud Run scales to zero and what cold start latency means for A2A clients.
Cloud Rune shuts down all running instances when there is no traffic. What cold start latency means is Cloud Run must start a new container instance to load the docker image and initalize the FastAPI app. First request may be slower because of this cold start for an application and a higher timeout or retry logic might be implemented depending on the delay.

## Task 6: 

#### Subtask 42:
(a) the difference between deploying to Cloud Run vs Agent Engine in terms of operational burden and use-case fit, 

A: Cloud Run is a gernal purpose serverless platform for running containzerized application similar to Docker. While Agent Engine doesn't need a docker containerization and is designed specifically for AI agents.


(b) why the wrapper class uses a synchronous query() method even though the underlying handler is async.

A: Vertex AI expects a normal blocking function call, the async is used internally to safelty execute async logics.

## Task 7:

#### Subtask 45:
User
  |
  v
A2AClient
  |--- GET /.well-known/agent.json -> Cloud Run (A2AServer)
  |                                      |
  |<--- Agent Card JSON -----------------
  |
  |--- POST /tasks/send ------------> Cloud Run (A2AServer)
  |                                      |
  |                                      v
  |                                  handlers.py
  |                                      |
  |<--- JSON Response -------------------
  |
  v
User (sees result)

#### Subtask 46:
If a client loses the network connection after sending the POST but
before receiving the response, how could it safely retry? What field in the A2A protocol helps with idempotency?

A: It could retry with the same task ID. This ID enabels idempotency and the server can recognize a duplicate request or if the request was interrupted. 

#### Subtask 57:

Cloud Rune Service URL: https://echo-a2a-agent-ckyy4w3czq-uc.a.run.app 

