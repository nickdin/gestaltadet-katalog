"""Measure three ways of pointing a reader's question at the catalogue's concepts (ticket #162).

Reads the questions and their key from `fragerutan-provmangd.md`, the concepts from `concepts/`
and the mapping tables from `mapping/`, asks each searcher every question and writes every
answer to `fragerutan-matning-resultat.json` beside this file. `--report` prints the counts.

The searchers:
  ord        word search over terms, definitions and mapping tables; nothing leaves the machine
  ord+text   the same, also over each concept's remark and examples
  jev        TypeSafe AI's decision model Jev, one multiple-choice question with every concept
             as an option; the options carry term and definition
  jev+text   the same, the options also carrying remark and examples (long-context request)
  haiku      Claude Haiku through the `claude` command, given term and definition per concept
  e5, minilm   a small multilingual embedding model of the size a browser can run, so that the
             question never leaves the reader's machine; `+text` also reads remark and examples
  jev+text+grind    jev+text with a second, yes/no question in the same request: does the reader
             ask for something a concept catalogue cannot give? Silent when Jev says yes.
  jev+text+tabell   not asked but derived: the concepts of a mapping-table element the question
             names, then the proposals of jev+text

Jev and Haiku are sent the question and the catalogue's public text, nothing else. Jev needs a
key in `~/.config/typesafe/api-key`. Answers already in the result file are not asked again;
delete the file, or one searcher's part of it, to ask afresh.

`--set2` reads `fragerutan-provmangd-2.md` and writes `fragerutan-matning-resultat-2.json`.

Run with a Python that has PyYAML:
    ~/Devbox/interlingua/.venv/bin/python docs/research/fragerutan-matning.py [searcher ...]
"""
import json
import math
import random
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
STORE = HERE.parent.parent
QUESTIONS = HERE / "fragerutan-provmangd.md"
RESULTS = HERE / "fragerutan-matning-resultat.json"
KEY_FILE = Path.home() / ".config/typesafe/api-key"
JEV_URL = "https://api.typesafe.ai/v1/systemone"
JEV_MODEL = "jev-1.14.0"  # pinned, so a rerun reads the same model
SHOWN = 5  # how many proposals the box shows
NONE = "INGET"
ID = re.compile(r"C-\d{3}")


# ---- the catalogue ---------------------------------------------------------------------------

def concepts():
    """Every concept: id, preferred term, every term not deprecated, definition, remark+examples."""
    found = []
    for path in sorted((STORE / "concepts").glob("C-*.md")):
        _, front, body = path.read_text().split("---\n", 2)
        meta = yaml.safe_load(front)
        terms = [t["term"] for t in meta.get("terms", []) if t.get("status") != "deprecated"]
        text = " ".join(part.split("\n", 1)[1] for part in re.split(r"\n## ", body)[1:]
                        if part.startswith(("Anmärkning", "Exempel")))
        found.append({"id": meta["id"], "term": meta["term"], "terms": terms or [meta["term"]],
                      "definition": meta["definition"], "text": re.sub(r"\[\[[^\]|]*\|?([^\]]*)\]\]", r"\1", text)})
    return found


def table_names():
    """Each mapping table's element names with the concept ids the row maps them to."""
    rows = []
    for path in sorted((STORE / "mapping").glob("*.yaml")):
        def walk(node):
            if isinstance(node, dict):
                if isinstance(node.get("name"), str) and node.get("concepts"):
                    rows.append((node["name"].lower(), [str(c) for c in node["concepts"]]))
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for value in node:
                    walk(value)
        walk(yaml.safe_load(path.read_text()))
    return rows


# ---- the questions and their key ---------------------------------------------------------------

def questions():
    """Every question with the rule that says when a list of proposals answers it.

    kind `one`: any id in `main` among the proposals. `group`: at least two of `main`.
    `all`: every id in `main`. `none`: no proposals at all."""
    kinds = {"Sortera en sak": "one", "Beskriva något": "group", "Fråga om ett läge": "one",
             "Översätta ett ord": "one", "Kontrollfrågor": "all", "Frågor utan svar": "none"}
    found, kind, section = [], None, None
    for line in QUESTIONS.read_text().splitlines():
        if line.startswith("## "):
            section = line[3:]
            kind = next((k for start, k in kinds.items() if section.startswith(start)), None)
        row = re.match(r"\|\s*(\d+)\s*\|(.*)\|\s*$", line)
        if row and kind:
            cells = [c.strip() for c in row.group(2).split("|")]
            found.append({"nr": int(row.group(1)), "section": section, "kind": kind, "question": cells[0],
                          "main": ID.findall(cells[1]) if len(cells) > 1 else [],
                          "other": ID.findall(cells[2]) if len(cells) > 2 else []})
    return sorted(found, key=lambda q: q["nr"])


def right(question, proposals):
    hits = len(set(question["main"]) & set(proposals[:SHOWN]))
    return {"one": hits >= 1, "group": hits >= 2, "all": hits == len(question["main"]),
            "none": not proposals}[question["kind"]]


# ---- searcher: words ---------------------------------------------------------------------------

STOP = set("""och att det som en ett är av för på med den de har vi inte om till kan hur vad var när
eller man jag du hos dig oss vår våra vårt din sin sina ska också sig så men där här från vid över
under efter mellan utan alla allt något någon vilken vilket vilka egentligen ser sen bara mer än då
the of in a an is""".split())
ENDINGS = ("erna", "arna", "orna", "ens", "ets", "en", "et", "ar", "er", "or", "na", "s", "n", "t", "a", "e")


def stem(word):
    for ending in ENDINGS:
        if word.endswith(ending) and len(word) - len(ending) >= 4:
            return word[:-len(ending)]
    return word


def words(text):
    return [w for w in re.findall(r"[a-zåäöé0-9]+", text.lower()) if len(w) >= 3 and w not in STOP]


class WordSearch:
    """Scores a concept by the question's words: a term named in the question weighs most, a
    mapping-table element named in full next, a shared word in the definition (and, with
    `with_text`, in the remark and examples) least and by how rare the word is.

    Silent, by a rule fixed before any run: no term and no table element is named, and fewer
    than two of the question's words are found in the best concept's definition."""

    def __init__(self, catalogue, tables, with_text):
        self.catalogue, self.tables, self.with_text = catalogue, tables, with_text
        self.fields = {c["id"]: {stem(w) for w in words(c["definition"] + (" " + c["text"] if with_text else ""))}
                       for c in catalogue}
        self.rarity = {}
        for stems in self.fields.values():
            for s in stems:
                self.rarity[s] = self.rarity.get(s, 0) + 1

    def table_hits(self, question):
        """The concepts of every mapping-table element the question names in full."""
        lowered, ids = question.lower(), []
        for name, mapped in self.tables:
            if re.search(rf"(?<![a-zåäö]){re.escape(name)}(?![a-zåäö])", lowered):
                ids += [cid for cid in mapped if cid not in ids]
        return ids

    def ask(self, question):
        asked = [stem(w) for w in words(question)]
        scores, shared = {cid: 8 for cid in self.table_hits(question)}, {}
        named = bool(scores)
        for c in self.catalogue:
            for term in c["terms"]:
                term_stems = [stem(w) for w in words(term)]
                # every word of the term is in the question, as a word or inside a compound
                if term_stems and all(any(t in a or (len(a) >= 5 and a == t) for a in asked) for t in term_stems
                                      ) and all(len(t) >= 4 for t in term_stems):
                    named = True
                    scores[c["id"]] = scores.get(c["id"], 0) + 5
                    break
            hits = [a for a in set(asked) if a in self.fields[c["id"]]]
            if hits:
                shared[c["id"]] = len(hits)
                scores[c["id"]] = scores.get(c["id"], 0) + sum(
                    math.log(len(self.catalogue) / self.rarity[a]) for a in hits) / 5
        ranked = sorted(scores, key=lambda cid: (-scores[cid], cid))[:SHOWN]
        if not ranked or (not named and shared.get(ranked[0], 0) < 2):
            return {"proposals": []}
        return {"proposals": ranked}


# ---- searcher: Jev -----------------------------------------------------------------------------

class Jev:
    """One multiple-choice question whose options are every concept and a last option for
    "the catalogue has no answer". The options are shuffled once with a fixed seed, since Jev
    leans toward the first option (https://docs.typesafe.ai/models). Proposals are the concepts
    in falling probability; silent when the no-answer option is Jev's choice."""

    def __init__(self, catalogue, with_text, gate=False):
        self.with_text, self.gate = with_text, gate
        order = list(catalogue)
        random.Random(162).shuffle(order)
        self.criteria = {f"{c['id']} {c['term']}": c["definition"] + (" " + c["text"] if with_text else "")
                         for c in order}
        self.criteria[NONE] = ("Frågan gäller inte arkitektur eller styrning av verksamheter, eller katalogen "
                               "har inget begrepp som svarar på den.")
        self.key = KEY_FILE.read_text().strip()

    def ask(self, question):
        payload = {"model": JEV_MODEL, "state": {"fraga": question}, "questions": {"begrepp": {
            "type": "choice",
            "instructions": "En läsare ställer frågan i `fraga` till en begreppskatalog för arkitektur och styrning "
                            "av verksamheter. Vilket begrepp i katalogen svarar bäst på frågan?",
            "criteria": self.criteria}}}
        if self.gate:
            # Fixed before the second set was measured: the box is silent when the reader asks
            # for advice the catalogue cannot give, however well a concept fits the words.
            payload["questions"]["utanfor"] = {
                "type": "noul",
                "instructions": "Ber läsaren i `fraga` om något som en begreppskatalog inte kan ge?",
                "criteria": {
                    "true": "Läsaren ber om en rekommendation, ett pris, en tidsuppgift, ett juridiskt besked, "
                            "praktisk hjälp eller något annat än vad ett begrepp betyder och hur begrepp hänger ihop.",
                    "false": "Läsaren vill veta vad något är, hur något kan beskrivas eller hur begrepp förhåller sig "
                             "till varandra."}}
        headers = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json",
                   "User-Agent": "catalogue-question-box-measurement"}
        if self.with_text:
            headers["TypeSafe-Danger-Zone-Long-Context"] = "true"
        request = urllib.request.Request(JEV_URL, data=json.dumps(payload).encode(), method="POST", headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                reply = json.loads(response.read())
        except urllib.error.HTTPError as err:
            raise SystemExit(f"Jev answered HTTP {err.code}: {err.read().decode(errors='replace')[:400]}") from None
        answer = reply["answers"]["begrepp"]
        ranked = sorted(answer["probabilities"].items(), key=lambda item: -item[1])
        top = [(name.split()[0], round(p, 4)) for name, p in ranked if name != NONE][:SHOWN]
        outside = reply["answers"]["utanfor"]["noul"] if self.gate else None
        silent = answer["choice"] == NONE or (self.gate and outside >= 0.5)
        return {"proposals": [] if silent else [cid for cid, _ in top], "outside": outside,
                "choice": answer["choice"], "confidence": answer["confidence"], "top": top,
                "none_probability": round(answer["probabilities"].get(NONE, 0), 4),
                "input_tokens": reply["usage"]["input_tokens"]}


# ---- searcher: Claude Haiku ----------------------------------------------------------------------

class Haiku:
    """Claude Haiku through `claude -p`, with no tools and no settings, given every concept's
    id, term and definition and asked for at most five ids as a JSON list."""

    def __init__(self, catalogue):
        listing = "\n".join(f"{c['id']} {c['term']}: {c['definition']}" for c in catalogue)
        self.system = ("Du pekar ut begrepp i en begreppskatalog för arkitektur och styrning av verksamheter. "
                       "En läsare ställer en fråga. Svara med id för de begrepp som bäst svarar på frågan, högst fem, "
                       "det bästa först, som en JSON-lista: [\"C-001\", \"C-002\"]. Svarar katalogen inte på frågan, "
                       "svara []. Skriv ingenting annat än listan.\n\nKatalogen:\n" + listing)
        self.cwd = tempfile.mkdtemp(prefix="fragerutan-")  # an empty folder, so no project file is read

    def ask(self, question):
        done = subprocess.run(
            ["claude", "-p", "--model", "haiku", "--system-prompt", self.system, "--tools", "",
             "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence"],
            input=question, capture_output=True, text=True, cwd=self.cwd, timeout=300)
        if done.returncode != 0:
            raise SystemExit(f"claude failed ({done.returncode}): {done.stderr[:400]}")
        listed = re.search(r"\[[^\]]*\]", done.stdout)
        if not listed:
            raise SystemExit(f"Haiku gave no list: {done.stdout[:300]}")
        return {"proposals": ID.findall(listed.group(0))[:SHOWN], "raw": done.stdout.strip()[:300]}


# ---- searcher: a small model that can run in the reader's browser -----------------------------------

class Local:
    """A small multilingual embedding model, the 8-bit file transformers.js would load in a
    browser, run here with onnxruntime. Nothing is sent anywhere. Each concept is a text of term
    and definition and, with `with_text`, further texts of about 150 words cut from its remark and
    examples; a concept scores as its best text does against the question. Never silent.

    Needs onnxruntime, tokenizers, numpy and huggingface_hub, which the other searchers do not."""

    def __init__(self, catalogue, repo, with_text, prefixes):
        import numpy
        import onnxruntime
        from huggingface_hub import hf_hub_download
        from tokenizers import Tokenizer
        self.numpy, self.prefixes = numpy, prefixes
        self.tokenizer = Tokenizer.from_file(hf_hub_download(repo, "tokenizer.json"))
        self.tokenizer.enable_truncation(512)
        self.tokenizer.enable_padding()
        self.session = onnxruntime.InferenceSession(hf_hub_download(repo, "onnx/model_quantized.onnx"))
        self.inputs = {i.name for i in self.session.get_inputs()}
        texts, self.owner = [], []
        for c in catalogue:
            parts = [f"{c['term']}: {c['definition']}"]
            if with_text:
                spoken = c["text"].split()
                parts += [f"{c['term']}: " + " ".join(spoken[i:i + 150]) for i in range(0, len(spoken), 150)]
            texts += parts
            self.owner += [c["id"]] * len(parts)
        self.vectors = self.embed([prefixes[1] + t for t in texts])

    def embed(self, texts):
        numpy, out = self.numpy, []
        for start in range(0, len(texts), 16):
            batch = self.tokenizer.encode_batch(texts[start:start + 16])
            feed = {"input_ids": numpy.array([e.ids for e in batch], dtype=numpy.int64),
                    "attention_mask": numpy.array([e.attention_mask for e in batch], dtype=numpy.int64)}
            if "token_type_ids" in self.inputs:
                feed["token_type_ids"] = numpy.zeros_like(feed["input_ids"])
            hidden = self.session.run(None, feed)[0]
            mask = feed["attention_mask"][:, :, None]
            mean = (hidden * mask).sum(1) / mask.sum(1)  # mean pooling over the real tokens
            out.append(mean / numpy.linalg.norm(mean, axis=1, keepdims=True))
        return numpy.concatenate(out)

    def ask(self, question):
        scores, best = self.vectors @ self.embed([self.prefixes[0] + question])[0], {}
        for cid, score in zip(self.owner, scores):
            best[cid] = max(best.get(cid, -1), float(score))
        ranked = sorted(best, key=lambda cid: -best[cid])[:SHOWN]
        return {"proposals": ranked, "top": [(cid, round(best[cid], 3)) for cid in ranked]}


E5 = ("Xenova/multilingual-e5-small", ("query: ", "passage: "))  # the prefixes the model was trained with
MINILM = ("Xenova/paraphrase-multilingual-MiniLM-L12-v2", ("", ""))


# ---- running and reporting -----------------------------------------------------------------------

def searchers(catalogue):
    return {"ord": lambda: WordSearch(catalogue, table_names(), False),
            "ord+text": lambda: WordSearch(catalogue, table_names(), True),
            "jev": lambda: Jev(catalogue, False), "jev+text": lambda: Jev(catalogue, True),
            "jev+text+grind": lambda: Jev(catalogue, True, gate=True),
            "haiku": lambda: Haiku(catalogue),
            "e5": lambda: Local(catalogue, E5[0], False, E5[1]),
            "e5+text": lambda: Local(catalogue, E5[0], True, E5[1]),
            "minilm": lambda: Local(catalogue, MINILM[0], False, MINILM[1]),
            "minilm+text": lambda: Local(catalogue, MINILM[0], True, MINILM[1])}


def report(asked, results):
    sections = list(dict.fromkeys(q["section"] for q in asked))
    for name, answers in results.items():
        print(f"\n{name}")
        with_answer = [q for q in asked if q["kind"] != "none"]
        for section in sections:
            part = [q for q in asked if q["section"] == section and str(q["nr"]) in answers]
            ok = [q for q in part if right(q, answers[str(q["nr"])]["proposals"])]
            wrong = ", ".join(str(q["nr"]) for q in part if q not in ok)
            print(f"  {len(ok)}/{len(part)}  {section}" + (f"   fel: {wrong}" if wrong else ""))
        ok = sum(right(q, answers[str(q["nr"])]["proposals"]) for q in with_answer if str(q["nr"]) in answers)
        first = sum(bool(answers[str(q["nr"])]["proposals"][:1]) and answers[str(q["nr"])]["proposals"][0] in q["main"]
                    for q in with_answer if q["kind"] == "one" and str(q["nr"]) in answers)
        print(f"  rätt på frågor med svar: {ok}/{len(with_answer)}; huvudbegreppet överst: "
              f"{first}/{sum(q['kind'] == 'one' for q in with_answer)}")
        tokens = sum(a.get("input_tokens", 0) for a in answers.values())
        if tokens:
            print(f"  lästa ord-delar: {tokens}, kostnad {tokens * 0.042 / 1e6:.4f} dollar")


def main(argv):
    global QUESTIONS, RESULTS
    if "--set2" in argv:  # the second set of questions, with its own result file
        argv.remove("--set2")
        QUESTIONS, RESULTS = HERE / "fragerutan-provmangd-2.md", HERE / "fragerutan-matning-resultat-2.json"
    catalogue, asked = concepts(), questions()
    results = json.loads(RESULTS.read_text()) if RESULTS.exists() else {}
    if "--report" not in argv:
        available = searchers(catalogue)
        for name in argv or list(available):
            searcher, answers = available[name](), results.setdefault(name, {})
            for q in asked:
                if str(q["nr"]) not in answers:
                    answers[str(q["nr"])] = searcher.ask(q["question"])
                    RESULTS.write_text(json.dumps(results, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
                    print(name, q["nr"], answers[str(q["nr"])]["proposals"], flush=True)
    for base in [name for name in ("jev+text", "jev+text+grind", "e5+text", "minilm+text") if name in results]:
        # Derived, not asked: Jev never read the mapping tables, so the concepts of a table
        # element named in the question go first and Jev's own proposals after them.
        tables = WordSearch(catalogue, table_names(), False)
        results[base + "+tabell"] = {
            nr: {"proposals": (tables.table_hits(q["question"]) + [
                cid for cid in results[base][nr]["proposals"]
                if cid not in tables.table_hits(q["question"])])[:SHOWN]}
            for q in asked for nr in [str(q["nr"])] if nr in results[base]}
        RESULTS.write_text(json.dumps(results, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    report(asked, results)


if __name__ == "__main__":
    main(sys.argv[1:])
