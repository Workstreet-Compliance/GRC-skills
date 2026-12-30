# Connecting to the Vanta MCP server

Taken from Vanta's developer guide (https://developer.vanta.com/docs/vanta-mcp) and help center, checked on 30 December 2026. Vanta describes the remote MCP server as in beta and released to all customers. Check the live pages before relying on any detail here.

## Server URL by region

| Vanta region | MCP URL |
|---|---|
| United States | `https://mcp.vanta.com/mcp` |
| Europe | `https://mcp.eu.vanta.com/mcp` |
| Australia | `https://mcp.aus.vanta.com/mcp` |

Use the URL for the region the company's Vanta instance is in.

## Who can connect

- Any active Vanta user, including non-admin roles such as Editor, Collaborator and View-only Admin.
- The server acts with the permissions of the user who signs in. They can read and change only what their role allows in the Vanta app.
- Admins get the full set of tools. Other roles get the same tools minus a small set Vanta restricts to admins.
- Authentication is OAuth, completed in the browser.

## AI tools

Vanta maintains setup instructions for Claude Code, Cursor, Claude Cowork and Perplexity. Its guide says other MCP clients, including Codex and VS Code with an MCP extension, typically work with the same two settings but are not formally validated.

General steps for any client:

1. Open the client's MCP or connector settings and add a remote MCP server.
2. Enter the regional server URL.
3. Choose OAuth and sign in with the Vanta account that should connect.
4. In the client's tool settings, disable any tools the assistant should not call, and set write tools to ask each time.

Claude Code also has an official Vanta plugin (https://github.com/VantaInc/vanta-mcp-plugin) that connects to the server and adds commands for remediating failing tests.

If a client cannot reach the hosted server, Vanta publishes an open-source server (`@vantasdk/vanta-mcp-server`, https://github.com/VantaInc/vanta-mcp-server) that runs locally.

## What Vanta says the connection can do

Remediate failing tests, manage controls and their framework mappings, assess vendor risk, track vulnerabilities, list and upload policies, and analyze gaps against frameworks.

## What Vanta says it cannot do

- **Author custom tests.** They can be read through MCP but are created and edited only in the Vanta dashboard.
- **Read-only access.** There is no read-only mode and no way to give an agent a chosen subset of tools from Vanta's side. Scope the connection by choosing which account connects, and by disabling tools in the client.

## Common problems

- **Asked to sign in again and again.** Refresh tokens are single-use. If an old one is reused, Vanta revokes the tokens for that tool. Update the AI tool and do not run two copies against one stored sign-in.
- **File uploads fail.** Some desktop AI apps block the temporary storage URL Vanta uses for uploads. The error includes the URL. Add it to the app's network allowlist, or ask an administrator to.
- **A tool is missing.** The role that connected may not have it. Check the role before assuming the feature does not exist.
