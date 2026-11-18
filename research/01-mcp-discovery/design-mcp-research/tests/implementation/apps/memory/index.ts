import { defineApp, defineProvider, object, secrets, string, withApprovals } from "apps";
import { mcpHealth, mcpRouter } from "apps/mcp";

const url = "http://host.docker.internal:14465/memory/mcp";
const headers = (account: { fields: { token: string } }) => ({
  Authorization: `Bearer ${account.fields.token}`,
  "X-Client-Name": "codex",
});

export const memory = defineProvider({
  name: "ZS Memory (existing Codex credential)",
  auth: {
    apiKey: secrets({
      label: "Existing scoped memory token",
      fields: object({ token: string({ minLength: 1 }) }),
    }),
  },
  health: (check) => mcpHealth(check, { url, headers: headers(check.account) }),
});

export default defineApp({ user: { accounts: { memory } } }, async ({ user, cache, signal }) => {
  if (user === undefined) return {};
  const account = user.accounts.memory;
  return {
    tools: withApprovals(
      await mcpRouter({ url, account, headers: headers(account), cache, signal }),
      (_operation, name) => () => name === "search_memory" ? "approved" : "denied",
    ),
  };
});
