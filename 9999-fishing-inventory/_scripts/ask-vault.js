// QuickAdd user script: ask the fishing vault (RAG over your notes + local model) a question.
// Needs the local server running:  python 99-scripts/fishing-rag/server.py   (127.0.0.1:8765, this PC only).
// The answer is inserted as a labelled callout with citations; check the sources, local models make mistakes.
module.exports = async (params) => {
  const { app, quickAddApi: qa, obsidian } = params;
  const q = await qa.inputPrompt("Ask the fishing vault (e.g. best lure for a tannic lake in May around docks?)");
  if (!q) return;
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
