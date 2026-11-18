<!-- SOURCE_URL: https://executor.sh/docs/run/self-host -->
<!-- TITLE: Self-host with Docker - Executor docs -->
<!-- PAGE_DATE:  -->
<!-- FETCHED_VIA: crawl4ai-local -->
<!-- HTTP_STATUS: 200 -->

[Skip to content](https://executor.sh/docs/run/self-host#blume-content)
[![](https://executor.sh/docs/favicon-192.png)](https://executor.sh/)
[Home](https://executor.sh/home)[Docs](https://executor.sh/docs)[Apps](https://executor.sh/apps)[Blog](https://executor.sh/blog)[Pricing](https://executor.sh/pricing)[Sign in](https://app.executor.sh/login)
Search`⌘K`
`Esc`
`↑``↓`navigate`↵`open`⌘J`preview
  * Getting started
    * [What Executor is](https://executor.sh/docs)
    * [Connect an account](https://executor.sh/docs/connect-an-account)
  * Agents and MCP
    * [The MCP endpoint](https://executor.sh/docs/mcp)
    * [Add an MCP client](https://executor.sh/docs/mcp-clients)
    * [API keys](https://executor.sh/docs/api-keys)
  * Concepts
    * [Providers and accounts](https://executor.sh/docs/concepts/providers-and-accounts)
    * [Apps and versions](https://executor.sh/docs/concepts/apps-and-versions)
    * [Tools and approvals](https://executor.sh/docs/concepts/tools-and-approvals)
    * [Organizations and access](https://executor.sh/docs/concepts/organizations-and-access)
  * Build
    * [Author an app](https://executor.sh/docs/author-an-app)
  * Run Executor yourself
    * [Command line](https://executor.sh/docs/run/cli)
    * [Self-host with Docker](https://executor.sh/docs/run/self-host)
    * [Tracing](https://executor.sh/docs/run/tracing)
    * [Usage analytics](https://executor.sh/docs/run/usage-analytics)


[Open source★ 4.5k](https://github.com/UsefulSoftwareCo/executor)[Backed by Y Combinator](https://www.ycombinator.com)
![](https://executor.sh/docs/_astro/rhys-sullivan.Ckwuilnq.jpg)
Questions? Get in touch.Rhys, founder
  * [![](data:image/svg+xml,%3csvg%20viewBox='0%200%20256%20199'%20width='256'%20height='199'%20xmlns='http://www.w3.org/2000/svg'%20preserveAspectRatio='xMidYMid'%3e%3cpath%20d='M216.856%2016.597A208.502%20208.502%200%200%200%20164.042%200c-2.275%204.113-4.933%209.645-6.766%2014.046-19.692-2.961-39.203-2.961-58.533%200-1.832-4.4-4.55-9.933-6.846-14.046a207.809%20207.809%200%200%200-52.855%2016.638C5.618%2067.147-3.443%20116.4%201.087%20164.956c22.169%2016.555%2043.653%2026.612%2064.775%2033.193A161.094%20161.094%200%200%200%2079.735%20175.3a136.413%20136.413%200%200%201-21.846-10.632%20108.636%20108.636%200%200%200%205.356-4.237c42.122%2019.702%2087.89%2019.702%20129.51%200a131.66%20131.66%200%200%200%205.355%204.237%20136.07%20136.07%200%200%201-21.886%2010.653c4.006%208.02%208.638%2015.67%2013.873%2022.848%2021.142-6.58%2042.646-16.637%2064.815-33.213%205.316-56.288-9.08-105.09-38.056-148.36ZM85.474%20135.095c-12.645%200-23.015-11.805-23.015-26.18s10.149-26.2%2023.015-26.2c12.867%200%2023.236%2011.804%2023.015%2026.2.02%2014.375-10.148%2026.18-23.015%2026.18Zm85.051%200c-12.645%200-23.014-11.805-23.014-26.18s10.148-26.2%2023.014-26.2c12.867%200%2023.236%2011.804%2023.015%2026.2%200%2014.375-10.148%2026.18-23.015%2026.18Z'%20fill='%235865F2'/%3e%3c/svg%3e)DiscordJoin the community](https://discord.gg/eF29HBHwM6)
  * ![](data:image/svg+xml,%3csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%2049.4%20512%20399.42'%3e%3cg%20fill='none'%20fill-rule='evenodd'%3e%3cg%20fill-rule='nonzero'%3e%3cpath%20fill='%234285f4'%20d='M34.91%20448.818h81.454V251L0%20163.727V413.91c0%2019.287%2015.622%2034.91%2034.91%2034.91z'/%3e%3cpath%20fill='%2334a853'%20d='M395.636%20448.818h81.455c19.287%200%2034.909-15.622%2034.909-34.909V163.727L395.636%20251z'/%3e%3cpath%20fill='%23fbbc04'%20d='M395.636%2099.727V251L512%20163.727v-46.545c0-43.142-49.25-67.782-83.782-41.891z'/%3e%3c/g%3e%3cpath%20fill='%23ea4335'%20d='M116.364%20251V99.727L256%20204.455%20395.636%2099.727V251L256%20355.727z'/%3e%3cpath%20fill='%23c5221f'%20fill-rule='nonzero'%20d='M0%20117.182v46.545L116.364%20251V99.727L83.782%2075.291C49.25%2049.4%200%2074.04%200%20117.18z'/%3e%3c/g%3e%3c/svg%3e)Emailrhys@executor.sh
  * ![](data:image/svg+xml,%3csvg%20enable-background='new%200%200%202447.6%202452.5'%20viewBox='0%200%202447.6%202452.5'%20xmlns='http://www.w3.org/2000/svg'%20%3e%3cg%20clip-rule='evenodd'%20fill-rule='evenodd'%3e%3cpath%20d='m897.4%200c-135.3.1-244.8%20109.9-244.7%20245.2-.1%20135.3%20109.5%20245.1%20244.8%20245.2h244.8v-245.1c.1-135.3-109.5-245.1-244.9-245.3.1%200%20.1%200%200%200m0%20654h-652.6c-135.3.1-244.9%20109.9-244.8%20245.2-.2%20135.3%20109.4%20245.1%20244.7%20245.3h652.7c135.3-.1%20244.9-109.9%20244.8-245.2.1-135.4-109.5-245.2-244.8-245.3z'%20fill='%2336c5f0'%20/%3e%3cpath%20d='m2447.6%20899.2c.1-135.3-109.5-245.1-244.8-245.2-135.3.1-244.9%20109.9-244.8%20245.2v245.3h244.8c135.3-.1%20244.9-109.9%20244.8-245.3zm-652.7%200v-654c.1-135.2-109.4-245-244.7-245.2-135.3.1-244.9%20109.9-244.8%20245.2v654c-.2%20135.3%20109.4%20245.1%20244.7%20245.3%20135.3-.1%20244.9-109.9%20244.8-245.3z'%20fill='%232eb67d'%20/%3e%3cpath%20d='m1550.1%202452.5c135.3-.1%20244.9-109.9%20244.8-245.2.1-135.3-109.5-245.1-244.8-245.2h-244.8v245.2c-.1%20135.2%20109.5%20245%20244.8%20245.2zm0-654.1h652.7c135.3-.1%20244.9-109.9%20244.8-245.2.2-135.3-109.4-245.1-244.7-245.3h-652.7c-135.3.1-244.9%20109.9-244.8%20245.2-.1%20135.4%20109.4%20245.2%20244.7%20245.3z'%20fill='%23ecb22e'%20/%3e%3cpath%20d='m0%201553.2c-.1%20135.3%20109.5%20245.1%20244.8%20245.2%20135.3-.1%20244.9-109.9%20244.8-245.2v-245.2h-244.8c-135.3.1-244.9%20109.9-244.8%20245.2zm652.7%200v654c-.2%20135.3%20109.4%20245.1%20244.7%20245.3%20135.3-.1%20244.9-109.9%20244.8-245.2v-653.9c.2-135.3-109.4-245.1-244.7-245.3-135.4%200-244.9%20109.8-244.8%20245.1%200%200%200%20.1%200%200'%20fill='%23e01e5a'%20/%3e%3c/g%3e%3c/svg%3e)Shared Slacksend a slack connect
  * [![](data:image/svg+xml,%3csvg%20role='img'%20viewBox='0%200%2024%2024'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eX%3c/title%3e%3cpath%20d='M14.234%2010.162%2022.977%200h-2.072l-7.591%208.824L7.251%200H.258l9.168%2013.343L.258%2024H2.33l8.016-9.318L16.749%2024h6.993zm-2.837%203.299-.929-1.329L3.076%201.56h3.182l5.965%208.532.929%201.329%207.754%2011.09h-3.182z'/%3e%3c/svg%3e)X@RhysSullivan](https://x.com/RhysSullivan)


Documentation
  * Getting started
    * [What Executor is](https://executor.sh/docs)
    * [Connect an account](https://executor.sh/docs/connect-an-account)
  * Agents and MCP
    * [The MCP endpoint](https://executor.sh/docs/mcp)
    * [Add an MCP client](https://executor.sh/docs/mcp-clients)
    * [API keys](https://executor.sh/docs/api-keys)
  * Concepts
    * [Providers and accounts](https://executor.sh/docs/concepts/providers-and-accounts)
    * [Apps and versions](https://executor.sh/docs/concepts/apps-and-versions)
    * [Tools and approvals](https://executor.sh/docs/concepts/tools-and-approvals)
    * [Organizations and access](https://executor.sh/docs/concepts/organizations-and-access)
  * Build
    * [Author an app](https://executor.sh/docs/author-an-app)
  * Run Executor yourself
    * [Command line](https://executor.sh/docs/run/cli)
    * [Self-host with Docker](https://executor.sh/docs/run/self-host)
    * [Tracing](https://executor.sh/docs/run/tracing)
    * [Usage analytics](https://executor.sh/docs/run/usage-analytics)


Run Executor yourselfOn this page
  * [Configure it](https://executor.sh/docs/run/self-host#configure-it)
  * [Run it](https://executor.sh/docs/run/self-host#run-it)
  * [Health checks](https://executor.sh/docs/run/self-host#health-checks)
  * [Deploy on Railway](https://executor.sh/docs/run/self-host#deploy-on-railway)
  * [Private access with Tailscale](https://executor.sh/docs/run/self-host#private-access-with-tailscale)
  * [Storage](https://executor.sh/docs/run/self-host#storage)
  * [Build from source](https://executor.sh/docs/run/self-host#build-from-source)
  * [Serving app web pages](https://executor.sh/docs/run/self-host#serving-app-web-pages)
  * [Running without Docker](https://executor.sh/docs/run/self-host#running-without-docker)
  * [Connect an agent](https://executor.sh/docs/run/self-host#connect-an-agent)
  * [Move from a local Executor](https://executor.sh/docs/run/self-host#move-from-a-local-executor)


# Self-host with Docker
Run the whole hosted server in one container, with an embedded database and no separate Postgres, queue or proxy, on your own infrastructure.
Self-host is the hosted server on your own infrastructure. One container holds the API, the MCP endpoint, authentication, the app runtime and the dashboard, over an embedded PGlite database. There is no separate database, worker, queue or proxy to run.
It has the same organizations, invitations and browser sign-in as hosted. It does not offer the hosted Google and GitHub sign-in buttons.
## [Configure it](https://executor.sh/docs/run/self-host#configure-it)
No environment variables are needed for local Docker or a Railway service with a public domain. On first boot, Executor generates separate session and encryption keys and saves them in the data volume. Later boots reuse those files.
These settings override the defaults:  
| Variable  | Required  | Purpose  |  
| --- | --- | --- |  
| `BETTER_AUTH_URL`  | no  | Public origin. Defaults to Railway’s HTTPS domain, then `http://localhost:4400` (or `PORT`).  |  
| `BETTER_AUTH_SECRET`  | no  | Override the saved session secret. At least 32 characters. Rotating it signs everyone out.  |  
| `EXECUTOR_ENCRYPTION_KEY`  | no  | Override the saved credential encryption key. Exactly 64 hexadecimal characters.  |  
| `EXECUTOR_ENVIRONMENT`  | no  | Label for this deployment. The default is `self-host`.  |  
| `EXECUTOR_APP_UI_BASE_URL`  | no  | HTTPS origin that serves app web pages. See below.  |  
| `EXECUTOR_APPS_ALLOW_PRIVATE_FETCH`  | no  | Let app code reach your private network. See below.  |  
| `EXECUTOR_TRUSTED_PROXIES`  | no  | Comma-separated addresses of your reverse proxies, so rate limits count each client behind them. List only proxies. See below.  |  
| `EXECUTOR_APP_WORKERS`  | no  | Most app and data Workers kept loaded at once. The default is `64`. See below.  |  
| `EXECUTOR_APP_WORKER_IDLE_SECONDS`  | no  | Unload an app or data Worker not called for this long; `0` keeps idle Workers loaded up to the limit. The default is `300`. See below.  |  
| `EXECUTOR_OAUTH_CLIENT_METADATA_URL`  | no  | Identify Executor to OAuth services by a client metadata document instead of registering a client. Off by default. See below.  |  
| `EXECUTOR_CATALOG_URL`  | no  |  `index.json` of the official app feed that onboarding and **Add app** list. The default is `https://catalog.executor.sh/index.json`; `off` lists only the built-in Executor app, for an instance without outbound internet access.  |  
| `EXECUTOR_REGISTRY_URL`  | no  | Origin of the public app registry. The default is `https://api.executor.sh`.  |  
| `EXECUTOR_TOOL_LISTING_FRESH_SECONDS`  | no  | Reuse an app’s evaluated tool list this long before refreshing it in the background. The default is `30`.  |  
| `EXECUTOR_TOOL_LISTING_RENEW_SECONDS`  | no  | Renew the tool lists search serves in the background once they are this old. The default is `86400`.  |  
| `EXECUTOR_TOOL_LISTING_MAX_AGE_SECONDS`  | no  | Never serve an evaluated tool list older than this; `0` evaluates every list. The default is `604800`.  |  
| `EXECUTOR_TOOL_LISTING_LOAD_SECONDS`  | no  | Stop evaluating an app’s tool list after this long when no request is waiting for it; capped at the maximum age. The default is `45`.  |  
| `EXECUTOR_EVALUATION_MEMORY_MB`  | no  | Memory for kept tool lists and app declarations. The default is `256`.  |  
| `EXECUTOR_NPM_REGISTRY`  | no  | npm registry that app builds install packages from. The default is `https://registry.npmjs.org`.  |  
|  `DO_NOT_TRACK` or `EXECUTOR_DISABLE_ANALYTICS`  | no  | Set to `1` to turn off anonymous usage analytics and feedback. See [usage analytics](https://executor.sh/docs/run/usage-analytics).  |  
| `SSO_DISCOVERY_URL`  | no  | OIDC discovery document. Leave it empty to keep SSO off.  |  
|  `SSO_CLIENT_ID`, `SSO_CLIENT_SECRET`  | no  | Credentials for that identity provider.  |  
| `SSO_ALLOWED_DOMAINS`  | no  | Comma-separated email domains allowed to join through SSO.  |  
App code runs in an isolate whose `fetch` reaches only public addresses, the same as Executor Cloud. Requests to your own `BETTER_AUTH_URL` origin go straight to the server and do not use the network. Thus the bundled Executor app works when that origin resolves to a private address, such as a Tailscale name. To let app code reach other private addresses, set `EXECUTOR_APPS_ALLOW_PRIVATE_FETCH=true`. The default is `false`. Every app in the instance shares that network position, so grant it deliberately.
Each app runs in its own Worker for each set of accounts it is called with, and each loaded Worker holds its own memory. The server keeps at most `EXECUTOR_APP_WORKERS` of them loaded. When more are needed, it unloads the ones idle longest; their next call loads them again, which takes longer than a call to a loaded Worker. A Worker that is still handling a call is never unloaded. Raise the limit if many apps are used at the same time and the server has memory to spare; lower it on a small machine.
A Worker that has not been called for `EXECUTOR_APP_WORKER_IDLE_SECONDS` (five minutes by default) is unloaded even below the limit, so an app called once does not keep its memory. Raise it if apps are called every few minutes and the slower first call matters more than memory. Set it to `0` to keep idle Workers loaded until the limit unloads them.
Apps with a database also run their calls in a data Worker, for the accounts they were last called with. Data Workers count against `EXECUTOR_APP_WORKERS` too, so a call of such an app can keep two Workers loaded.
`BETTER_AUTH_URL` must match the scheme, host and port you actually use. If it does not, browser sign-in is rejected as an invalid origin. Railway detection uses `RAILWAY_PUBLIC_DOMAIN`. Origins are never inferred from a request header. Set `BETTER_AUTH_URL` when you use a custom domain.
On a home or office network without TLS, set `BETTER_AUTH_URL` to the plain HTTP address you open, such as `http://192.168.1.20:4400`. Browsers give such a page no secure context, and the dashboard does not need one. App web pages still need an HTTPS origin; see [Serving app web pages](https://executor.sh/docs/run/self-host#serving-app-web-pages).
Keep `<BETTER_AUTH_URL>/api/oauth/callback` reachable; connecting a provider account by OAuth uses it. The SSO callback is `<BETTER_AUTH_URL>/api/auth/callback/sso`.
Executor registers its own OAuth client with each service that offers dynamic registration. Services that accept an OAuth client ID metadata document, such as many MCP servers, can identify Executor by a public document instead. Set `EXECUTOR_OAUTH_CLIENT_METADATA_URL` to `<BETTER_AUTH_URL>/oauth/client-metadata.json` and Executor serves that document. It lists a callback on the document’s own origin, since some services accept no other: `EXECUTOR_OAUTH_CALLBACK_URL` when it is on that origin, otherwise `/api/oauth/callback` there. The service fetches it from the internet, so turn this on only when that URL is reachable publicly over HTTPS. Startup fails for any other address on your own origin. Clients your users already registered or entered stay in use when you turn this on.
The bundled telemetry collector records traces by default. You can export to your own collector instead. See [Tracing](https://executor.sh/docs/run/tracing).
## [Run it](https://executor.sh/docs/run/self-host#run-it)
Use version 2.0.0-beta.58 on Linux AMD64 or ARM64:

```
docker pull ghcr.io/usefulsoftwareco/executor-selfhost:2.0.0-beta.58
docker run -d --name executor-v2 --init --restart unless-stopped \
  -p 127.0.0.1:4400:4400 -v executor-v2-data:/app/data \
  ghcr.io/usefulsoftwareco/executor-selfhost:2.0.0-beta.58
```

Open `http://localhost:4400` and complete the first-run setup. The volume retains your data and keys across container restarts.
To follow the beta channel, use this image tag in the run command. Pull it again before recreating the container to update. Back up the volume before upgrading.

```
docker pull ghcr.io/usefulsoftwareco/executor-selfhost:beta
```

The container publishes port `4400` on loopback only, as `127.0.0.1:4400`. Put your own TLS terminator in front of it and forward to that port, and add `-e BETTER_AUTH_URL=<origin>` to the run command with the exact origin people will open. [Private access with Tailscale](https://executor.sh/docs/run/self-host#private-access-with-tailscale) shows one way.
The server opens its embedded database as soon as it starts. Until that finishes, every request, including the health check at `/health`, gets an immediate `503` with `Executor is starting`. The first boot creates the database, which can take a minute or more on slower hardware such as a NAS. Watch its progress with `docker logs -f executor-v2`: the log says `Executor is still starting` every 15 seconds, then `Executor is ready at <BETTER_AUTH_URL>` once it serves requests. Docker reports the container healthy after that line.
Sign-in and the other auth routes are rate-limited per client address. Behind a reverse proxy every request comes from the proxy, so all clients share its limits. Set `EXECUTOR_TRUSTED_PROXIES` to the addresses your proxies connect from; the Docker image and the Compose build read it. A request from a listed address takes its client from `X-Forwarded-For`, read from the right past every listed address. Each proxy must append the address it received the request from, as Caddy, Traefik and nginx’s `$proxy_add_x_forwarded_for` do. When every listed address is such a proxy and no client connects from one, a client can’t pick its own address by sending that header. Requests from any other address, or with the setting empty, use the connection’s address.
List each proxy’s exact address, or a range that holds only your proxies. Anything that connects from a listed address can choose the address it is limited and recorded under, so do not list a Docker subnet other containers share, and never list `0.0.0.0/0` or `::/0`.
  * A proxy on the host connects from the gateway of the container’s Docker network, often `172.17.0.1` for `docker run` and different under Compose. `docker inspect` on the container shows it as each network’s `Gateway`. The loopback-only port keeps remote clients off, but every process on the host arrives from that same gateway, so listing it trusts all of them.
  * A proxy container connects from its own address. Give it a fixed address and list that.
  * For Cloudflare Tunnel, list the address `cloudflared` connects from, by the same rules: Cloudflare appends each visitor’s address to `X-Forwarded-For` and `cloudflared` passes it on.


Stop it with:

```
docker stop executor-v2
```

The first person to finish setup becomes the owner, and one organization is created. After that, people join through invitations, or through SSO when you have configured it.
## [Health checks](https://executor.sh/docs/run/self-host#health-checks)
`/health` answers `200` once the server is ready. The thread that answers it also runs the rest of the product and commits its storage, syncing each commit to disk before it continues, so on a slow disk every response, `/health` included, can wait seconds behind one commit. With 30 apps running schedules on a desktop disk, `/health` took up to 16.5 seconds (99th percentile 12.9 seconds); on a disk limited to 5 writes a second, up to 34 seconds.
The image’s own check allows 30 seconds a probe and marks the container unhealthy after three failures in a row: a server that stops answering is marked unhealthy within three minutes, and one that never answers from its first boot after about five. 30 seconds covers every stall measured on the desktop disk but not the slowest answer on the throttled one, so on a disk that slow a check can still fail now and then; only three failures in a row count. Give your own probes the same room:
  * **Kubernetes.** A probe’s `timeoutSeconds` defaults to 1 second, which ordinary commit stalls on a slow disk exceed. When a liveness probe fails `failureThreshold` times in a row, the kubelet restarts the container; one failed probe does not. Give a readiness probe the liveness probe’s timeout.

```
startupProbe:
  httpGet: { path: /health, port: 4400 }
  periodSeconds: 10
  timeoutSeconds: 10
  failureThreshold: 18 # about three minutes, whether probes fail at once or time out
livenessProbe:
  httpGet: { path: /health, port: 4400 }
  periodSeconds: 30
  timeoutSeconds: 30
  failureThreshold: 3
```

Until the server is ready, `/health` answers `503` at once, and one success ends the startup probe, so it can wait less than the liveness probe: its 18 attempts take about three minutes either way. With these settings a server that stops answering is restarted 90 to 120 seconds later, or 60 to 90 seconds once its connections are refused, plus the pod’s termination grace period.
  * **Railway** checks `/health` only while a deployment starts, to decide when to send it traffic, and does not probe a running service. Set the path to `/health` and the timeout to 120 seconds.
  * **Docker Compose or another supervisor** with its own check: allow 30 seconds a probe and three failures, for example `timeout: 30s`, `interval: 30s` and `retries: 3`.


## [Deploy on Railway](https://executor.sh/docs/run/self-host#deploy-on-railway)
Create a Railway service from this image:

```
ghcr.io/usefulsoftwareco/executor-selfhost:2.0.0-beta.58
```

  1. Attach a new persistent volume at `/app/data`.
  2. Generate a public domain in the service’s networking settings. Route it to port `8080`, which Railway supplies through `PORT`. If you override `PORT`, use that value.
  3. Set the Railway healthcheck path to `/health`, with a startup timeout of 120 seconds.
  4. Deploy (or redeploy if the service already started). This loads the new public domain into the server. Open that domain to create the first administrator.


No database service or secret variables are needed. Executor reads `RAILWAY_PUBLIC_DOMAIN` and `PORT`. The container prepares the root-owned volume, then runs the server as the unprivileged `executor` user. You do not need `RAILWAY_RUN_UID=0` or a custom start command. Keep one replica per volume.
For a custom domain, set `BETTER_AUTH_URL` to that exact HTTPS origin. App web pages need the additional wildcard domain described below; the dashboard, API, and MCP endpoint use the service domain.
## [Private access with Tailscale](https://executor.sh/docs/run/self-host#private-access-with-tailscale)
Tailscale Serve gives the server a private HTTPS address on your tailnet, with no public DNS, port forwarding or certificate to manage. Install Tailscale on the host that runs Docker, keep the container on loopback, and point Serve at it. This example uses HTTPS port `4443`, for a host where another service already uses `443`:

```
docker run -d --name executor-v2 --init --restart unless-stopped \
  -p 127.0.0.1:4400:4400 -v executor-v2-data:/app/data \
  -e BETTER_AUTH_URL=https://<machine>.<tailnet>.ts.net:4443 \
  ghcr.io/usefulsoftwareco/executor-selfhost:beta
tailscale serve --bg --https=4443 http://127.0.0.1:4400
```

`tailscale serve status` shows the address. `BETTER_AUTH_URL` must match it exactly, including a port other than `443`; without the port, browser sign-in is rejected as an invalid origin. Changing Serve needs administrator rights on the host; on Synology, run it over SSH with `sudo`.
The MCP endpoint is then `https://<machine>.<tailnet>.ts.net:4443/mcp`. Every device that opens the dashboard or runs an MCP client must be on the tailnet. For Codex:

```
codex mcp add executor --url 'https://<machine>.<tailnet>.ts.net:4443/mcp'
codex mcp login executor
```

What works with a tailnet-only address:  
| Feature  | Tailnet only  |  
| --- | --- |  
| Dashboard, MCP endpoint, and client sign-in  | Yes  |  
| Connecting a provider account by OAuth  | Yes. The provider redirects your browser, which is on the tailnet, to `/api/oauth/callback`.  |  
| `EXECUTOR_OAUTH_CLIENT_METADATA_URL`  | No. The service fetches the document from the internet.  |  
| App webhooks  | No. The service delivers them to your origin, so it must reach it.  |  
| App web pages  | No. They need a wildcard domain and certificate, and Tailscale certificates cover only the machine’s own name. See [Serving app web pages](https://executor.sh/docs/run/self-host#serving-app-web-pages).  |  
Tailscale Funnel can publish the address on the internet for the features that need it. Funnel accepts only ports `443`, `8443` and `10000`.
## [Storage](https://executor.sh/docs/run/self-host#storage)
Everything that must survive a restart lives in the named volume `executor-v2-data`, mounted at `/app/data`. This includes the database, app source and builds, app data and generated keys (`auth-secret.key` and `encryption.key`). The key files are readable only by the server user. Back up the whole volume.
The telemetry collector stores telemetry separately at `/app/motel-data` (`EXECUTOR_MOTEL_DATA_DIR`; the name is historical, from Motel, the collector earlier images ran). Replacing the container discards that telemetry by default. Mount a separate volume there if you need to retain it. The collector keeps telemetry for seven days and at most 1 GiB, evicting the oldest first. A busy server reaches 1 GiB first, so it may keep only the last hours of traces. When exports arrive faster than it can store them, it refuses the excess rather than holding it in memory, and it counts every export it does not store; `executor-host telemetry /api/ingest` reports the counts. Images that ran Motel left its store, up to about 1 GiB, in a `motel` folder there; the collector neither reads nor removes it. Without a volume at `/app/motel-data` it went with the old container; with one, delete it by hand with `docker exec executor-v2 rm -rf /app/motel-data/motel`.
If you supply keys through environment variables, keep those values in your secret manager as well; Executor does not save those overrides to disk. Keep the same key source across upgrades. If a saved key is missing or invalid for an existing database, startup fails instead of creating a replacement. Restore the original key. Changing the encryption key makes existing credentials unreadable.
Back up by snapshotting that volume. Do not remove it when you update the image. Before updating, stop the container and back up the volume. Pull the new image, remove only the stopped container with `docker rm executor-v2`, and repeat the run command with the same volume and secrets.
## [Build from source](https://executor.sh/docs/run/self-host#build-from-source)
The public repository includes a Compose setup that builds this release locally:

```
git clone --depth 1 --branch 'executor@2.0.0-beta.58' https://github.com/UsefulSoftwareCo/executor.git executor-v2
cd executor-v2
docker compose -f apps/hosted/self-host/compose.yaml build --build-arg EXECUTOR_BUILD_VERSION=2.0.0-beta.58
docker compose -f apps/hosted/self-host/compose.yaml up -d
```

Compose also works without environment variables. This setup uses a separate named volume, `pglite-data`; do not confuse it with the published-image example above.
## [Serving app web pages](https://executor.sh/docs/run/self-host#serving-app-web-pages)
Some apps ship a web page. Set `EXECUTOR_APP_UI_BASE_URL` to an HTTPS origin with no trailing slash, and point a wildcard DNS record and certificate at your proxy:

```
EXECUTOR_APP_UI_BASE_URL=https://apps.example.net
```

Each page is served at `<app-slug>--<organization-slug>.<base>`, forwarded to container port 4400. That whole first label must fit in 63 characters, so keep app and organization slugs short. On localhost the origin is derived for you and you do not need to set this.
## [Running without Docker](https://executor.sh/docs/run/self-host#running-without-docker)
The source checkout includes a native development server that runs with Bun. The published Docker image uses workerd. Native development data persists under `.local/hosted`; set `EXECUTOR_DATA_DIR` to choose a different parent directory. `HOST` defaults to `0.0.0.0` and `PORT` to `4400`.
Self-host needs no `DATABASE_URL`, no separate Postgres, and no migration command.
## [Connect an agent](https://executor.sh/docs/run/self-host#connect-an-agent)
The MCP endpoint is `<your origin>/mcp`. Sign-in happens in the browser, the same way as hosted. See [Add an MCP client](https://executor.sh/docs/mcp-clients).
## [Move from a local Executor](https://executor.sh/docs/run/self-host#move-from-a-local-executor)
A self-hosted server starts empty. Nothing is copied from the local Executor on your computer or from Executor 1, and the two keep running separately.
  1. **Add your apps again.** Install them from **Add app**. To deploy your own, sign in with `executor apps login --host <your origin>`, then pass the same `--host` to the other `executor apps` commands.
  2. **Connect your accounts again.** Credentials are encrypted with each server’s own key and do not transfer. Connect each account from its app’s page.
  3. **Back up the new server.** Its apps, accounts, credentials and app data all live in the data volume, together with the keys that decrypt them. Back up the whole volume as described in [Storage](https://executor.sh/docs/run/self-host#storage).
  4. **Replace each client’s old entry.** Remove the local or Executor 1 entry first; one that starts `executor mcp` belongs to Executor 1, which served MCP over stdio. For Codex, run `codex mcp remove executor`, then add your endpoint as in [Connect an agent](https://executor.sh/docs/run/self-host#connect-an-agent). For Claude Code, run `claude mcp remove executor --scope user`. The [Executor 1 commands](https://executor.sh/docs/run/cli#coming-from-executor-1) map to their replacements.
  5. **Start a new client session.** Most clients load MCP servers only when a session starts.
  6. **Check it works.** Ask the agent to [search the tools](https://executor.sh/docs/mcp-clients#check-that-it-worked), then to call one read-only tool from an app you added, such as a list or search tool.


Was this page helpful?
YesNo
Thanks for your feedback!
[PreviousCommand line](https://executor.sh/docs/run/cli)[NextTracing](https://executor.sh/docs/run/tracing)
On this page
  * [Configure it](https://executor.sh/docs/run/self-host#configure-it)
  * [Run it](https://executor.sh/docs/run/self-host#run-it)
  * [Health checks](https://executor.sh/docs/run/self-host#health-checks)
  * [Deploy on Railway](https://executor.sh/docs/run/self-host#deploy-on-railway)
  * [Private access with Tailscale](https://executor.sh/docs/run/self-host#private-access-with-tailscale)
  * [Storage](https://executor.sh/docs/run/self-host#storage)
  * [Build from source](https://executor.sh/docs/run/self-host#build-from-source)
  * [Serving app web pages](https://executor.sh/docs/run/self-host#serving-app-web-pages)
  * [Running without Docker](https://executor.sh/docs/run/self-host#running-without-docker)
  * [Connect an agent](https://executor.sh/docs/run/self-host#connect-an-agent)
  * [Move from a local Executor](https://executor.sh/docs/run/self-host#move-from-a-local-executor)


Scroll to topCopy as MarkdownOpen in chat
[Open in v0](https://v0.app?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Frun%2Fself-host.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)
* * *
[Open in ChatGPT](https://chatgpt.com/?hints=search&prompt=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Frun%2Fself-host.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Frun%2Fself-host.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in T3 Chat](https://t3.chat/new?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Frun%2Fself-host.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in Scira](https://scira.ai/?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Frun%2Fself-host.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in Cursor](https://cursor.com/link/prompt?text=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Frun%2Fself-host.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)
![](https://executor.sh/docs/favicon-192.png)executor© 2026
[Docs](https://executor.sh/docs)[Blog](https://executor.sh/blog)[GitHub](https://github.com/UsefulSoftwareCo/executor)[Privacy](https://executor.sh/privacy)[Terms](https://executor.sh/terms)
