import { defineApp, withApprovals } from "apps";
import { mcpRouter } from "apps/mcp";
export default defineApp({}, async ({ cache, signal }) => ({
 tools: withApprovals(await mcpRouter({url: "http://host.docker.internal:14465/langchain/mcp", cache, signal}),
 (_operation, name) => () => ["search_docs_by_lang_chain", "query_docs_filesystem_docs_by_lang_chain"].includes(name) ? "approved" : "denied"),
}));
