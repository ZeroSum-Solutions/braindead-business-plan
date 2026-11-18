<!-- SOURCE_URL: https://executor.sh/docs/mcp -->
<!-- TITLE: The MCP endpoint - Executor docs -->
<!-- PAGE_DATE:  -->
<!-- FETCHED_VIA: crawl4ai-local -->
<!-- HTTP_STATUS: 200 -->

[Skip to content](https://executor.sh/docs/mcp#blume-content)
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


Agents and MCPOn this page
  * [The tools](https://executor.sh/docs/mcp#the-tools)
  * [Direct calls](https://executor.sh/docs/mcp#direct-calls)
  * [Codemode](https://executor.sh/docs/mcp#codemode)
  * [Signing in from the browser](https://executor.sh/docs/mcp#signing-in-from-the-browser)
  * [Scoped connections](https://executor.sh/docs/mcp#scoped-connections)
  * [Elicitation modes](https://executor.sh/docs/mcp#elicitation-modes)
  * [From a shell](https://executor.sh/docs/mcp#from-a-shell)
  * [What is coming later](https://executor.sh/docs/mcp#what-is-coming-later)


# The MCP endpoint
One endpoint gives an agent every app you have configured, without putting a credential in the agent. Codemode, sign-in and elicitation modes explained.
Executor serves one MCP endpoint at `/mcp`. Every app you have configured is reachable through it. You do not add one MCP server per service, and you do not paste a credential into the agent.
  * Hosted: `https://mcp.executor.sh/mcp`
  * Self-host: `<your origin>/mcp`
  * Local: `http://127.0.0.1:4312/mcp`


The transport is streamable HTTP. See [Add an MCP client](https://executor.sh/docs/mcp-clients) for the exact setup commands. For a client that starts a command instead, `executor mcp` serves the same endpoint over stdio; see [From a shell](https://executor.sh/docs/mcp#from-a-shell).
## [The tools](https://executor.sh/docs/mcp#the-tools)
The endpoint does not expose one MCP tool per app tool. However many apps you add, the tool list stays the same size. When a client connects, the server’s MCP instructions introduce Executor to the agent. They are the Executor app’s `executor` skill, which points to its `code-mode` and `app-authoring` skills.
  * **`skills`**reads the instructions an app ships. Call`skills({})` for a list of what is visible, `skills({ app: "support-inbox" })` for one app’s skills, and `skills({ app: "support-inbox", name: "triage" })` to read one. It connects no account and runs no code.
  * **`search`**finds app tools by words in their paths, descriptions and labels, and returns each tool’s exact path and input type.
  * **`describe`**returns the whole description and signature of tools at exact paths from`search`.
  * **`call`**calls tools directly by path. Pass one`{ path, input }` as `calls`, or an array of independent calls, which run concurrently.
  * **`execute`**runs a JavaScript program over your apps.
  * **`resume`**continues a call or program that paused for an approval or for input. It is not present in native mode, where the client answers in place.


## [Direct calls](https://executor.sh/docs/mcp#direct-calls)
For one or a few calls, an agent needs no program:

```
{ "calls": [{ "path": "tools.vercel.listProjects", "input": {} }] }
```

`call` returns each call’s outcome in order, with `ok` and its `value` or `error`. One failed call does not stop the others. An unknown path comes back with the closest paths. Results come back whole, however large; `execute` can return only the fields you need. Approvals and input pause `call` exactly as they pause `execute`, except in [native mode](https://executor.sh/docs/mcp#elicitation-modes): there `call` is marked destructive and open-world, so your MCP client confirms each call before it runs, and that confirmation answers the apps’ approval policies. Tool input still opens the client’s prompt.
## [Codemode](https://executor.sh/docs/mcp#codemode)
`execute` is for work where one result feeds another call, or a large result should be reduced before it reaches the agent. The agent writes a short JavaScript program; Executor runs it in a sandboxed interpreter and returns what the program returns.
Inside the program, app tools are ordinary async functions:

```
return await tools.search({ query: "vercel projects" });
```

Search returns a page of tools: each one’s exact callable path, the first line of its description and its input type. Each app and its linked accounts are listed once. `tools.search(next)`, with the returned `next` as the whole input, reads the following page, and `tools.search.describe({ paths })` returns a tool’s whole signature, including its output type. Every app is called by its slug, `tools.<app>.<tool>`. A call uses the accounts you linked to the app: one for each single-account requirement, and every linked account for a `.many()` requirement. An app’s own accounts, linked for everyone by people who can edit it, fill its app account requirements for every caller; search and `$accounts` describe only the accounts you link. Calls never choose accounts; an input with `$accounts` fails with `AccountChoiceUnsupported`. To use another account, link it on the app’s **Accounts** tab.

```
const projects = await tools.vercel.listProjects({});
return projects.projects.map((project) => project.name);
```

The agent can call several tools, join the results and return only the part it needs. That is the point: the whole result set never has to pass through the model’s context.
A remote MCP tool returns its whole MCP result: `content`, `structuredContent` and `isError`. A server that returns `structuredContent` usually repeats it as JSON text in `content`; Executor drops that copy, so read `structuredContent`. Other content stays as the server sent it. `isError: true` is the tool saying it failed. The call returns that result instead of throwing, so programs that read `isError` keep working, and the result’s `toolCalls` lists the call with outcome `failure`. The server may still have made changes. `call` lists it the same way. An outcome of `success` only means no tool error was reported; check the result before treating its action as done.
Images, audio and files reach the agent as MCP content, not base64 text. Wherever the value `execute`, `call` or `resume` returns holds `{ type: "image", mimeType, data }`, `{ type: "audio", mimeType, data }` or an embedded resource with binary contents, `{ type: "resource", resource: { uri, mimeType, blob } }`, with its bytes in standard or URL-safe base64, the response carries that block as its own MCP content after the JSON text, once even if the value repeats it. The JSON keeps the block without its bytes, plus `contentIndex`, the block’s index in the response’s `content`. MCP image and audio results, such as screenshots, already have that shape. Each client decides how to present a resource; Claude Code, for example, saves it as a file the model can open, so a PDF attachment can be read. A text resource stays in the JSON. A program can show bytes a tool returns another way, such as `{ base64 }`, by returning them in one of these shapes. Inside a program the block is whole, so its data can be passed on to another tool. The `executor call`, `execute` and `resume` commands write each block to a file, in a new temporary directory or the one `--files` names, and print its `path` beside its `contentIndex`.
The interpreter has no `fetch`, no `process`, no filesystem, no timers and no imports. Its only way out is a tool call, which enters the trusted runtime where your credentials live. Limits are cooperative, not process isolation. Discovery is not cached across changes, so run `tools.search` again in a new `execute` after you add or reconfigure an app.
Some limits are fixed by the server and a client cannot raise them: 65,536 characters of program source, 100 tool calls and 5 minutes. Executor does not limit the size of a result. The runtime limits one value crossing between an app and Executor, such as a tool’s result, to 32 MiB, and on Cloud a result of a few tens of megabytes can pass the MCP session’s 128 MB memory. Failures Executor recognizes at these limits return an error naming the likely limit, never a cut value. A failure that loses the response first, such as a 64 MiB value on Cloud, can end with no answer before the client’s timeout. Time spent waiting for your approval or input does not count toward the 5 minutes. Execute returns the result when the program ends, or sooner with a request for approval or input when the program pauses. An MCP client with a shorter tool-call timeout, often 60 seconds, may give up and cancel the program.
## [Signing in from the browser](https://executor.sh/docs/mcp#signing-in-from-the-browser)
Hosted and self-host use OAuth. Your client registers itself, opens your browser at `/mcp/authorize`, and you sign in there. You then choose an organization and approve the connection. The client receives a token; it never receives your password or your accounts.
The grant that comes back is bound to one [organization](https://executor.sh/docs/concepts/organizations-and-access). Switching organization in the dashboard later does not retarget an existing connection, including after the token refreshes. To use a second organization, connect again and approve it separately.
Every request revalidates the token, the approval and your current membership. A revoked grant returns 401. Losing membership returns 403.
On the same screen you choose what the agent reaches, every app available to you or one of your [scoped connections](https://executor.sh/docs/mcp#scoped-connections), and its [mode](https://executor.sh/docs/mcp#elicitation-modes). The URL the client was given only preselects these choices. The grant keeps what you chose: every request reads it from the grant, whatever URL the client later uses, so changing the URL never widens access or weakens approvals. To check what a token reaches, send it to `GET /mcp/whoami`.
## [Scoped connections](https://executor.sh/docs/mcp#scoped-connections)
A **scoped connection** is a named MCP URL that reaches only what you turned on. Create one under **Scoped connections** on the dashboard’s Connect page. For each app, choose which of the accounts you linked to it the connection runs as, or none for an app without accounts, and which tools it exposes: all tools, read-only tools, or the tools you pick. All and read-only include tools the app adds later. Approval rules still come from each app’s code. A connection never lists the accounts linked to an app for everyone: access to the app authorizes them.
Each connection has its own URL, `/mcp?connection=<id>`, which still works: a client that signs in there finds the connection already chosen. You can also choose the connection when signing in at the plain `/mcp` URL. Either way the grant follows the connection: edits apply to connected agents at once, and revoking the connection revokes every grant issued through it. Personal access tokens and the local server key are not limited by a connection; they keep full access at the plain URL and are refused at a connection’s URL.
An agent can list your scoped connections with the Executor app, but creating, editing and revoking them happens on the dashboard, so an agent never widens its own access.
On hosted and self-host, **Connected agents** on the same page lists each client you approved, with the apps it can reach, and revokes its grant.
## [Elicitation modes](https://executor.sh/docs/mcp#elicitation-modes)
When a tool needs an approval, or needs input, Executor has to ask you. Where that question appears depends on the mode, which you choose when signing in and which the grant then keeps. The sign-in page preselects `automatic` for the plain `/mcp` URL, and the named mode for a URL with `elicitation_mode`.  
| Mode  | URL  | Where you answer  |  
| --- | --- | --- |  
| `automatic`  | `/mcp?elicitation_mode=automatic`  | Nowhere. Executor approves tool calls at once; your agent’s own permission prompt for `call` or `execute` is the check. A question a running tool asks still reaches the agent, as in `model` mode.  |  
| `model`  | `/mcp`  | The agent shows you the request and calls `resume` with your answer.  |  
| `native`  | `/mcp?elicitation_mode=native`  | Your MCP client’s own prompt. The `call` or `execute` request stays open and continues. There is no `resume`. `call` approvals are the client’s confirmation of the call itself.  |  
| `browser`  | `/mcp?elicitation_mode=browser`  | A signed-in page in your browser. The result carries an `approvalUrl`; the agent calls `resume({ requestId })` to collect your answer.  |  
Native mode needs a client that implements form elicitation. Browser mode is the one to use when you do not want the agent to be the one holding the question.
The mode is part of the grant, not the URL. Changing the query string after signing in does not change the mode. A personal access token has no grant, so it takes its mode from the URL on each request: `model` at the plain `/mcp` URL.
## [From a shell](https://executor.sh/docs/mcp#from-a-shell)
The [`executor` command](https://executor.sh/docs/run/cli#use-your-tools-from-a-shell) calls the same tools from a shell: `executor search`, `describe`, `call`, `execute`, `resume` and `skills` each call the tool of the same name and print its result as JSON. `executor login` signs it in through the browser, where you choose which apps the sign-in reaches and its approval mode, as on the consent screen. Without a sign-in, it uses the local server.
`executor mcp` is a stdio MCP server that passes every message to the endpoint of the host you signed in to, approvals and questions included, and renews the sign-in as it runs:

```
claude mcp add executor -- executor mcp
```

Its instructions add that the `executor` command is available in the agent’s shell. A large result can then go to a file, with `executor execute --file program.js > result.json`, instead of into the agent’s context.
## [What is coming later](https://executor.sh/docs/mcp#what-is-coming-later)
  * Remembering an approval, so the same action is not asked again.
  * Resuming a program after the server restarts. A lost session cannot be continued, and the program must not be run again automatically, because earlier tool calls may already have taken effect.


Was this page helpful?
YesNo
Thanks for your feedback!
[PreviousConnect an account](https://executor.sh/docs/connect-an-account)[NextAdd an MCP client](https://executor.sh/docs/mcp-clients)
On this page
  * [The tools](https://executor.sh/docs/mcp#the-tools)
  * [Direct calls](https://executor.sh/docs/mcp#direct-calls)
  * [Codemode](https://executor.sh/docs/mcp#codemode)
  * [Signing in from the browser](https://executor.sh/docs/mcp#signing-in-from-the-browser)
  * [Scoped connections](https://executor.sh/docs/mcp#scoped-connections)
  * [Elicitation modes](https://executor.sh/docs/mcp#elicitation-modes)
  * [From a shell](https://executor.sh/docs/mcp#from-a-shell)
  * [What is coming later](https://executor.sh/docs/mcp#what-is-coming-later)


Scroll to topCopy as MarkdownOpen in chat
[Open in v0](https://v0.app?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Fmcp.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)
* * *
[Open in ChatGPT](https://chatgpt.com/?hints=search&prompt=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Fmcp.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Fmcp.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in T3 Chat](https://t3.chat/new?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Fmcp.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in Scira](https://scira.ai/?q=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Fmcp.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)[Open in Cursor](https://cursor.com/link/prompt?text=Read%20https%3A%2F%2Fexecutor.sh%2Fdocs%2Fmcp.md%20so%20I%20can%20ask%20you%20questions%20about%20this%20page.)
![](https://executor.sh/docs/favicon-192.png)executor© 2026
[Docs](https://executor.sh/docs)[Blog](https://executor.sh/blog)[GitHub](https://github.com/UsefulSoftwareCo/executor)[Privacy](https://executor.sh/privacy)[Terms](https://executor.sh/terms)
