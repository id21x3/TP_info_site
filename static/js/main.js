// нелюблю джс

document.addEventListener("DOMContentLoaded", () => {
  const current = document.querySelector(".progress-current");
  if (current && window.location.pathname.startsWith("/progress")) {
    current.animate([{boxShadow: '0 0 0 0 rgba(13,110,253,0.0)'},{boxShadow: '0 0 0 6px rgba(13,110,253,0.08)'}], {duration: 600, iterations: 1});
  }
});
