"""Static checker for Meta-Bind INPUT[...] fields in the generated vault (plugin v1.4.8 rules, read from installed main.js).
Checks: block-only types are in ```meta-bind fences; type and argument whitelist; bound key exists in the SAME note's frontmatter;
option() values unique; defaultValue (if any) is a declared option; dataviewjs reads only declared filter keys."""
import re, sys, pathlib
VAULT = pathlib.Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory")
TYPES = {"toggle","slider","text","textArea","select","multiSelect","date","time","datePicker","number","suggester","editor",
         "imageSuggester","progressBar","inlineSelect","list","listSuggester","inlineListSuggester","inlineList","imageListSuggester","dateTime"}
BLOCK_ONLY = {"select", "multiSelect"}
ARGS = {"option","title","defaultValue","placeholder","optionQuery","showcase","class","addLabels","minValue","maxValue","stepSize",
        "onValue","offValue","useLinks","limit","multiLine","allowOther"}
errs = []
def split_args(s):
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(": depth += 1
        if ch == ")": depth -= 1
        if ch == "," and depth == 0: out.append(cur.strip()); cur = ""
        else: cur += ch
    if cur.strip(): out.append(cur.strip())
    return out
n_inputs = 0
for f in VAULT.rglob("*.md"):
    if "_private" in f.parts: continue
    t = f.read_text(encoding="utf8")
    if "INPUT[" not in t: continue
    fmm = re.match(r"---\n(.*?)\n---\n", t, re.S)
    fmkeys = set(re.findall(r"^([A-Za-z_][\w-]*):", fmm.group(1), re.M)) if fmm else set()
    fences = re.findall(r"```meta-bind\n(.*?)```", t, re.S)
    in_fence = "\n".join(fences)
    for m in re.finditer(r"INPUT\[(.*)\]", t):
        n_inputs += 1
        body = m.group(1)
        inside = m.group(0) in in_fence
        mm = re.match(r"(\w+)\((.*)\):([\w.#/-]+)$", body, re.S)
        if not mm: errs.append(f"{f.name}: unparsable INPUT[{body[:60]}]"); continue
        typ, args, key = mm.groups()
        if typ not in TYPES: errs.append(f"{f.name}: unknown type {typ}")
        if typ in BLOCK_ONLY and not inside: errs.append(f"{f.name}: {typ} must be in a meta-bind fence")
        if key.split("#")[-1] not in fmkeys: errs.append(f"{f.name}: bound key {key} not in frontmatter")
        opts, dflt = [], None
        for a in split_args(args):
            am = re.match(r"(\w+)\((.*)\)$", a, re.S)
            if not am: errs.append(f"{f.name}: bad arg {a[:40]}"); continue
            an, av = am.groups()
            if an not in ARGS: errs.append(f"{f.name}: unknown arg {an}")
            if an == "option": opts.append(split_args(av)[0])
            if an == "defaultValue": dflt = av.strip()
        if len(opts) != len(set(opts)): errs.append(f"{f.name}: duplicate option values in {key}")
        if dflt is not None and opts and dflt not in opts: errs.append(f"{f.name}: defaultValue {dflt} not an option")
    for k in re.findall(r"cur\.(filter_\w+)", t):
        if k not in fmkeys: errs.append(f"{f.name}: dataviewjs reads {k} missing in frontmatter")
    for k in fmkeys:
        if k.startswith("filter_") and f"INPUT[" in t and not re.search(r":" + k + r"\]", t): errs.append(f"{f.name}: {k} has no input")
print("inputs checked:", n_inputs, "errors:", len(errs))
for e in errs: print(" -", e)
sys.exit(1 if errs else 0)
