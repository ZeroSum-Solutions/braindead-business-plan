<!-- SOURCE_URL: https://docs.composio.dev/docs/authentication -->
<!-- TITLE: Authentication | Composio -->
<!-- PAGE_DATE:  -->
<!-- FETCHED_VIA: crawl4ai-local -->
<!-- HTTP_STATUS: 200 -->

[![Composio](https://docs.composio.dev/Composio%20Logo.svg?dpl=dpl_L3mKE2hFkRGPPeD14zFdPpbJWh7E)![Composio](https://docs.composio.dev/Composio%20Logo%20Dark.svg?dpl=dpl_L3mKE2hFkRGPPeD14zFdPpbJWh7E)](https://docs.composio.dev/)Platform
  * [Docs](https://docs.composio.dev/docs)
  * [Knowledge Base](https://docs.composio.dev/kb)
  * [Examples](https://docs.composio.dev/examples)
  * [Toolkits](https://docs.composio.dev/toolkits)
  * [Reference ](https://docs.composio.dev/reference)


Search
`⌘``K`
Ask AI
`⌘``I`
  * [](https://github.com/composiohq/composio)
  * [](https://x.com/composiodevs)
  * [Playground](https://dashboard.composio.dev/~/project/playground?utm_source=docs&utm_medium=navbar&utm_campaign=playground)


[](https://docs.composio.dev/)
[](https://docs.composio.dev/)
Get started
Agent setup
[Quickstart](https://docs.composio.dev/docs/quickstart)
[SDKs and frameworks](https://docs.composio.dev/docs/providers)
Build
[Sessions](https://docs.composio.dev/docs/how-composio-works)
[Toolkits & Tools](https://docs.composio.dev/docs/toolkits)
[Governance](https://docs.composio.dev/docs/governance/tool-hints)
[Authentication](https://docs.composio.dev/docs/authentication)
[Authentication with Composio](https://docs.composio.dev/docs/authentication)[Managed authentication for your own tools](https://docs.composio.dev/docs/authentication/managed-auth-for-custom-tools)[Multiple connected accounts](https://docs.composio.dev/docs/authentication/managing-multiple-connected-accounts)[When a session can't find a connected account](https://docs.composio.dev/docs/authentication/session-cant-find-account)[Controlling scopes](https://docs.composio.dev/docs/authentication/controlling-scopes)[Manual auth management](https://docs.composio.dev/docs/authentication/manually-authenticating)[Programmatic auth configs](https://docs.composio.dev/docs/authentication/programmatic-auth-configs)[Importing existing connections](https://docs.composio.dev/docs/authentication/importing-existing-connections)
[Skills](https://docs.composio.dev/docs/skills)
[Triggers](https://docs.composio.dev/docs/triggers)
Customize
[Extend sessions](https://docs.composio.dev/docs/extending-sessions/proxy-execute)
Sandboxes
[Guides & Examples](https://docs.composio.dev/docs/consumer-agents)
Ship
[Move from prototype to production](https://docs.composio.dev/docs/production-readiness)[White-labeling authentication](https://docs.composio.dev/docs/authentication/white-labeling-authentication)
Production readiness
Security and data
Reference and Migration
[API reference](https://docs.composio.dev/reference)
[Migration and legacy](https://docs.composio.dev/docs/sessions-vs-direct-execution)
Shared resources
[Build with the Composio skill](https://docs.composio.dev/docs/using-composio-skill)
# Authentication
Copy page
Composio organizes everything around your **users**. A user is whoever your agent acts on behalf of: a person in your app, identified by a [`userID`](https://docs.composio.dev/docs/how-composio-works) you choose. Authentication is always per user. Each user connects their own accounts, their Gmail, their GitHub, their Slack, and Composio stores and refreshes those credentials against that `userID`.
This is the core idea: your agent runs the same tools for many people, and every tool call runs as a specific user against that user's connected accounts. User A's agent never touches user B's data. You pass the `userID` when you create a session, and Composio handles the auth from there.
Because connections are stored under the `userID`, use a stable identifier, like your database ID, never one that can change.
### userID best practices
Your users connect their accounts through a secure [Connect Link](https://docs.composio.dev/reference/api-reference/connected-accounts/postConnectedAccountsLink), and Composio manages their tokens for you.
Already have your own tools or agent framework? Follow [Managed authentication for your own tools](https://docs.composio.dev/docs/authentication/managed-auth-for-custom-tools) to connect users and call provider APIs without handling their tokens. You don't need predefined Composio tools, MCP, or an LLM.
~/projects/composio
replay
active connections
![Gmail](https://logos.composio.dev/api/gmail)ops@acme.comwork
## [Where credentials live](https://docs.composio.dev/docs/authentication#where-credentials-live)
When users connect through a Connect Link and your agent acts through tools, your application never handles their OAuth tokens. Composio stores each connected account's credentials encrypted at rest and refreshes OAuth tokens before they expire. When your agent calls a tool, your backend sends a user ID or connected account ID plus the tool arguments. Composio adds the credential to the provider request server-side and returns the provider's response. Your application and the model receive tool results, not tokens.
  * **No token export.** Connected-account API responses redact credentials by default, for both Composio-managed and custom auth configs. Reading account state isn't a supported way to retrieve tokens.
  * **Raw API access without the token.** For endpoints a tool doesn't cover, [Proxy Execute](https://docs.composio.dev/docs/extending-sessions/proxy-execute) sends an authenticated request to the provider and returns the response. It requires its own API key permission.
  * **Least-privilege keys and sessions.** [Scoped API keys](https://docs.composio.dev/reference/authenticating-to-composio/project-api-key-permissions) separate session management from tool execution, and [session configuration](https://docs.composio.dev/docs/configuring-sessions) limits which toolkits and tools an agent can call.
  * **Custody you choose.** In the default Composio Cloud deployment, Composio holds the encrypted credentials. Private VPC, self-hosted, and customer-managed key deployments change that boundary. With customer-managed keys, a proxy in your cloud decrypts credentials under your KMS keys, and Composio doesn't hold the key material.


If you [import existing credentials](https://docs.composio.dev/docs/authentication/importing-existing-connections), your application handles those tokens once before sending them to Composio. See [Token custody architecture](https://docs.composio.dev/docs/security/token-custody) for the full request flow, redaction scope, and [deployment options](https://docs.composio.dev/docs/security/token-custody#deployment-options).
## [How Composio handles authentication](https://docs.composio.dev/docs/authentication#how-composio-handles-authentication)
Every session includes the [`COMPOSIO_MANAGE_CONNECTIONS`](https://docs.composio.dev/toolkits/meta-tools/manage_connections) meta tool. When a tool needs an account, it reads the toolkit's **auth config** (how that toolkit authenticates: method, scopes, credentials), creates a connection, and returns a secure [Connect Link](https://docs.composio.dev/reference/api-reference/connected-accounts/postConnectedAccountsLink). This works for all Composio managed connections, so you don't have to set up any OAuth credentials yourself.
The user signs in on the hosted link and Composio stores the resulting connected account. Credentials never pass through your app or the model, so it's safe to surface the link right in the chat.
You only need a [custom auth config](https://docs.composio.dev/docs/authentication/custom-app-vs-managed-app) to bring your own OAuth app, request specific scopes, or use a toolkit without managed auth.
## [In-chat authentication](https://docs.composio.dev/docs/authentication#in-chat-authentication)
The agent posts the Connect Link straight into the conversation. The user clicks it, signs in, and the agent retries the tool and continues. No auth UI for you to build.
agent
❯Summarize my emails from today
⏺COMPOSIO_MANAGE_CONNECTIONS
⎿Gmail not connected — sent Connect Link
Connect your Gmail account to continue:
<https://connect.composio.dev/link/ln_abc123>
⏺COMPOSIO_WAIT_FOR_CONNECTIONS
⎿✓ Gmail connected
⏺GMAIL_FETCH_EMAILS
⎿12 emails
Here's a summary of your emails from today...
❯
You can also call `COMPOSIO_MANAGE_CONNECTIONS` yourself, intercept the Connect Link, and surface it wherever you need: DM it to the user, render it in your own UI, or email it. See [redirect auth links](https://docs.composio.dev/examples/general-agent-with-pi#redirect-auth-links) for a worked example.
### [Render connection links as cards](https://docs.composio.dev/docs/authentication#render-connection-links-as-cards)
Your chat UI can render the result of `COMPOSIO_MANAGE_CONNECTIONS` as a card with a connect button. Keep the returned URL unchanged. The button opens the hosted authentication flow; you control the card's layout and copy.
In your chat's tool-result renderer, pass the decoded JSON result for `COMPOSIO_MANAGE_CONNECTIONS` to this React component. It reads `data.results`, a map of toolkit connection results, and handles `initiated`, `active`, and `failed` states. Install `zod` alongside React to validate the tool result at the UI boundary.
ConnectionCards.tsx

```
import { z } from 'zod';

const connectionResultSchema = z.object({
  successful: z.literal(true),
  data: z.object({
    results: z.record(z.string(), z.object({
      toolkit: z.string(),
      status: z.enum(['initiated', 'active', 'failed']),
      redirect_url: z.url({ protocol: /^https$/ }).nullish(),
      error_message: z.string().nullish(),
    })),
  }),
});

export function ConnectionCards({ result }: { result: unknown }) {
  const parsed = connectionResultSchema.safeParse(result);
  if (!parsed.success) {
    return <p role="alert">Could not load connections. Please try again.</p>;
  }

  return (
    <div>
      {Object.entries(parsed.data.data.results).map(([slug, connection]) => (
        <article key={slug} aria-label={`${connection.toolkit} connection`}
          style={{ border: '1px solid #888', borderRadius: 12, padding: 16, marginBottom: 12 }}>
          <h3>{connection.toolkit}</h3>
          {connection.status === 'active' ? (
            <p>Connected</p>
          ) : connection.status === 'initiated' && connection.redirect_url ? (
            <>
              <p>Connect your account to continue.</p>
              <a href={connection.redirect_url} target="_blank" rel="noopener noreferrer">
                Connect {connection.toolkit} (opens in a new tab)
              </a>
            </>
          ) : (
            <p role="alert">{connection.error_message ?? 'Could not start the connection. Please try again.'}</p>
          )}
        </article>
      ))}
    </div>
  );
}
```

For example, this tool result produces a GitHub card with a connect button. The URL is a placeholder; use the URL from the actual tool result.

```
{
  "successful": true,
  "data": {
    "message": "Complete authentication to continue.",
    "results": {
      "github": {
        "toolkit": "github",
        "status": "initiated",
        "redirect_url": "https://connect.composio.dev/link/ln_example"
      }
    }
  }
}
```

Route the structured tool result to the card before converting tool output to chat text. With SDK-executed session tools, `session.tools({ afterExecute })` lets your server inspect the result before the model sees it. Send it only to the authenticated user's chat through your app's existing transport. MCP clients need to handle rendering in the client because SDK modifiers don't run [over MCP](https://docs.composio.dev/docs/sessions-via-mcp#trade-offs).
Opening the link does not mean the account is connected. After the user finishes authentication, call `COMPOSIO_MANAGE_CONNECTIONS` again for the same toolkit and session. Update the card from the new result and resume app tool calls only when the toolkit's status is `active`. You can use the [callback URL](https://docs.composio.dev/docs/authentication#custom-callback-url) below to return the user to your app.
For your own credential forms or OAuth flow, see [White-labeling authentication](https://docs.composio.dev/docs/authentication/white-labeling-authentication).
### [Custom callback URL](https://docs.composio.dev/docs/authentication#custom-callback-url)
To send users back to your app after they connect, pass a `callback_url`:
PythonTypeScriptAPI

```
session = composio.create(
    user_id="user_123",
    manage_connections={"callback_url": "https://yourapp.com/chat"},
)
```

## [Manually triggering authentication](https://docs.composio.dev/docs/authentication#manually-triggering-authentication)
Don't want to wait for the agent? Call `session.authorize()` to generate a Connect Link on demand, for onboarding, a settings page, or a pre-flight check before a task.
### [Manual auth management `session.authorize()`, callback URLs, connection status, and disabling in-chat prompts](https://docs.composio.dev/docs/authentication/manually-authenticating)
## [Behind the scenes](https://docs.composio.dev/docs/authentication#behind-the-scenes)
Composio manages authentication with **auth configs**. An [auth config](https://docs.composio.dev/reference/api-reference/auth-configs) is a blueprint for how a toolkit authenticates across all your users. It defines three things:
  * **Authentication method** : OAuth2, Bearer token, API key, or Basic Auth
  * **Scopes** : what actions your tools can perform
  * **Credentials** : your own app credentials, or Composio's managed auth


Composio creates one auth config per toolkit and applies it to every user who connects that toolkit. Most toolkits use Composio managed auth, so you don't create or configure anything. Managed auth works in production. If your usage grows, you may run into shared provider rate limits, and your own OAuth app gives you dedicated ones. You only need a [custom auth config](https://docs.composio.dev/docs/authentication/custom-app-vs-managed-app) to use your own OAuth app or customize scopes.
![](https://logos.composio.dev/api/gmail)`ac_gmail_oauth2`
One OAuth2 blueprint: auth method, scopes, and credentials. Reused for every user who connects Gmail.
U`user_1`
  * ![](https://logos.composio.dev/api/gmail)Work Gmail`ca_1a2b3c`
  * ![](https://logos.composio.dev/api/gmail)Personal Gmail`ca_4d5e6f`


U`user_2`
  * ![](https://logos.composio.dev/api/gmail)Gmail`ca_7g8h9i`


one auth config → a connected account per user, fully isolated
When a user authenticates, Composio creates a [connected account](https://docs.composio.dev/reference/api-reference/connected-accounts): their credentials (OAuth tokens or API keys) linked to your userID. Each user can have multiple, even for the same toolkit (e.g. work and personal Gmail).
### [Connection lifecycle](https://docs.composio.dev/docs/authentication#connection-lifecycle)
For OAuth, Composio refreshes access tokens automatically before they expire, so connections stay `ACTIVE` with no work from you. If a refresh token is revoked or expires, the connection moves to `EXPIRED` and the user has to reconnect.
![Composio](https://docs.composio.dev/Composio%20Logo.svg)![Composio](https://docs.composio.dev/Composio%20Logo%20Dark.svg)
every 30 min
![](https://logos.composio.dev/api/gmail)Gmail`work@acme.com`
ACTIVE`oauth · ••••9f3a`refreshed
![](https://logos.composio.dev/api/notion)Notion`acme-workspace`
ACTIVE`oauth · ••••2c7d`refreshed
![](https://logos.composio.dev/api/github)GitHub`acme-bot`
ACTIVE`oauth · ••••b18e`refreshed
Composio rotates every connection’s token on a schedule → connections stay ACTIVE with no work from you
Catch this before a tool call fails by subscribing to the `composio.connected_account.expired` event on a [webhook subscription](https://docs.composio.dev/reference/api-reference/webhook-subscriptions). When it fires, send the user a fresh Connect Link to re-authenticate:
PythonTypeScriptAPI

```
session = composio.create(user_id="user_123")
connection_request = session.authorize("gmail")

# Send this URL to the user (email, in-app notification, etc.)
print(connection_request.redirect_url)
```

## [Authentication guides](https://docs.composio.dev/docs/authentication#authentication-guides)
### [Manual auth management Generate Connect Links yourself, check connection status, and disable in-chat prompts.](https://docs.composio.dev/docs/authentication/manually-authenticating)### [Multiple connected accounts Let one user choose between work, personal, or other accounts.](https://docs.composio.dev/docs/authentication/managing-multiple-connected-accounts)### [Shared connections Share one connected account with a controlled set of users.](https://docs.composio.dev/docs/extending-sessions/shared-connections)### [Import existing connections Bring credentials your application already stores into Composio.](https://docs.composio.dev/docs/authentication/importing-existing-connections)### [Managed vs custom auth Decide whether to use Composio credentials or your own OAuth app.](https://docs.composio.dev/docs/authentication/custom-app-vs-managed-app)### [Programmatic auth configs Create auth configs in code and attach them to sessions.](https://docs.composio.dev/docs/authentication/programmatic-auth-configs)### [Control OAuth scopes Choose the permissions requested when a user connects.](https://docs.composio.dev/docs/authentication/controlling-scopes)### [White-label authentication Use your own OAuth app and remove Composio branding.](https://docs.composio.dev/docs/authentication/white-labeling-authentication)
[Edit this page on GitHub](https://github.com/ComposioHQ/composio/blob/next/docs/content/docs/authentication/index.mdx)
### On this page
[Where credentials live](https://docs.composio.dev/docs/authentication#where-credentials-live)[How Composio handles authentication](https://docs.composio.dev/docs/authentication#how-composio-handles-authentication)[In-chat authentication](https://docs.composio.dev/docs/authentication#in-chat-authentication)[Render connection links as cards](https://docs.composio.dev/docs/authentication#render-connection-links-as-cards)[Custom callback URL](https://docs.composio.dev/docs/authentication#custom-callback-url)[Manually triggering authentication](https://docs.composio.dev/docs/authentication#manually-triggering-authentication)[Behind the scenes](https://docs.composio.dev/docs/authentication#behind-the-scenes)[Connection lifecycle](https://docs.composio.dev/docs/authentication#connection-lifecycle)[Authentication guides](https://docs.composio.dev/docs/authentication#authentication-guides)
