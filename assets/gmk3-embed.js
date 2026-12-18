/* GeoMKY Wiki: 通过 postMessage 将页面中的 .gmk3 DSL 送入嵌入的 GMK3 iframe。 */
(function () {
  "use strict";

  var counter = 0;

  function post(iframe, origin, message) {
    try {
      if (iframe && iframe.contentWindow) {
        iframe.contentWindow.postMessage(message, origin);
      }
    } catch (_) {
      /* iframe 尚未可用时忽略，后续重试 */
    }
  }

  function setup(figure) {
    var iframe = figure.querySelector("iframe");
    var template = figure.querySelector("template.gmk3-source");
    if (!iframe || !template) return;

    var dsl =
      (template.content ? template.content.textContent : template.textContent) ||
      "";
    var appUrl;
    try {
      appUrl = new URL(iframe.getAttribute("src"), document.baseURI);
    } catch (_) {
      return;
    }
    var appOrigin = appUrl.origin;
    var display = figure.dataset.display || "canvas";
    var geometry = figure.dataset.geometry || "";
    var viewAttr = figure.dataset.view;
    var view =
      viewAttr !== undefined && viewAttr !== "" ? Number(viewAttr) : null;
    var requestId = "gmk3-" + ++counter;
    var errorEl = figure.querySelector(".gmk3-embed-error");
    var ready = false;
    var sent = false;
    var failed = false;
    var timer = null;
    var loadTimer = null;

    function clearTimers() {
      if (timer !== null) {
        window.clearInterval(timer);
        timer = null;
      }
      if (loadTimer !== null) {
        window.clearTimeout(loadTimer);
        loadTimer = null;
      }
    }

    function showError(text) {
      failed = true;
      clearTimers();
      if (errorEl) {
        errorEl.textContent = text;
        errorEl.hidden = false;
      }
      figure.dataset.gmk3State = "error";
      if (window.console && console.warn) {
        console.warn("gmk3-embed:", text, { appOrigin: appOrigin, requestId: requestId });
      }
    }

    function isFigureVisible() {
      var r = figure.getBoundingClientRect();
      var vw = window.innerWidth || document.documentElement.clientWidth || 0;
      var vh = window.innerHeight || document.documentElement.clientHeight || 0;
      return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < vh && r.right > 0 && r.left < vw;
    }

    function armLoadTimeout() {
      if (loadTimer !== null) {
        window.clearTimeout(loadTimer);
      }
      loadTimer = window.setTimeout(function () {
        loadTimer = null;
        if (figure.dataset.gmk3State === "loading" && !failed) {
          if (!isFigureVisible()) {
            // iframe 在视口外时浏览器可能暂停其动画帧，稍后再检查。
            armLoadTimeout();
            return;
          }
          showError(
            "GMK3 已与 iframe 握手，但未在 15 秒内确认 DSL 加载。可能是 iframe 尚未显示、页面来源不在来源白名单中，或 GMK3 应用未运行；请查看浏览器控制台中的 gmk3 日志。"
          );
        }
      }, 15000);
    }

    function sendLoad() {
      if (!ready || sent || failed) return;
      var message = {
        type: "gmk3:load-dsl",
        dsl: dsl,
        display: display,
        requestId: requestId,
      };
      if (geometry) message.geometry = geometry;
      if (view !== null && Number.isInteger(view) && view >= 0) {
        message.view = view;
      }
      post(iframe, appOrigin, message);
      sent = true;
      figure.dataset.gmk3State = "loading";
      armLoadTimeout();
    }

    function onMessage(event) {
      if (event.origin !== appOrigin || event.source !== iframe.contentWindow) {
        return;
      }
      var data = event.data;
      if (!data || typeof data !== "object") return;
      if (data.type === "gmk3:ready") {
        if (sent) return;
        if (failed) {
          // 握手超时后迟到的 ready：允许恢复加载。
          failed = false;
          if (errorEl) {
            errorEl.hidden = true;
            errorEl.textContent = "";
          }
        }
        ready = true;
        if (timer !== null) {
          window.clearInterval(timer);
          timer = null;
        }
        sendLoad();
      } else if (
        data.type === "gmk3:loaded" &&
        (data.requestId === undefined || data.requestId === requestId)
      ) {
        failed = false;
        clearTimers();
        figure.dataset.gmk3State = "loaded";
        if (errorEl) {
          errorEl.hidden = true;
          errorEl.textContent = "";
        }
      } else if (
        data.type === "gmk3:error" &&
        (data.requestId === undefined || data.requestId === requestId)
      ) {
        var lines = [data.message || "GMK3 图表加载失败"];
        if (Array.isArray(data.diagnostics)) {
          data.diagnostics.forEach(function (d) {
            if (d && d.message) lines.push(d.message);
          });
        }
        showError(lines.join("\n"));
      }
    }

    window.addEventListener("message", onMessage);

    function ping() {
      if (!ready && !failed) {
        post(iframe, appOrigin, { type: "gmk3:ping" });
      }
    }

    iframe.addEventListener("load", ping);
    iframe.addEventListener("error", function () {
      showError("GMK3 iframe 加载失败，请检查 iframe 地址和网络。");
    });
    ping();

    var attempts = 0;
    timer = window.setInterval(function () {
      if (ready || failed || attempts++ > 60) {
        if (timer !== null) {
          window.clearInterval(timer);
          timer = null;
        }
        if (!ready && !failed) {
          showError(
            "GMK3 iframe 未在 18 秒内完成握手。请检查 iframe 地址、网络，以及 GMK3 是否允许当前页面来源。"
          );
        }
        return;
      }
      ping();
    }, 300);
  }

  function init() {
    document.querySelectorAll("figure.gmk3-embed").forEach(setup);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
