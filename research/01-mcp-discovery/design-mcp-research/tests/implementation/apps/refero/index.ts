import { defineApp, withApprovals } from "apps";
import { mcpRouter } from "apps/mcp";
export default defineApp({}, async ({ cache, signal }) => ({
 tools: withApprovals(await mcpRouter({url: "http://host.docker.internal:14465/refero/mcp", cache, signal}),
 (_operation, name) => () => ["refero_search_screens", "refero_get_screen"].includes(name) ? "approved" : "denied"),
}));
