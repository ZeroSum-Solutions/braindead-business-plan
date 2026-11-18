<!-- SOURCE_URL: https://docs.composio.dev/docs/triggers -->
<!-- TITLE: Triggers | Composio -->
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
[Skills](https://docs.composio.dev/docs/skills)
[Triggers](https://docs.composio.dev/docs/triggers)
[Triggers](https://docs.composio.dev/docs/triggers)
Set up triggers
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
# Triggers
Copy page
When something happens in a connected app (a new Slack message, a GitHub commit, an incoming email), a **trigger** sends that event to your app as a structured payload. You write the handler. Composio handles the connection to the provider, delivery, retries, and signing.
triggers.deliveryone webhook URL
Connected apps
  * ![](https://logos.composio.dev/api/github)GitHubrealtime
  * ![](https://logos.composio.dev/api/slack)Slackrealtime
  * ![](https://logos.composio.dev/api/gmail)Gmailpolling


![Composio](https://docs.composio.dev/Composio%20Logo.svg)![Composio](https://docs.composio.dev/Composio%20Logo%20Dark.svg)
Your application
Your webhook URL
POST /webhooks/composio
One URL receives every event.
app event → Composio → your webhook URL
## [Where events arrive](https://docs.composio.dev/docs/triggers#where-events-arrive)
Composio delivers every event to one destination you control: your webhook URL. You register it once per project, and Composio `POST`s every trigger event there, signed so you can verify it.
## [Realtime vs polling](https://docs.composio.dev/docs/triggers#realtime-vs-polling)
Under the hood, Composio learns about events in one of two ways. It only affects how quickly an event reaches you.  
| Kind  | How Composio learns about the event  | Latency  | Examples  |  
| --- | --- | --- | --- |  
| **Realtime**  | The provider pushes the event to Composio the moment it happens.  | Near-instant  | Slack, Asana, Notion, Outlook, Gmail, Google Calendar  |  
| **Polling**  | Composio checks the provider on a schedule.  | Up to the trigger's polling interval, 2 min by default  | Google Drive, Google Sheets, OneDrive  |  
Most trigger types use one kind. Some, including the Gmail and Google Calendar triggers, support both: Composio uses realtime delivery whenever it can, and you can choose with `type`. See [Choosing webhook or polling](https://docs.composio.dev/docs/setting-up-triggers/creating-triggers#choosing-webhook-or-polling).
Either way, the event lands in the same place: your subscription or webhook URL, in the same payload shape.
If you **bring your own OAuth app** , some providers only deliver to URLs registered on that app, so you register Composio's ingress URL there once. See [Custom OAuth webhooks](https://docs.composio.dev/docs/setting-up-triggers/custom-oauth-webhooks).
## [Trigger types and instances](https://docs.composio.dev/docs/triggers#trigger-types-and-instances)
A **trigger type** is a kind of event you can listen for, like `GITHUB_COMMIT_EVENT` or a new Slack message. Each toolkit has its own set.
A **trigger instance** is a trigger type you've activated for one [user's connected account](https://docs.composio.dev/docs/how-composio-works). It has its own `ti_*` ID that you can enable, disable, or delete independently.
## [Working with triggers](https://docs.composio.dev/docs/triggers#working-with-triggers)
  1. **Authenticate** the user for the toolkit: an [auth config](https://docs.composio.dev/docs/authentication#behind-the-scenes) and a [connected account](https://docs.composio.dev/docs/authentication). See [Authentication](https://docs.composio.dev/docs/authentication).
  2. **Create** a trigger for the user's connected account. See [Creating triggers](https://docs.composio.dev/docs/setting-up-triggers/creating-triggers).
  3. **Receive** its events: locally with `subscribe()`, or in production at your webhook URL. See [Receiving events](https://docs.composio.dev/docs/setting-up-triggers/subscribing-to-events).
  4. **Manage** triggers: enable, disable, or delete. See [Managing triggers](https://docs.composio.dev/docs/setting-up-triggers/managing-triggers).


## [Next](https://docs.composio.dev/docs/triggers#next)
### [Creating triggers Activate a trigger for a user so events start flowing](https://docs.composio.dev/docs/setting-up-triggers/creating-triggers)
[Edit this page on GitHub](https://github.com/ComposioHQ/composio/blob/next/docs/content/docs/triggers.mdx)
### On this page
[Where events arrive](https://docs.composio.dev/docs/triggers#where-events-arrive)[Realtime vs polling](https://docs.composio.dev/docs/triggers#realtime-vs-polling)[Trigger types and instances](https://docs.composio.dev/docs/triggers#trigger-types-and-instances)[Working with triggers](https://docs.composio.dev/docs/triggers#working-with-triggers)[Next](https://docs.composio.dev/docs/triggers#next)
