try {
  const choice = localStorage.getItem("cafecito-theme");
  if (choice === "light" || choice === "dark") document.documentElement.dataset.theme = choice;
} catch (_) { /* System preference is the fallback. */ }
