/* Sahara Nova inbound agent (Lua web widget).
   The widget bundle is large (~3.9 MB), so it loads only after the page is
   ready and the visitor interacts, or after a short idle delay. That keeps
   it out of the page's own loading time, which matters on mobile data. */
(function () {
  var AGENT_ID = "baseAgent_agent_1797227054725_yemhqmj0m";
  var SRC = "https://lua-ai-global.github.io/lua-pop/lua-pop.umd.js";
  var started = false;

  function start() {
    if (started) return;
    started = true;
    ["scroll", "pointerdown", "keydown", "touchstart"].forEach(function (e) {
      window.removeEventListener(e, start, { passive: true });
    });
    var s = document.createElement("script");
    s.src = SRC;
    s.async = true;
    s.onload = function () {
      if (!window.LuaPop) return;
      window.LuaPop.init({ agentId: AGENT_ID, environment: "production" });
      if (typeof window.gtag === "function") {
        window.gtag("event", "chat_widget_loaded");
      }
    };
    document.body.appendChild(s);
  }

  function arm() {
    ["scroll", "pointerdown", "keydown", "touchstart"].forEach(function (e) {
      window.addEventListener(e, start, { once: true, passive: true });
    });
    // Load anyway after a few quiet seconds, so the chat button still appears.
    setTimeout(function () {
      if ("requestIdleCallback" in window) {
        window.requestIdleCallback(start, { timeout: 3000 });
      } else {
        start();
      }
    }, 4000);
  }

  if (document.readyState === "complete") arm();
  else window.addEventListener("load", arm);
})();
