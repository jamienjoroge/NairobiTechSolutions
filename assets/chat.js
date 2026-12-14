/* Nia, Sahara Nova's website agent (Lua web widget).
   Loaded only after the visitor scrolls, taps or types, or after ~4s idle, so it doesn't slow the first paint.
   Any element with a data-open-chat attribute opens the chat, loading the widget first if needed. */
(function () {
  var AGENT_ID = "baseAgent_agent_1797227054725_yemhqmj0m";
  var SRC = "https://lua-ai-global.github.io/lua-pop/lua-pop.umd.js";
  var BUTTON_TEXT = "Chat with Nia";
  var EVENTS = ["scroll", "pointerdown", "keydown", "touchstart"];
  var started = false, ready = false, waiting = [];

  function track(name) { if (typeof window.gtag === "function") window.gtag("event", name); }

  function start() {
    if (started) return;
    started = true;
    EVENTS.forEach(function (e) { window.removeEventListener(e, start, { passive: true }); });
    var s = document.createElement("script");
    s.src = SRC;
    s.async = true;
    s.onload = function () {
      if (!window.LuaPop) return;
      window.LuaPop.init({
        agentId: AGENT_ID,
        environment: "production",
        chatTitle: "Nia · Sahara Nova",
        welcomeMessage: "Hi, I'm Nia from Sahara Nova. Ask me where AI could help your business, what an AI agent costs, or book a call with James.",
        chatInputPlaceholder: "Ask about AI agents, websites or pricing…",
        buttonText: BUTTON_TEXT,
        buttonColor: "#C8791E",
        popupButtonStyles: { color: "#161A2E" },
        voiceModeEnabled: false,
        microphoneEnabled: false
      });
      ready = true;
      track("chat_widget_loaded");
      waiting.splice(0).forEach(function (fn) { fn(); });
    };
    document.body.appendChild(s);
  }

  /* Find the widget's own launcher button (it may sit inside an open shadow root). */
  function findLauncher(root) {
    var nodes = root.querySelectorAll("button, [role='button']");
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (!n.hasAttribute("data-open-chat") && (n.textContent || "").indexOf(BUTTON_TEXT) !== -1) return n;
    }
    var all = root.querySelectorAll("*");
    for (var j = 0; j < all.length; j++) {
      if (all[j].shadowRoot) { var f = findLauncher(all[j].shadowRoot); if (f) return f; }
    }
    return null;
  }

  function openChat(trigger) {
    track("chat_open_click");
    var tries = 0;
    function attempt() {
      if (window.LuaPop && typeof window.LuaPop.open === "function") { window.LuaPop.open(); return; }
      var launcher = findLauncher(document);
      if (launcher) { launcher.click(); return; }
      if (++tries < 40) { setTimeout(attempt, 250); return; }
      if (trigger) trigger.textContent = "Use the chat button in the corner";
    }
    if (ready) attempt(); else { waiting.push(attempt); start(); }
  }

  document.addEventListener("click", function (e) {
    var t = e.target && e.target.closest ? e.target.closest("[data-open-chat]") : null;
    if (!t) return;
    e.preventDefault();
    openChat(t);
  });

  function arm() {
    EVENTS.forEach(function (e) { window.addEventListener(e, start, { once: true, passive: true }); });
    setTimeout(function () {
      if ("requestIdleCallback" in window) window.requestIdleCallback(start, { timeout: 3000 }); else start();
    }, 4000);
  }
  if (document.readyState === "complete") arm(); else window.addEventListener("load", arm);
})();
