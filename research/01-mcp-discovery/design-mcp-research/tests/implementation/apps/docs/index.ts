import { defineApp, withApprovals } from "apps";
import { mcpRouter } from "apps/mcp";
export default defineApp({}, async ({ cache, signal }) => ({
 tools: withApprovals(await mcpRouter({url: "http://host.docker.internal:14465/docs/mcp", cache, signal}),
 (_operation, name) => () => ["search_docs", "get_doc"].includes(name) ? "approved" : "denied"),
}));
