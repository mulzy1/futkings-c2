# FUT King C2 Server
Command & Control for FUT King Agent

## Endpoints
- `POST /command` – Agent heartbeat + command pull
- `GET /list_agents` – List active agents
- `POST /send_command/<agent_id>` – Send command
- `GET /download/<filename>` – Serve files