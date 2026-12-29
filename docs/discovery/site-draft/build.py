"""Offline static navigation builder, proposal only; no network or deployment."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape as xml_escape
import json
import re
import shutil

STYLE = """*{box-sizing:border-box}body{margin:0;background:#f8f8f4;color:#243333;font:16px/1.65 system-ui,sans-serif}main,header,footer{max-width:74rem;margin:auto;padding:1.4rem 5vw}header{display:flex;gap:1rem;align-items:center;justify-content:space-between;border-bottom:1px solid #d7ddd6}header a{color:#255d4c}header strong{letter-spacing:.03em}h1,h2,h3{line-height:1.2;color:#163b31}h1{font-size:clamp(2.15rem,5vw,4rem);max-width:20ch;margin:.4em 0}h2{font-size:1.65rem;margin:1.8em 0 .55em}p{max-width:66ch}a{color:#155a47;text-underline-offset:.19em}a:focus-visible{outline:3px solid #bf7325;outline-offset:3px}section{margin-bottom:1.2rem}.status{border-left:4px solid #a97430;background:#f4eddf;padding:1rem 1.25rem;max-width:76ch}.primary{display:inline-block;background:#1e5747;color:white;padding:.75rem 1.1rem;border-radius:.35rem;font-weight:600;text-decoration:none;margin:.4rem .4rem .4rem 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1rem}.item{background:white;border:1px solid #dce2d9;border-radius:.5rem;padding:1rem}.item h3{margin:0 0 .5rem;font-size:1.13rem}.item p{font-size:.95rem;margin:.5em 0}.links{display:flex;flex-wrap:wrap;gap:.9rem}.muted{font-size:.93rem;color:#4e625a}footer{border-top:1px solid #d7ddd6;margin-top:1rem}"""
COPY = {
    "en": {
        "title": "Harmonious Future Framework (HFF)",
        "description": "An open bilingual method for exploring possible futures and turning selected ideas into voluntary, testable collaboration. Its effectiveness is not established.",
        "audience": "For people and AI assistants",
        "intro": "Imagine a future worth creating. Check reality and existing alternatives. Agree on a small, reversible action. Record what happened and share lessons, including failures. You can use HFF without membership or any founder-linked product.",
        "status": "Official method v2.0.0: L0 (effectiveness not yet tested). Independent human review and first independent pilot are pending. This is documentation and research, not an operating project intake, funding service, or AI-agent platform.",
        "lite": "Try HFF Lite (30 minutes)",
        "guide": "AI Discovery Guide",
        "method": "Understand the method",
        "method_intro": "Read the versioned method, cultural vision and evaluation plans. Fictional scenarios and AI-assisted reviews are not field evidence.",
        "steps": "Vision → Reality → Agreement → Action → Evidence → Transfer",
        "croi": "CROI research proposal",
        "croi_intro": "Civilizational Return on Investment (v0.1.1-rc2) is an unadopted L0 proposal for comparing value, costs, uncertainty and alternatives. It does not authorize scoring, ranking or resource allocation.",
        "portfolio": "Six project research references",
        "portfolio_intro": "These six descriptions share an initiator, Serhii Cheromush, and are not HFF admissions or verified impact results. NARI, Manna and Co:llective have disclosed related-provider relationships. Read the portfolio disclosures and applicable rights before reuse. Operational maturity varies by project.",
        "portfolio_link": "Portfolio and disclosures",
        "rights": "Text rights and exclusions",
        "feedback": "What can a newcomer do?",
        "feedback_intro": "Try the private Lite exercise, read the materials, or offer criticism in a public GitHub issue. Do not submit sensitive data. No response, project admission, funding or collaboration is promised.",
        "issue": "Public feedback (GitHub Issues)",
        "machine": "Sources for humans and AI",
        "machine_intro": "GitHub is the canonical versioned source. The source index and reading copies are navigation aids; their existence does not validate claims or give agents authority. Follow links to the sources and state what you actually read.",
        "raw": "Raw Markdown",
        "reading": "Reading copy (Google Docs)",
        "web": "GitHub text",
        "policy": "Method rights and licensing",
        "credit": "Original concept: Serhii Cheromush. DreamMakers initiative context; use is independent of membership. This proposed navigation page is an AI-assisted adaptation. See the underlying texts for attribution, rights scope and exclusions.",
        "switch": "Русский",
        "preview": "Offline preview, not an official hosted website."
    },
    "ru": {
        "title": "Harmonious Future Framework (HFF)",
        "description": "Открытая двуязычная методология для осмысления возможных будущих и превращения отдельных идей в добровольное, проверяемое сотрудничество. Эффективность пока не установлена.",
        "audience": "Для людей и ИИ-ассистентов",
        "intro": "Представьте будущее, которое хочется создать. Проверьте реальность и существующие альтернативы. Договоритесь о небольшом обратимом действии. Запишите, что получилось, и передайте опыт, включая неудачи. Для применения HFF не нужно вступать в сообщество или пользоваться продуктами инициатора.",
        "status": "Официальная методология v2.0.0: L0 (эффективность не проверена). Независимое человеческое ревью и первый независимый пилот ещё предстоят. Это документация и исследовательская работа, а не действующий приём проектов, сервис финансирования или платформа ИИ-агентов.",
        "lite": "Попробовать HFF Lite (30 минут)",
        "guide": "AI Discovery Guide",
        "method": "Как устроен метод",
        "method_intro": "Изучите версионированную методологию, культурное видение и план оценки. Вымышленные сценарии и ИИ-рецензии не являются полевыми доказательствами.",
        "steps": "Видение → Реальность → Соглашение → Действие → Доказательства → Передача",
        "croi": "Исследовательское предложение CROI",
        "croi_intro": "Civilizational Return on Investment (v0.1.1-rc2) — не принятое предложение уровня L0 о сравнении ценности, затрат, неопределённости и альтернатив. Оно не разрешает выставлять баллы, ранжировать проекты или распределять ресурсы.",
        "portfolio": "Шесть исследовательских референсов проектов",
        "portfolio_intro": "Все шесть описаний связаны с общим инициатором Сергеем Черёмушем. Это не принятые HFF проекты и не подтверждённые результаты воздействия. Между NARI, Manna и Co:llective раскрыты отношения связанных поставщиков. Перед использованием прочитайте раскрытия портфеля и условия лицензии. Операционная зрелость проектов различается.",
        "portfolio_link": "Портфель и раскрытия",
        "rights": "Права на тексты и исключения",
        "feedback": "Что можно сделать сегодня?",
        "feedback_intro": "Попробовать Lite на своей идее приватно, прочитать материалы или предложить критику через публичный GitHub Issue. Не публикуйте чувствительные данные. Ответ, приём проекта, финансирование или сотрудничество не гарантированы.",
        "issue": "Публичная обратная связь (GitHub Issues)",
        "machine": "Источники для людей и ИИ",
        "machine_intro": "GitHub — канонический версионированный источник. Индекс и копии для чтения помогают навигации; их наличие не подтверждает утверждения и не даёт агентам полномочий. Переходите к первоисточникам и отмечайте, что действительно прочитали.",
        "raw": "Markdown",
        "reading": "Копия для чтения (Google Docs)",
        "web": "Текст на GitHub",
        "policy": "Права и лицензирование методологии",
        "credit": "Автор исходной концепции: Сергей Черёмуш (Serhii Cheromush). Инициатива в контексте DreamMakers; членство не требуется. Эта предложенная навигационная страница подготовлена с помощью ИИ. Атрибуция, объём прав и исключения определены в исходных текстах.",
        "switch": "English",
        "preview": "Офлайн-предпросмотр, не официальный опубликованный сайт."
    }
}
NAMES = {"en": {"vision":"Cultural vision","evaluation":"Evidence and evaluation","pilot":"First independent pilot plan","governance":"Governance and participation","croi-en":"CROI overview (EN)","croi-ru":"CROI detailed proposal (RU)"},
         "ru": {"vision":"Культурное видение (EN)","evaluation":"Доказательность и оценка (EN)","pilot":"План первого независимого пилота (EN)","governance":"Управление и участие (EN)","croi-en":"Обзор CROI (EN)","croi-ru":"Подробное предложение CROI (RU)"}}
IDS = ("nari","manna","collective","homo-deus","celestia","inspiration")

def link(url, label, css=None):
    cls = f' class="{escape(css, quote=True)}"' if css else ""
    return f'<a href="{escape(url, quote=True)}"{cls}>{escape(label)}</a>'

def origin_url(value):
    parsed = urlsplit(value)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.path not in ("", "/"):
        raise ValueError("Use an approved HTTPS host origin with no path, credentials, query or fragment.")
    if not re.fullmatch(r"https://[A-Za-z0-9.-]+(?::[0-9]{1,5})?/?", value):
        raise ValueError("Use a plain ASCII HTTPS host origin.")
    return value.rstrip("/")

def page(lang, index, origin, preview):
    t = COPY[lang]
    src = {x["id"]: x for x in index["sources"]}
    other = "ru.html" if lang == "en" else "index.html"
    here = "index.html" if lang == "en" else "ru.html"
    alt = "ru" if lang == "en" else "en"
    def source(identifier, label=None):
        x = src[identifier]
        refs = [link(x["web"], t["web"]), link(x["markdown"], t["raw"])]
        if x.get("reading_copy"):
            refs.append(link(x["reading_copy"], t["reading"]))
        return f'<article class="item"><h3>{escape(label or x["title"])}</h3><div class="links">{" ".join(refs)}</div></article>'
    def grid(ids):
        return '<div class="grid">' + "".join(source(i, NAMES[lang].get(i)) for i in ids) + '</div>'
    # No executable JS. Structured data describes only this page and its canonical versioned source.
    schema = {"@context":"https://schema.org","@type":"WebPage","name":t["title"],"description":t["description"],"inLanguage":lang,"url":f"{origin}/{here}","isPartOf":{"@type":"WebSite","name":t["title"],"url":f"{origin}/index.html"},"about":{"@type":"Thing","name":"Harmonious Future Framework","sameAs":index["canonical_repository"]}}
    schema_json = json.dumps(schema, ensure_ascii=False).replace("<", "\\u003c")
    status = escape(t["status"])
    notice = f'<p class="muted">{escape(t["preview"])}</p>' if preview else ""
    meta = '<meta name="robots" content="noindex,nofollow">' if preview else '<meta name="robots" content="index,follow">'
    method_id = f"method-{lang}"
    method_label = "Method v2.0.0 (EN)" if lang == "en" else "Метод v2.0.0 (RU)"
    return f'''<!doctype html>
<html lang="{lang}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t["title"])}</title><meta name="description" content="{escape(t["description"], quote=True)}">{meta}
<link rel="canonical" href="{origin}/{here}"><link rel="alternate" hreflang="{alt}" href="{origin}/{other}">
<script type="application/ld+json">{schema_json}</script>
<style>{STYLE}</style></head>
<body>
<header><strong>HFF</strong><a href="{other}" lang="{alt}" hreflang="{alt}">{escape(t["switch"])}</a></header>
<main>{notice}
<section><p class="muted">{escape(t["audience"])}</p><h1>{escape(t["title"])}</h1>
<p>{escape(t["description"])}</p><p>{escape(t["intro"])}</p>
<div class="status">{status}</div>
<p>{link(src[f"lite-{lang}"]["web"], t["lite"], "primary")} {link(src["guide"]["web"], t["guide"])}</p></section>
<section><h2>{escape(t["method"])}</h2><p>{escape(t["method_intro"])}</p><p><strong>{escape(t["steps"])}</strong></p>
<div class="grid">{source(method_id, method_label)}{"".join(source(i,NAMES[lang][i]) for i in ("vision","evaluation","pilot","governance"))}</div></section>
<section><h2>{escape(t["croi"])}</h2><p>{escape(t["croi_intro"])}</p>{grid(("croi-en","croi-ru"))}</section>
<section><h2>{escape(t["portfolio"])}</h2><p>{escape(t["portfolio_intro"])}</p>
<p>{link(index["project_references"]["current_overview"],t["portfolio_link"])} · {link(index["project_references"]["current_text_rights"],t["rights"])}</p>{grid(IDS)}</section>
<section><h2>{escape(t["feedback"])}</h2><p>{escape(t["feedback_intro"])}</p><p>{link(index["participation"]["public_method_feedback"],t["issue"])}</p></section>
<section><h2>{escape(t["machine"])}</h2><p>{escape(t["machine_intro"])}</p><p>{link("llms.txt","llms.txt")} · {link("discovery.json","discovery.json")} · {link(index["canonical_repository"],"GitHub")}</p>{source("guide",t["guide"])}</section>
</main><footer><p>{escape(t["credit"])}</p><p>{link(index["rights"]["method_policy"],t["policy"])} · {link(index["rights"]["project_text_scope"],t["rights"])}</p></footer>
</body></html>
'''

def build(source, output, origin, preview):
    origin = origin_url(origin)
    index = json.loads((source / "discovery.json").read_text(encoding="utf-8"))
    if index.get("name") != "Harmonious Future Framework" or index.get("format_version") != "0.1":
        raise ValueError("Expected reviewed HFF discovery index v0.1")
    if index["official_method"]["effectiveness_evidence"] != "L0" or index["participation"]["operational_project_intake"] is not False or index["participation"]["allocation"] is not False:
        raise ValueError("Public status no longer matches this proposal. Review page text before building.")
    if index["project_references"]["published_passport_version"] != "0.5.0-rc2":
        raise ValueError("Passport snapshot changed; review the navigation copy.")
    # Prepare all content before creating the new, isolated output directory.
    pages = {("index.html" if lang == "en" else "ru.html"):page(lang,index,origin,preview) for lang in COPY}
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{xml_escape(origin+'/'+p)}</loc></url>\n" for p in pages) + "</urlset>\n"
    robots = "User-agent: *\nDisallow: /\n" if preview else f"User-agent: *\nDisallow:\nSitemap: {origin}/sitemap.xml\n"
    output.mkdir(parents=True, exist_ok=False)
    for name, data in {**pages, "robots.txt":robots, "sitemap.xml":sitemap}.items():
        (output/name).write_text(data,encoding="utf-8")
    for name in ("llms.txt","discovery.json"):
        shutil.copyfile(source/name,output/name)

if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--source",type=Path,required=True,help="Reviewed checkout containing llms.txt and discovery.json from companion PR.")
    ap.add_argument("--output",type=Path,required=True,help="A new local directory; no existing files will be overwritten.")
    ap.add_argument("--origin",default="https://example.invalid",help="Chosen HTTPS host origin; placeholder suitable only for preview.")
    ap.add_argument("--public-candidate",action="store_true",help="Generate an indexable local candidate; does not publish.")
    args=ap.parse_args()
    if args.public_candidate and args.origin == "https://example.invalid":
        ap.error("An actual approved host origin is required for a public candidate.")
    build(args.source,args.output,args.origin,not args.public_candidate)
