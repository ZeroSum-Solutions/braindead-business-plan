import { defineApp, withApprovals } from "apps";
import { mcpRouter } from "apps/mcp";
export default defineApp({}, async ({ cache, signal }) => ({
 tools: withApprovals(await mcpRouter({url: "http://host.docker.internal:14465/motion/mcp", cache, signal}),
 (_operation, name) => () => ["60fps_search_shots", "60fps_get_shot"].includes(name) ? "approved" : "denied"),
}));
