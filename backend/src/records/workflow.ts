export const transitions: Record<string, string> = {
  "schedule": "scheduled",
  "publish": "published",
  "pause": "paused",
  "archive": "archived"
};
export function resolveAction(action: string): string {
  const next = transitions[action];
  if (!next) throw new Error(`Unsupported workflow action: ${action}`);
  return next;
}
