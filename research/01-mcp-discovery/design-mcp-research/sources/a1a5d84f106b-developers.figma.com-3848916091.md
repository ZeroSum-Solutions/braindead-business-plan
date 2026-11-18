<!-- SOURCE_URL: https://developers.figma.com/docs/figma-mcp-server/mcp-vs-agent/ -->
<!-- TITLE: What does the MCP server do, and what does my agent do? | Developer Docs -->
<!-- PAGE_DATE:  -->
<!-- FETCHED_VIA: crawl4ai-local -->
<!-- HTTP_STATUS: 200 -->

[Skip to main content](https://developers.figma.com/docs/figma-mcp-server/mcp-vs-agent/#__docusaurus_skipToContent_fallback)
[**Developers**](https://developers.figma.com/)
Dev Mode
Extensions
Integrations
[Compare APIs](https://developers.figma.com/compare-apis/)
[My Apps](https://www.figma.com/developers/apps)
Search
  * Figma MCP Server
    * [Introduction](https://developers.figma.com/docs/figma-mcp-server/)
    * [Installation & setup](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/)
      * [Set up the remote server (recommended)](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/)
      * [Set up the desktop server](https://developers.figma.com/docs/figma-mcp-server/local-server-installation/)
    * [Core server features](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/)
      * [Tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/)
      * [Resources (Make → MCP)](https://developers.figma.com/docs/figma-mcp-server/bringing-make-context-to-your-agent/)
      * [Write to canvas](https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/)
      * [Code to canvas](https://developers.figma.com/docs/figma-mcp-server/code-to-canvas/)
      * [Code Connect integration](https://developers.figma.com/docs/figma-mcp-server/code-connect-integration/)
      * [Generative plugins and shaders](https://developers.figma.com/docs/figma-mcp-server/generative-plugins-and-shaders/)
    * [How to get the best output](https://developers.figma.com/docs/figma-mcp-server/structure-figma-file/)
      * [Structure your Figma file for better code](https://developers.figma.com/docs/figma-mcp-server/structure-figma-file/)
      * [Write effective prompts to guide the AI](https://developers.figma.com/docs/figma-mcp-server/write-effective-prompts/)
      * [Trigger specific tools when needed](https://developers.figma.com/docs/figma-mcp-server/trigger-specific-tools/)
      * [Add custom rules and instructions](https://developers.figma.com/docs/figma-mcp-server/add-custom-rules/)
      * [Avoid selecting large, heavy frames](https://developers.figma.com/docs/figma-mcp-server/avoid-large-frames/)
    * [Q&A](https://developers.figma.com/docs/figma-mcp-server/create-skills/)
      * [Create skills for the Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/create-skills/)
      * [Why does the MCP server keep returning React code?](https://developers.figma.com/docs/figma-mcp-server/server-returning-web-code/)
      * [What does the MCP server do, and what does my agent do?](https://developers.figma.com/docs/figma-mcp-server/mcp-vs-agent/)
      * [Why aren't the MCP server tools loading?](https://developers.figma.com/docs/figma-mcp-server/tools-not-loading/)
      * [Why is it stuck or slow?](https://developers.figma.com/docs/figma-mcp-server/stuck-or-slow/)
      * [I asked for variables, but got code instead. What happened?](https://developers.figma.com/docs/figma-mcp-server/variables-vs-code/)
      * [Why am I getting a 500 error?](https://developers.figma.com/docs/figma-mcp-server/getting-500-error/)
      * [Known issues with MCP clients](https://developers.figma.com/docs/figma-mcp-server/mcp-clients-issues/)
      * [Why have my images stopped loading?](https://developers.figma.com/docs/figma-mcp-server/images-stopped-loading/)
      * [Rate limits & access](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)


  * [](https://developers.figma.com/)
  * Figma MCP Server
  * Q&A
  * What does the MCP server do, and what does my agent do?


# What does the MCP server do, and what does my agent do?
The MCP server isn't a one-click way to turn designs into finished code. It connects Figma to your MCP client and gives your agent structured design information to work from.
**The MCP server:**
  * Gets structured design context from the Figma layers you choose, including frames, components, layout, and variables
  * Passes that context to your agent, such as Claude Code, Cursor, or GitHub Copilot
  * Helps your agent reuse your real components and variables when you use features like [Code Connect](https://help.figma.com/hc/en-us/articles/23920389749655-Code-Connect) and variable code syntax


**Your agent:**
  * Writes the final code, adapting the layout, reusing components, and following your prompts and codebase
  * Only knows your design system conventions if you share them through Code Connect, variables, [rules](https://developers.figma.com/docs/figma-mcp-server/add-custom-rules/), or your prompts
  * Produces results that depend on the quality of the context, the model, and how clear your prompt is


[Previous Why does the MCP server keep returning React code?](https://developers.figma.com/docs/figma-mcp-server/server-returning-web-code/)[Next Why aren't the MCP server tools loading?](https://developers.figma.com/docs/figma-mcp-server/tools-not-loading/)
Was this page helpful?
[Leave us feedback](https://form.asana.com/?k=6r2Tos6p01DyVKGLeYJByg&d=10497086658021)
* * *
  * [Community Forum](https://forum.figma.com/)
  * [Discord Server](https://discord.gg/xzQhe2Vcvx)
  * [GitHub Samples](https://github.com/figma/widget-samples)


[](https://www.figma.com)
[FigJam](https://www.figma.com/figjam/)·[Enterprise](https://www.figma.com/enterprise/)·[Learn](https://help.figma.com/)·[Education](https://www.figma.com/education/)·[Careers](https://www.figma.com/careers/)·[Pricing](https://www.figma.com/pricing/)·[Developers](https://www.figma.com/developers)·[Blog](https://www.figma.com/blog/)·[Downloads](https://www.figma.com/downloads/)·[Releases](https://www.figma.com/release-notes/)·[Security](https://www.figma.com/security/)·[Legal](https://www.figma.com/legal)·[Contact](https://www.figma.com/contact/)
  * [](https://twitter.com/figma)
  * [](https://www.youtube.com/figmadesign)
  * [](https://www.instagram.com/figma)
  * [](https://www.facebook.com/figmadesign)
