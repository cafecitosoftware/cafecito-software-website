const copy = document.querySelector("[data-copy-link]");
if (copy) {
  copy.hidden = false;
  const panel = copy.closest(".article-share");
  const status = panel.querySelector(".share-status");
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(copy.dataset.copyLink);
      status.textContent = "Article link copied.";
    } catch {
      const fallback = panel.querySelector("[data-copy-fallback]");
      fallback.hidden = false;
      const input = fallback.querySelector("input");
      input.focus();
      input.select();
      status.textContent = "Select and copy the article URL.";
    }
  });
}
