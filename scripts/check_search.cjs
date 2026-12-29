// Browser smoke test uses CI's existing Chrome installation and a pinned Playwright.
const assert = require("node:assert/strict");
const { chromium } = require("playwright");

(async () => {
  const base = new URL(process.argv[2]).href;
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH,
    args: ["--no-sandbox", "--disable-dev-shm-usage"],
  });
  try {
    const context = await browser.newContext({
      viewport: { width: 390, height: 844 },
      permissions: ["clipboard-read", "clipboard-write"],
    });
    const page = await context.newPage();
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.message));
    await page.goto(new URL("search/", base).href);
    await page.getByRole("searchbox").fill("Oreo");
    await page.getByRole("button", { name: "Search", exact: true }).click();
    await page.waitForFunction(() => /\d+ result/.test(document.querySelector("#search-status").textContent));
    const links = await page.locator("#search-results a").evaluateAll((elements) => elements.map((element) => element.href));
    assert(links.some((url) => url.endsWith("/projects/oreo-flavors/")), "Oreo project absent from search");
    assert(links.every((url) => url.startsWith(base)), "Search result escapes the project URL");
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "Search overflows mobile viewport");
    await page.getByRole("searchbox").fill("zxqvdoesnotexist");
    await page.getByRole("button", { name: "Search", exact: true }).click();
    await page.getByText("No results. Try a different search.").waitFor();
    await page.goto(new URL("blog/community-and-engagement/", base).href);
    await page.getByRole("button", { name: "Copy link" }).click();
    await page.waitForFunction(() => document.querySelector(".share-status").textContent.length > 0);
    const share = await page.getByRole("link", { name: "Share on X" }).getAttribute("href");
    assert(new URL(share).searchParams.get("url").endsWith("/blog/community-and-engagement/"));
    const bluesky = await page.getByRole("link", { name: "Share on Bluesky" }).getAttribute("href");
    assert(new URL(bluesky).searchParams.get("text").includes("/blog/community-and-engagement/"));
    await page.goto(base);
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "Homepage overflows mobile viewport");
    assert.deepEqual(errors, []);
    console.log("Search, sharing, copy link, project URL prefix and mobile layout passed.");
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(error); process.exitCode = 1; });
