export function getAssetUrl(url?: string | null): string | undefined {
  if (!url) return undefined;

  try {
    const parsedUrl = new URL(url);
    const isLocalMinio =
      ["localhost", "127.0.0.1"].includes(parsedUrl.hostname) &&
      parsedUrl.port === "9000";

    if (isLocalMinio) {
      return `${parsedUrl.pathname}${parsedUrl.search}`;
    }
  } catch {
    return url;
  }

  return url;
}
