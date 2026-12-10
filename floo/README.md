# Floo App Builder with LangGraph

This project demonstrates a **single agent** built with [LangGraph] that builds and runs web apps on
[Floo] through the remote **Floo MCP server**. Floo lets you create and run production web apps with
your agent: hosting, Postgres, auth, scheduled jobs and storage, managed through MCP.

Unlike the catalog-backed demos, Floo is a remote MCP server, so there is no local MCP gateway to
run: the agent connects directly to `https://api.getfloo.com/mcp` over Streamable HTTP, with your
Floo API key sent as a Bearer token.

> [!Tip]
> Get a Floo API key first, add it to `.mcp.env`, and run with a single command.

# Getting Started

### Requirements

+ **[Docker Desktop] 4.43.0+ or [Docker Engine]** installed.
+ **A laptop or workstation with a GPU** (e.g., a MacBook) for running open models locally. If you
  don't have a GPU, you can alternatively use **[Docker Offload]**.
+ If you're using [Docker Engine] on Linux or [Docker Desktop] on Windows, ensure that the
  [Docker Model Runner requirements] are met (specifically that GPU
  support is enabled) and the necessary drivers are installed.
+ If you're using Docker Engine on Linux, ensure you have [Docker Compose] 2.38.1 or later installed.
+ A Floo API key (see the [Floo MCP guide]).

### Setup

1. **Configure MCP secrets:**
   - Copy `.mcp.env.example` to `.mcp.env`
   - Add your Floo API key to the `.mcp.env` file:

   ```sh
   FLOO_KEY=<your Floo API key>
   ```

### Run the Project

```sh
docker compose up --build
```

That's all! The agent spins up automatically, connects to the Floo MCP server, and answers the
question set in `compose.yaml`.

# What Can It Do?

The agent uses the 40 Floo MCP tools to work with real apps on your Floo account, for example:

+ **List apps**: Show the apps already running on Floo
+ **Create and deploy**: Create a new app and deploy it, then report its URL
+ **Manage apps**: Inspect Postgres, env/secrets, logs, and scheduled jobs for an app

**Example questions** (edit `QUESTION` in `compose.yaml`):

+ `List my Floo apps`
+ `Create and deploy a small hello-world app called hello-floo`
+ `Show the recent logs for my app`

# Project Structure

| **File/Folder**    | **Purpose**                                                      |
| ------------------ | ---------------------------------------------------------------- |
| `compose.yaml`     | Orchestrates the agent and the Docker Model Runner model         |
| `agent.py`         | LangGraph agent that connects to the Floo MCP server             |
| `Dockerfile`       | Builds the agent container                                       |
| `pyproject.toml`   | Agent dependencies                                               |
| `.mcp.env`         | MCP server secrets (Floo API key, from `.mcp.env.example`)       |

# Architecture Overview

```mermaid
flowchart TD
    user[User] -->|Question in compose.yaml| agent[LangGraph Agent]
    agent -->|Streamable HTTP, Bearer FLOO_KEY| floo[Floo MCP Server<br/>api.getfloo.com/mcp]
    floo --> apps[Your Floo apps<br/>hosting, Postgres, auth, jobs, storage]
    agent -->|inference| model[(Docker Model Runner<br/>Qwen 3)]
    agent --> report[Result and deployed URL]
```

+ The **LangGraph agent** connects to Floo directly over Streamable HTTP; no MCP gateway is needed
  for a remote MCP server.
+ All agents use **[Docker Model Runner]** with Qwen 3 for local LLM inference.

# Cleanup

To stop and remove containers and volumes:

```sh
docker compose down -v
```

# Credits

+ [LangGraph] - Agent framework
+ [Floo] - Build and run production web apps with your agent
+ [Floo MCP guide] - Connecting an agent to the Floo MCP server
+ [Docker Compose] - Container orchestration

[Floo]: https://getfloo.com
[Floo MCP guide]: https://getfloo.com/docs/guides/mcp
[LangGraph]: https://github.com/langchain-ai/langgraph
[Docker Compose]: https://github.com/docker/compose
[Docker Desktop]: https://www.docker.com/products/docker-desktop/
[Docker Engine]: https://docs.docker.com/engine/
[Docker Model Runner]: https://docs.docker.com/ai/model-runner/
[Docker Model Runner requirements]: https://docs.docker.com/ai/model-runner/
[Docker Offload]: https://www.docker.com/products/docker-offload/
