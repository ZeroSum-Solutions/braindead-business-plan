import { defineApp, withApprovals } from "apps";
import { mcpRouter } from "apps/mcp";
export default defineApp({}, async ({ cache, signal }) => ({
 tools: withApprovals(await mcpRouter({url: "http://host.docker.internal:14465/openai/mcp", cache, signal}),
 (_operation, name) => () => ["search_openai_docs", "fetch_openai_doc"].includes(name) ? "approved" : "denied"),
}));
