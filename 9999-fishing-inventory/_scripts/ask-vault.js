// QuickAdd user script: ask the fishing vault (RAG over your notes + local model) a question.
// Starts the local helper (99-scripts/fishing-rag/server.py, 127.0.0.1:8765, this PC only) by itself if it is not running.
// The answer is inserted as a labelled callout with citations; check the sources, local models make mistakes.
module.exports = async (params) => {
  const { app, quickAddApi: qa, obsidian } = params;
  const q = await qa.inputPrompt("Ask the fishing vault (e.g. best lure for a tannic lake in May around docks?)");
  if (!q) return;
  const HOST = "http://127.0.0.1:8765";
  const alive = async () => { try { const r = await obsidian.requestUrl({ url: HOST + "/health", throw: false }); return r.status === 200; } catch (e) { return false; } };
  const ensureServer = async () => {
    if (await alive()) return true;
    const cp = require("child_process"), path = require("path"), fs = require("fs");
    const base = app.vault.adapter.getBasePath();
    const script = path.join(base, "99-scripts", "fishing-rag", "server.py");
    if (!fs.existsSync(script)) { new obsidian.Notice("Cannot find 99-scripts/fishing-rag/server.py under the vault folder."); return false; }
    const venv = path.join(base, ".venv", "Scripts", "python.exe");
    const py = fs.existsSync(venv) ? venv : "python";
    new obsidian.Notice("Starting the vault helper (loading the index, 10-30 seconds) ...");
    let failed = false;
    const child = cp.spawn(py, [script], { cwd: path.dirname(script), detached: true, stdio: "ignore", windowsHide: true });
    child.on("error", () => { failed = true; });
    child.unref();
    for (let i = 0; i < 90 && !failed; i++) { await new Promise(r => setTimeout(r, 1000)); if (await alive()) return true; }
    return false;
  };
  if (!(await ensureServer())) { new obsidian.Notice("Vault helper did not start. Run python 99-scripts/fishing-rag/server.py in a terminal to see why (index not built?)."); return; }
  const mode = await qa.suggester(["Fast", "Verified (second model checks citations, slower)"], [false, true]);
  if (mode === undefined || mode === null) return;
  new obsidian.Notice("Asking the vault ...");
  let res;
  try {
    res = await obsidian.requestUrl({ url: "http://127.0.0.1:8765/ask", method: "POST", contentType: "application/json", body: JSON.stringify({ question: q, verify: mode }) });
  } catch (e) { new obsidian.Notice("Vault server not reachable. Start: python 99-scripts/fishing-rag/server.py"); return; }
  const j = res.json || {};
  if (j.error) { new obsidian.Notice("Vault error: " + j.error); return; }
  const day = new Date().toISOString().slice(0, 10);
  const flags = (j.flags || []).length ? "\n>\n> **Flags:** " + j.flags.join("; ") : "";
  const body = String(j.answer_md || "").split("\n").map(l => "> " + l).join("\n");
  const callout = "\n> [!ai-generated] Vault advisor (" + day + ") - answers from your notes by a local model, may be wrong\n> **Q:** " + q.replace(/\n/g, " ") + "\n>\n" + body + flags + "\n";
  const view = app.workspace.getActiveViewOfType(obsidian.MarkdownView);
  if (view && view.editor) view.editor.replaceSelection(callout);
  else { const f = app.workspace.getActiveFile(); if (f) await app.vault.append(f, callout); else new obsidian.Notice(String(j.answer_md).slice(0, 300)); }
};
