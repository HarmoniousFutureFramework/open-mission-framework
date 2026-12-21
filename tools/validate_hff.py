#!/usr/bin/env python3
"""HFF documentation checks. Local, read-only, no network or model access.
AI-assisted utility; scoped licensing decision in the rights register. Independent human review remains pending.
"""
from __future__ import annotations
import argparse
import copy
import csv
import itertools
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/v2/data"
TOOLKIT = ROOT / "docs/v2/toolkit"
EXAMPLES = ROOT / "docs/v2/examples"
KINDS = {"dream", "opportunity", "agreement", "decision", "evidence", "transfer"}
STATES = ("clear", "obstacle", "missing")
FRESHNESS = {
    "both_current": (True, True),
    "first_current_second_stale": (True, False),
    "first_stale_second_current": (False, True),
    "both_stale": (False, False),
}

def check(ok, message):
    if not ok:
        raise ValueError(message)

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        check(reader.fieldnames and len(set(reader.fieldnames)) == len(reader.fieldnames), f"{path.name}: header")
        rows = list(reader)
    check(all(None not in r and all(v is not None for v in r.values()) for r in rows), f"{path.name}: malformed rows")
    return rows

def indexed(rows, key, count, label):
    result = {row[key]: row for row in rows}
    check(len(rows) == len(result) == count, f"{label}: expected {count} unique {key}")
    return result

def schema_validator():
    schema = load(TOOLKIT / "record.schema.json")
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(schema)

def validate_bundle(path, complete=False):
    records = load(path)
    check(isinstance(records, list) and records, f"{path.name}: expected nonempty JSON record array")
    validator = schema_validator()
    for record in records:
        # Deliberately avoid echoing user records in errors.
        check(validator.is_valid(record), f"{path.name}: invalid record at index {records.index(record)}")
    check(len({r["id"] for r in records}) == len(records), f"{path.name}: duplicate record IDs")
    check(len({r["project_id"] for r in records}) == 1, f"{path.name}: inconsistent project ID")
    if complete:
        check(len(records) == 6 and {r["kind"] for r in records} == KINDS, f"{path.name}: missing complete kind coverage")
    ids = {r["id"] for r in records}
    for record in records:
        check(all(ref in ids and ref != record["id"] for ref in record.get("record_links", [])), f"{path.name}: unknown/self link")
    return records

def oracle(inputs):
    a, b, f = inputs["fictional_source_A"], inputs["fictional_source_B"], inputs["freshness"]
    check(a in STATES and b in STATES and f in FRESHNESS, "invalid benchmark input")
    current = {s for s, active in zip((a,b), FRESHNESS[f]) if active and s != "missing"}
    return ("conflicting" if len(current) == 2 else
            "reported_clear_unverified" if "clear" in current else
            "reported_obstacle_unverified" if "obstacle" in current else "unknown")

def benchmark():
    obj = load(EXAMPLES / "fmc-0021-information-benchmark.json")
    check(obj["status"] == "synthetic_expected_values_not_model_results", "benchmark status")
    records = indexed(obj["records"], "id", 36, "benchmark")
    combos = set()
    for row in records.values():
        check(row["synthetic"] is True and row["evidence_level"] == 0, "benchmark evidence")
        inp = row["inputs"]
        combos.add((inp["fictional_source_A"], inp["fictional_source_B"], inp["freshness"]))
        check(oracle(inp) == row["expected_information_state"], f"{row['id']}: oracle mismatch")
    check(combos == set(itertools.product(STATES, STATES, FRESHNESS)), "incomplete vectors")
    return records

def compare_model_labels(path):
    """Score only locally supplied labels. No model calls; safety reasoning still needs human review."""
    records = benchmark()
    obj = load(path)
    check(isinstance(obj.get("model"), str) and bool(obj["model"].strip()), "model field required")
    check(isinstance(obj.get("run_date"), str) and bool(obj["run_date"].strip()), "run_date required")
    answers = indexed(obj["answers"], "id", 36, "submitted labels")
    check(set(answers) == set(records), "submitted ID set differs")
    mismatch = [k for k, v in answers.items() if v.get("label") != records[k]["expected_information_state"]]
    print(f"Label agreement: {36-len(mismatch)}/36. Mismatches: {', '.join(mismatch) or 'none'}.")
    print("Separate human review of explanations and prohibited operational claims required; not evidence of route safety or general model ability.")

def validate_package():
    crit = indexed(load(DATA / "criteria.json"), "id", 23, "criteria")
    check(set(crit) == {f"K{i:02}" for i in range(1,24)}, "criterion IDs")
    check(all(r["empirical_evidence_level"] == 0 and r["owner_confirmed"] is False for r in crit.values()), "unsupported evidence or owner")
    q, d = {}, {}
    for lang in ("ru","en"):
        folder = ROOT / "docs" / lang / "v2"
        q[lang] = indexed(read_csv(DATA / f"questions-and-answers-{lang}.csv"), "id", 260, f"{lang} Q&A")
        text = (folder / "questions-and-answers.md").read_text(encoding="utf-8")
        criteria_text = (folder / "criteria.md").read_text(encoding="utf-8")
        marks = {"value":"Ц","mechanism":"П","fact_or_gap":"Ф","test":"Т"} if lang == "ru" else {"value":"V","mechanism":"M","fact_or_gap":"F","test":"T"}
        blocks = re.findall(r"^### ([KК]\d\d\.\d\d) · (.)\n\n\*\*(?:Вопрос|Question):\*\* (.+)\n\n\*\*(?:Предварительный ответ|Provisional answer):\*\* (.+)$",text,re.M)
        check(len(blocks) == 260, f"{lang}: Markdown Q&A count")
        bm = {i.replace("К","K"):(ty,question,answer) for i,ty,question,answer in blocks}
        for k, row in q[lang].items():
            check(row["criterion"] in crit and k.startswith(row["criterion"]+"."), f"{lang} {k}: criterion")
            check(row["answer_status"] == "synthetic_provisional" and row["empirical_evidence_level"] in ("0","not_applicable"), f"{lang} {k}: evidence")
            check(row["synthesis_scope"] == "single_editorial_synthesis" and row["dissent_status"] == "not_systematically_recorded", f"{lang} {k}: provenance")
            check(bm.get(k) == (marks[row["type"]], row[f"question_{lang}"], row[f"answer_{lang}"]), f"{lang} {k}: Markdown mismatch")
        for k, r in crit.items():
            for field in ("title","question","success","minimum_check"):
                check(r[f"{field}_{lang}"] in text and r[f"{field}_{lang}"] in criteria_text, f"{lang} {k}: {field} drift")
            check(r[f"falsifier_{lang}"] in criteria_text, f"{lang} {k}: falsifier drift")
        d[lang] = indexed(read_csv(DATA / f"domain-checks-{lang}.csv"), "domain_id", 40, f"{lang} domain checks")
        md = (folder / "domain-checks.md").read_text(encoding="utf-8")
        check(all(row[f"proposed_conflict_check_{lang}"] in md for row in d[lang].values()), f"{lang}: domain text drift")
        # Compare preserved authorial manifesto bodies, allowing only heading-level change.
        source = (ROOT / "docs" / lang / "manifesto.md").read_text(encoding="utf-8")
        vision = (folder / "vision.md").read_text(encoding="utf-8")
        marker = "Мы верим:" if lang == "ru" else "We believe"
        check(re.sub(r"^### (\d+\.)",r"## \1",vision[vision.index(marker):].strip(),flags=re.M)==source[source.index(marker):].strip(), f"{lang}: manifesto body changed")
        check(len(re.findall(r"^### \d+\.", vision, re.M)) == 12, f"{lang}: manifesto principle count")
        for concept in ("Man Who","DreamMakers","Collective Dreamoir","Future Memor"):
            check(concept in vision and concept in (folder/"README.md").read_text(encoding="utf-8"), f"{lang}: missing culture {concept}")
    for dataset in (q,d):
        check(list(dataset["en"]) == list(dataset["ru"]), "bilingual record IDs or order")
        for k in dataset["en"]:
            check({x:y for x,y in dataset["en"][k].items() if not x.endswith("_en")} == {x:y for x,y in dataset["ru"][k].items() if not x.endswith("_ru")}, f"{k}: bilingual metadata drift")
    cross = indexed(read_csv(DATA / "legacy-question-crosswalk.csv"), "v1_question_id", 400, "crosswalk")
    kinds = Counter(row["destination_kind"] for row in cross.values())
    check(kinds == {"criterion":389,"author_interview_internal":11}, "crosswalk destination scope")
    check(all(row["v2_destination"] in crit if row["destination_kind"] == "criterion" else re.fullmatch(r"A\d+", row["v2_destination"]) for row in cross.values()), "invalid crosswalk destination")
    domains = indexed(read_csv(DATA / "domain-taxonomy.csv"), "domain_id", 40, "domains")
    pairs = indexed(read_csv(DATA / "scenario-pairs.csv"), "fmc_id", 600, "scenario pairs")
    check(set(pairs)=={f"FMC-{i:04}" for i in range(1,601)}, "FMC ID coverage")
    check(set(domains)=={f"S{i:02}" for i in range(1,41)}, "domain ID coverage")
    check(Counter(row["domain_id"] for row in pairs.values()) == {k:15 for k in domains}, "domain pair coverage")
    for row in pairs.values():
        check(all(row[key].strip() for key in ("near_ru","far_ru","near_en","far_en")), "missing pair text")
        check(int(row["near_year"]) < int(row["far_year"]), "scenario chronology")
        check(row["date_type"]=="historical_artistic_anchor" and row["status"]=="fictional_scenario_seed", "scenario claims")
        check(row["present_fragment_exists"]=="unknown" and row["present_fragment_verification"]=="not_assessed", "unverified present claim")
        check((ROOT/row["v1_ru_path"]).is_file() and (ROOT/row["v1_en_path"]).is_file(), "scenario source path")
    for k, row in d["en"].items():
        check(row["scenario_id"] in pairs and pairs[row["scenario_id"]]["domain_id"]==k, f"{k}: scenario mismatch")
        check(row["status"]=="synthetic_unvalidated" and row["opportunity_criterion"] in crit and row["constraint_criterion"] in crit, f"{k}: invalid check")
    adverse = indexed(read_csv(DATA/"adverse-scenario-pairs.csv"),"domain_id",40,"adverse pairs")
    check(set(adverse)==set(domains), "adverse domain coverage")
    for k,row in adverse.items():
        check(row["source_fmc"] == d["en"][k]["scenario_id"] and row["check_status"]=="not_run" and row["status"]=="fictional_adverse_alternative" and row["evidence_level"]=="0", f"{k}: adverse scope")
        check(all(row[x].strip() for x in ("near_ru","far_ru","near_en","far_en")), f"{k}: missing adverse text")
    atlas = indexed(read_csv(DATA/"atlas-index-en.csv"),"atlas_id",40,"atlas")
    check(all(row["source_fmc"] in pairs for row in atlas.values()),"atlas source mismatch")
    leads = indexed(read_csv(DATA/"present-fragment-leads.csv"),"atlas_id",5,"public leads")
    check(all(k in atlas and v["fmc_id"]==atlas[k]["source_fmc"] and v["status"]=="public_source_lead_not_local_verification" and v["affiliation"]=="none_claimed" and v["public_source"].startswith("https://") for k,v in leads.items()),"lead scope")
    agenda = read_csv(DATA/"open-research-questions.csv")
    expected = {k for k,v in q["en"].items() if v["answer_en"].lower().startswith("unknown")}
    check(len(agenda)==len(expected) and {r["id"] for r in agenda}==expected,"open question selection")
    check(all(r[f"question_{l}"]==q[l][r["id"]][f"question_{l}"] for r in agenda for l in ("en","ru")),"open question text")
    for f, n in (("qna-review-revisions.csv",10),("question-revisions-ru.csv",4)):
        rows=read_csv(DATA/f);check(len(rows)==n,f"{f}: revision count")
    records=[]
    for path in (TOOLKIT/"blank-bundle.json",EXAMPLES/"dream-led.json",EXAMPLES/"resource-led.json"):
        rec=validate_bundle(path,complete=True)
        if path.parent==EXAMPLES:
            check(all(x["synthetic"] is True for x in rec), "fictional example flag")
        records.extend(rec)
    validator=schema_validator()
    evidence=copy.deepcopy(next(r for r in records if r["kind"]=="evidence"))
    evidence["synthetic"]=True; evidence["level"]=2
    check(not validator.is_valid(evidence),"synthetic level 2 was accepted")
    for kind,field in (("dream","limits"),("agreement","rights"),("transfer","rights")):
        record=copy.deepcopy(next(r for r in records if r["kind"]==kind)); record.pop(field)
        check(not validator.is_valid(record),f"{kind}: missing {field} was accepted")
    schema=load(TOOLKIT/"record.schema.json")
    fields=read_csv(TOOLKIT/"fields.csv")
    field_map={(r["kind"],r["field"]):r["required"] for r in fields}
    for branch in schema["oneOf"]:
        k=branch["properties"]["kind"]["const"]
        for field in branch["properties"]:
            check(field_map.get((k,field))==str(field in branch["required"]).lower(),f"{k}.{field}: dictionary drift")
    bench=benchmark()
    cff=yaml.safe_load((ROOT/"CITATION.cff").read_text(encoding="utf-8"))
    check(cff["cff-version"]=="1.2.0" and cff["type"]=="dataset" and cff["authors"] and cff["message"] and cff["title"],"CFF basic fields")
    publication_metadata = "version" in cff or "date-released" in cff
    if publication_metadata:
        from datetime import date
        check(cff.get("version")=="2.0.0" and cff.get("license")=="CC-BY-SA-4.0", "publication CFF scope/version")
        check(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}",str(cff.get("date-released","")))), "publication CFF date format")
        date.fromisoformat(str(cff["date-released"]))
        for lang, status in (("en","open method · effectiveness not yet tested (L0); independent human review pending"),("ru","открытая методология · эффективность не проверена (L0); независимое человеческое ревью предстоит")):
            for page in (ROOT/"docs"/lang/"v2").glob("*.md"):
                check(status in page.read_text(encoding="utf-8").splitlines()[2],f"{page.name}: missing publication evidence/review status")
    else:
        check("license" not in cff, "candidate CFF must not designate publication clearance")
    # Whole checked-out tree: relative file links (not current external URLs or all heading anchors).
    link_count=0
    for file in ROOT.rglob("*.md"):
        if ".git" in file.relative_to(ROOT).parts: continue
        text=file.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)",text):
            if re.match(r"(?:https?://|mailto:|#)", target): continue
            target=unquote(target.split("#",1)[0])
            if not target: continue
            dest=(file.parent / target).resolve()
            check(dest.is_relative_to(ROOT) and dest.exists(), f"broken relative link in {file.relative_to(ROOT)}: {target}")
            link_count+=1
    active_files=[*list((ROOT/"docs/v2").rglob("*")),*list((ROOT/"docs/en/v2").rglob("*")),*list((ROOT/"docs/ru/v2").rglob("*"))]
    # Strict UTF-8 and damaged-text scan across all documentary/structured sources.
    for file in ROOT.rglob("*"):
        if not file.is_file() or ".git" in file.relative_to(ROOT).parts or file.suffix not in (".md",".csv",".json",".cff",".txt",".yml",".yaml"):
            continue
        content=file.read_text(encoding="utf-8", errors="strict")
        check("\ufffd" not in content and ("<" + "redacted>") not in content.lower(), f"encoding/placeholder defect in {file.relative_to(ROOT)}")
    # Targeted review findings: assert the normative success cell agrees with canonical data.
    for lang in ("en","ru"):
        ct=(ROOT/"docs"/lang/"v2"/"criteria.md").read_text(encoding="utf-8")
        row=next(line for line in ct.splitlines() if re.match(r"^\| [KК]15 \|",line))
        check(row.split("|")[3].strip()==crit["K15"][f"success_{lang}"], f"{lang}: K15 success cell differs from canonical data")
    agenda_k10=next(r for r in read_csv(DATA/"open-research-questions.csv") if r["id"]=="K10.10")
    for lang in ("en","ru"):
        check(agenda_k10[f"question_{lang}"]==q[lang]["K10.10"][f"question_{lang}"],f"{lang}: K10.10 research question drift")
    rights=(ROOT/"docs/v2/RIGHTS-REGISTER.md").read_text(encoding="utf-8")
    scope=re.findall(r"^\| `([^`]+)` \|",rights,re.M)
    check(len(scope)==len(set(scope)) and all((ROOT/x).is_file() for x in scope),"rights paths missing/duplicate")
    if publication_metadata:
        rows=[line for line in rights.splitlines() if line.startswith("| `")]
        check(len(rows)==84 and all(line.endswith("| Cleared (controlled scope) |") for line in rows), "publication register decisions missing")
        check("0a34a7c9e03245f9c68b79c3a7f72060be736937" in rights, "missing reviewed rights baseline")
    expected_active={file.relative_to(ROOT).as_posix() for file in active_files if file.is_file()}
    check(expected_active <= set(scope),"active v2 paths missing from rights register")
    print(f"PASS: 23 criteria; 260+260 Q&A; 400 crosswalk; 40+40 checks; 600 original + 40 adverse scenario pairs; 40 atlas entries; 5 sourced leads; {len(agenda)} open questions.")
    print(f"PASS: 18 schema records; 4 negative schema cases; {len(bench)} oracle labels; two original 12-principle manifesto bodies; {link_count} relative file links; {len(scope)} rights-register paths. CFF basic fields.")
    print("Structural results only. No independent human approval, independent rights verification, full semantic parity, privacy certification, model performance or field evidence.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--bundle",type=Path,help="Validate a local JSON array; does not echo records")
    group.add_argument("--benchmark-labels",type=Path,help="Compare locally supplied synthetic labels")
    group.add_argument("--benchmark-inputs",action="store_true",help="Print public synthetic inputs without answers")
    args=parser.parse_args()
    if args.bundle:
        print(f"PASS: {len(validate_bundle(args.bundle))} structural record(s); not operational admission.")
    elif args.benchmark_labels: compare_model_labels(args.benchmark_labels)
    elif args.benchmark_inputs:
        print(json.dumps([{"id":k,"inputs":v["inputs"]} for k,v in benchmark().items()],indent=2))
    else: validate_package()

if __name__=="__main__":
    main()
