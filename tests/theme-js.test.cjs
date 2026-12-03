const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

function setupTheme({ clipboard, execCommand = () => true } = {}) {
  const attributes = {};
  const listeners = {};
  const anchor = {
    className: "",
    style: {},
    setAttribute: (name, value) => {
      attributes[name] = value;
    },
    addEventListener: (name, callback) => {
      listeners[name] = callback;
    },
  };
  const textarea = {
    style: {},
    select() {},
    parentNode: null,
  };
  const heading = {
    id: "section-heading",
    querySelector: () => null,
    appendChild: (element) => {
      element.parentNode = heading;
    },
  };
  const contentRoot = {
    querySelectorAll: () => [heading],
  };
  const body = {
    appendChild: (element) => {
      element.parentNode = body;
    },
    removeChild: (element) => {
      element.parentNode = null;
    },
  };
  const document = {
    body,
    readyState: "complete",
    querySelectorAll: () => [],
    querySelector: () => contentRoot,
    createElement: (tag) => (tag === "a" ? anchor : textarea),
    execCommand,
  };
  const window = {
    location: {
      href: "https://example.test/docs?lang=en#previous",
      origin: "https://example.test",
    },
    addEventListener() {},
  };
  const context = {
    URL,
    clearTimeout() {},
    document,
    MutationObserver: class {
      observe() {}
    },
    navigator: clipboard ? { clipboard } : {},
    setTimeout: () => 1,
    window,
  };

  vm.runInNewContext(fs.readFileSync("theme/js/theme.js", "utf8"), context);
  return { anchor, attributes, heading, listeners, textarea };
}

test("heading anchor copies its section URL during the click gesture", async () => {
  let insideClickHandler = false;
  let writtenText;
  const page = setupTheme({
    clipboard: {
      writeText: (text) => {
        assert.equal(insideClickHandler, true);
        writtenText = text;
        return Promise.resolve();
      },
    },
  });
  let prevented = false;

  insideClickHandler = true;
  page.listeners.click({ preventDefault: () => (prevented = true) });
  insideClickHandler = false;
  await Promise.resolve();

  assert.equal(prevented, true);
  assert.equal(
    writtenText,
    "https://example.test/docs?lang=en#section-heading",
  );
  assert.equal(page.anchor.textContent, "Copied!");
  assert.equal(page.attributes["aria-label"], "Section link copied");
});

test("heading anchor falls back when Clipboard API is unavailable", () => {
  let copiedCommand = false;
  const page = setupTheme({
    execCommand: (command) => {
      copiedCommand = command === "copy";
      return true;
    },
  });

  page.listeners.click({ preventDefault() {} });

  assert.equal(copiedCommand, true);
  assert.equal(
    page.textarea.value,
    "https://example.test/docs?lang=en#section-heading",
  );
  assert.equal(page.anchor.textContent, "Copied!");
});

test("heading anchor falls back when Clipboard API rejects the write", async () => {
  let copiedCommand = false;
  const page = setupTheme({
    clipboard: {
      writeText: () => Promise.reject(new Error("Clipboard unavailable")),
    },
    execCommand: (command) => {
      copiedCommand = command === "copy";
      return true;
    },
  });

  page.listeners.click({ preventDefault() {} });
  await new Promise((resolve) => setImmediate(resolve));

  assert.equal(copiedCommand, true);
  assert.equal(page.anchor.textContent, "Copied!");
});

test("heading anchor reports when both clipboard methods fail", () => {
  const page = setupTheme({
    execCommand: () => false,
  });

  page.listeners.click({ preventDefault() {} });

  assert.equal(page.anchor.textContent, "Copy failed");
  assert.equal(page.attributes["aria-label"], "Failed to copy section link");
});
