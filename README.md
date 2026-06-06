# Anthropic CCA

This repo contains a sample that I tried before moving to CCA.

This is an initial MCP attempt by someone learning and trying out MCP basics.

As I clean up code, I wanted to push this simple sample in case it helps anyone who is starting new.

## File structure

- `server.py` - sample MCP server implementation.
- `test-client.py` - local client test that runs the server with Python.
- `test-client-docker.py` - Docker client test that runs the server in a container.
- `Dockerfile` - container definition for the MCP server.
- `requirements.txt` - Python dependencies.

## Why two test clients

- `test-client.py` is for local testing. It starts `server.py` directly with Python and is useful for quick debug loops.
- `test-client-docker.py` is for container testing. It starts the server via `docker run` to validate the same MCP flow inside Docker.
