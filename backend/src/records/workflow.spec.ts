import { resolveAction } from "./workflow";
describe("workflow actions", () => {
  it("maps valid actions to a status", () => { expect(resolveAction(Object.keys({"schedule": "scheduled", "publish": "published", "pause": "paused", "archive": "archived"})[0])).toBe(Object.values({"schedule": "scheduled", "publish": "published", "pause": "paused", "archive": "archived"})[0]); });
  it("rejects unsupported actions", () => { expect(() => resolveAction("not-a-real-action")).toThrow("Unsupported workflow action"); });
});
