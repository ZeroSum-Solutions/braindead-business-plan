import { defineApp, withApprovals } from "apps";
import { mcpRouter } from "apps/mcp";

export default defineApp({}, async ({ cache, signal }) => ({
  tools: withApprovals(
    await mcpRouter({
      url: "http://host.docker.internal:14465/design/mcp",
      cache,
      signal,
    }),
    (_operation, name) => () => name === "search_library" ? "approved" : "denied",
  ),
}));
