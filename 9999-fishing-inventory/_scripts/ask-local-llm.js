// QuickAdd user script: ask the LOCAL model (Ollama) a question about the current note and insert the answer
// as a labelled callout. Local models make mistakes: treat the answer as a draft to check, never as source material.
// Setup: QuickAdd > Manage Macros > add a macro with this script (User Script), then add a Macro choice that runs it.
// Needs Ollama running on this PC (http://localhost:11434). Edit MODEL if you prefer another installed model.
const MODEL = "qwen3.8:27b";
const URL_ = "http://localhost:11434/api/chat";
const MAX_CHARS = 14000;

module.exports = async (params) => {
  const { app, quickAddApi: qa, obsidian } = params;
  const file = app.workspace.getActiveFile();
  if (!file) { new obsidian.Notice("Open a note first."); return; }
  const mode = await qa.suggester(
    ["Summarize this note", "Find gaps and questions this note leaves open", "Turn this trip log into 'what worked' bullets", "Ask my own question"],
    ["summarize", "gaps", "trip", "ask"]);
  if (!mode) return;
  let ask = {
    summarize: "Summarize this note in 6 bullets. Use only what the note says.",
    gaps: "List up to 8 specific gaps, missing numbers or unverified claims in this note, as questions to research. Do not invent answers.",
    trip: "From this trip log, write 'what worked', 'what did not' and 'verify next trip' as short bullets. Use only what the log says.",
  }[mode];
  if (mode === "ask") { ask = await qa.inputPrompt("Question about this note"); if (!ask) return; }
  const text = (await app.vault.read(file)).slice(0, MAX_CHARS);
  new obsidian.Notice("Asking " + MODEL + " ...");
  const res = await obsidian.requestUrl({
    url: URL_, method: "POST", contentType: "application/json",
    body: JSON.stringify({ model: MODEL, stream: false, think: false, options: { temperature: 0.3, num_ctx: 12288 },
      messages: [
        { role: "system", content: "You are a careful bass-fishing note assistant. Use only the note text provided; say 'not in the note' when unsure. No regulations, no invented numbers." },
        { role: "user", content: ask + "\n\nNOTE:\n" + text }] }),
  });
  const answer = (res.json && res.json.message && res.json.message.content || "").trim();
  if (!answer) { new obsidian.Notice("Empty answer from the model."); return; }
  const day = new Date().toISOString().slice(0, 10);
  const body = answer.split("\n").map(l => "> " + l).join("\n");
  const callout = "\n> [!ai-generated] Local model answer (" + MODEL + ", " + day + ") - NOT source material, may be wrong\n> **Q:** " + ask.replace(/\n/g, " ") + "\n>\n" + body + "\n";
  const view = app.workspace.getActiveViewOfType(obsidian.MarkdownView);
  if (view && view.editor) view.editor.replaceSelection(callout);
  else await app.vault.append(file, callout);
};
