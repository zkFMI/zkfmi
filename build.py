#!/usr/bin/env python3
"""Build the zero-base zkfmi.com site (6 root pages x EN/JA = 12 HTML pages).

Zero external dependencies beyond the Python standard library.
"""
import os, re, shutil, sys, json, datetime, html as htmlmod
import charts

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(ROOT, "pages")
PUBLIC = os.path.join(ROOT, "public")
SITE = "zkFMI"
DOMAIN = "https://zkfmi.com"
LANGS = ("en", "ja")

NAV_TOP = [
    ("Overview", "概要", "index.html"),
    ("Stablecoin Rail", "ステーブルコイン決済", "stablecoin-rail.html"),
    ("Architecture", "アーキテクチャ", "architecture.html"),
    ("Cryptography", "暗号・耐量子", "cryptography.html"),
    ("Regulatory", "規制・信頼境界", "trust-regulatory.html"),
    ("60-Day Pilot", "60日パイロット", "pilot.html"),
]

UI = {
    "en": {
        "skip": "Skip to content", "nav_primary": "Primary",
        "search": "Search", "search_aria": "Search (press /)", "theme": "Toggle theme", "menu": "Menu",
        "search_dialog": "Search zkFMI", "search_placeholder": "Search pages and sections…",
        "search_hint": "Type to search titles, headings and text. Esc closes.",
        "switch_label": "日本語", "switch_title": "日本語版を読む", "switch_lang": "ja",
        "tagline": "Programmable Financial Market Infrastructure Engine. Zero-TEE, post-quantum, non-custodial.",
        "meta": "zkfmi.com · MIT License · No protocol token.",
        "ecosystem_h": "Ecosystem",
        "ecosystem_links": [
            ("https://aemeth.fi/", "æmeth — Infrastructure Studio"),
            ("https://aethel.fi/", "Aethel — Programmable Receivables"),
            ("https://github.com/zkFMI", "GitHub — 9 Open-Source Repositories"),
        ],
        "pages_h": "Pages",
        "disclaimer": "Nothing on this site constitutes legal, regulatory, or investment advice. Released as open-source Rust and Solidity with no protocol token and zero custody of client funds or signing keys. Production routing of live client capital is strictly gated on independent third-party smart-contract and cryptographic audits, HSM key-management integration, and jurisdiction-specific legal finality sign-off.",
        "analytics_note_raw": " · analytics: privacy-preserving, no cookies",
        "analytics_note": " · analytics by Plausible: no cookies, no personal data",
    },
    "ja": {
        "skip": "本文へ", "nav_primary": "主要メニュー",
        "search": "検索", "search_aria": "検索（/ キー）", "theme": "配色を切り替える", "menu": "メニュー",
        "search_dialog": "zkFMI を検索", "search_placeholder": "ページ・見出しを検索…",
        "search_hint": "キーワードで検索します。Esc で閉じます。",
        "switch_label": "EN", "switch_title": "Read in English", "switch_lang": "en",
        "tagline": "プログラマブル金融市場インフラ（FMI）エンジン。Zero-TEE・耐量子・非カストディ。",
        "meta": "zkfmi.com · MIT ライセンス · 独自トークンなし。",
        "ecosystem_h": "エコシステム",
        "ecosystem_links": [
            ("https://aemeth.fi/ja/", "æmeth — 金融インフラ開発スタジオ"),
            ("https://aethel.fi/ja/", "Aethel — 支払ストリーム債権基盤"),
            ("https://github.com/zkFMI", "GitHub — 9 つのオープンソースリポジトリ"),
        ],
        "pages_h": "ページ",
        "disclaimer": "本サイトの内容は法的・規制・投資助言ではありません。本ソフトウェア群は独自トークンを持たず、顧客資金および署名鍵を一切預からない非カストディ型のオープンソース（Rust / Solidity）として公開されています。実資金を用いた本番稼働にあたっては、独立第三者機関によるスマートコントラクト監査および暗号監査、HSM 鍵管理連携、ならびに各法域における決済ファイナリティの法的確認を必須ゲートとしています。",
        "analytics_note_raw": " · 解析: プライバシー保護・cookie なし",
        "analytics_note": " · 解析は Plausible（cookie なし・個人データなし）",
    },
}

LOGO = '<svg class="logo" width="26" height="26" viewBox="0 0 64 64" aria-hidden="true"><g transform="translate(32,32) scale(0.95)"><line x1="0" y1="-30" x2="0" y2="30" stroke="var(--accent)" stroke-width="3" stroke-dasharray="4 3"/><rect x="-22" y="-26" width="44" height="12" rx="3" fill="none" stroke="var(--line-2)" stroke-width="3"/><rect x="-22" y="-6" width="44" height="12" rx="3" fill="none" stroke="var(--accent)" stroke-width="3"/><rect x="-22" y="14" width="44" height="12" rx="3" fill="none" stroke="var(--line-2)" stroke-width="3"/><rect x="-14" y="-23" width="10" height="6" rx="1" fill="var(--accent-2)"/><rect x="4" y="-23" width="10" height="6" rx="1" fill="var(--accent-3)"/><rect x="-14" y="17" width="10" height="6" rx="1" fill="var(--accent-2)"/><rect x="4" y="17" width="10" height="6" rx="1" fill="var(--accent-3)"/><polygon points="0,-9 7.8,-4.5 7.8,4.5 0,9 -7.8,4.5 -7.8,-4.5" fill="var(--accent)" stroke="var(--bg)" stroke-width="2" stroke-linejoin="round"/></g></svg>'

HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {site}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
{alternates}<meta property="og:site_name" content="zkFMI">
<meta property="og:title" content="{title} · {site}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{domain}/og.png">
<meta property="og:locale" content="{og_locale}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a0e13">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600{jpfont}&display=swap">
<link rel="stylesheet" href="{rel}style.css">
{analytics}<script>try{{var t=localStorage.getItem('zkfmi-theme');if(t)document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}</script>
</head>
<body class="{bodyclass}" data-search="{searchurl}">
<a class="skip" href="#main">{ui[skip]}</a>
<header class="hdr">
  <div class="wrap">
    <a class="brand" href="{L}index.html">{logo}<span class="mark">zk</span>FMI</a>
    <nav class="topnav" aria-label="{ui[nav_primary]}">
      {topnav}
      <a class="gh" href="https://github.com/zkFMI" rel="noopener">GitHub</a>
    </nav>
    <div class="tools">
      <a class="lang" href="{switch_href}" lang="{ui[switch_lang]}" hreflang="{ui[switch_lang]}" title="{ui[switch_title]}"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg><span>{ui[switch_label]}</span></a>
      <button class="search-btn" type="button" aria-label="{ui[search_aria]}" data-search-open><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span>{ui[search]}</span><kbd>/</kbd></button>
      <button class="theme" type="button" aria-label="{ui[theme]}" data-theme-toggle><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
      <button class="menu" type="button" aria-label="{ui[menu]}" aria-expanded="false" data-menu>≡</button>
    </div>
  </div>
</header>
<div class="search-modal" hidden data-search-modal>
  <div class="search-box" role="dialog" aria-label="{ui[search_dialog]}">
    <input type="search" placeholder="{ui[search_placeholder]}" autocomplete="off" data-search-input>
    <ul class="search-results" data-search-results></ul>
    <p class="search-hint">{ui[search_hint]}</p>
  </div>
</div>
"""

FOOT = """
<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="brand small">{logo}<span class="mark">zk</span>FMI</div>
        <p>{ui[tagline]}</p>
        <p class="muted">{meta}{analytics_note}</p>
      </div>
      <div>
        <h4>{ui[pages_h]}</h4>
        <ul>
{page_links}
        </ul>
      </div>
      <div>
        <h4>{ui[ecosystem_h]}</h4>
        <ul>
{eco_links}
        </ul>
      </div>
    </div>
    <p class="disclaimer">{ui[disclaimer]}</p>
  </div>
</footer>
<script src="{rel}site.js" defer></script>
</body>
</html>
"""


def analytics(lang):
    raw = os.environ.get("ZKFMI_ANALYTICS_HTML", "").strip()
    if raw:
        return raw + "\n", UI[lang]["analytics_note_raw"]
    domain = os.environ.get("ZKFMI_PLAUSIBLE_DOMAIN", "").strip()
    if not domain:
        return "", ""
    src = os.environ.get("ZKFMI_PLAUSIBLE_SRC", "").strip() or "https://plausible.io/js/script.outbound-links.js"
    tag = f'<script defer data-domain="{htmlmod.escape(domain)}" src="{htmlmod.escape(src)}"></script>\n'
    return tag, UI[lang]["analytics_note"]


def parse(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path}: missing header")
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    meta["body"] = m.group(2)
    for k in ("title", "description", "path", "section"):
        if k not in meta:
            sys.exit(f"{path}: header lacks {k}")
    return meta


def out_path_for(lang, path):
    return path if lang == "en" else "ja/" + path


def rel_prefix(out_path):
    return "../" * out_path.count("/")


def label(item, lang):
    return item[0] if lang == "en" else item[1]


def build_nav(L, current, lang):
    out = []
    for item in NAV_TOP:
        href = item[2]
        cls = ' class="on"' if href == current else ""
        out.append(f'<a{cls} href="{L}{href}">{label(item, lang)}</a>')
    return "\n      ".join(out)


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def expand_charts(body, chart_map):
    def rep(m):
        name = m.group(1)
        if name not in chart_map:
            sys.exit(f"unknown chart {name}")
        return chart_map[name]
    return re.sub(r"\{\{chart:([a-z_]+)\}\}", rep, body)


def search_entries(meta, body, out_path):
    entries = [{"t": meta["title"], "h": "", "u": out_path, "x": htmlmod.unescape(strip_tags(re.sub(r'<h2.*', '', body, flags=re.S)))[:1500]}]
    parts = re.split(r'(<h2 id="[^"]+">.*?</h2>)', body)
    for i in range(1, len(parts), 2):
        m = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', parts[i])
        text = htmlmod.unescape(strip_tags(parts[i + 1] if i + 1 < len(parts) else ""))
        entries.append({"t": meta["title"], "h": htmlmod.unescape(strip_tags(m.group(2))), "u": f"{out_path}#{m.group(1)}", "x": text[:3000]})
    return entries


def url_for(out_path):
    return DOMAIN + "/" if out_path == "index.html" else f"{DOMAIN}/{out_path}"


def render(meta, lang, chart_map, available):
    ui = UI[lang]
    path = meta["path"]
    out_path = out_path_for(lang, path)
    rel = rel_prefix(out_path)
    L = rel + ("ja/" if lang == "ja" else "")
    other = "ja" if lang == "en" else "en"
    other_L = rel + ("ja/" if other == "ja" else "")
    switch_href = other_L + (path if path in available[other] else "index.html")
    alternates = ""
    if path in available["en"] and path in available["ja"]:
        alternates = (f'<link rel="alternate" hreflang="en" href="{url_for(path)}">\n'
                      f'<link rel="alternate" hreflang="ja" href="{url_for("ja/" + path)}">\n'
                      f'<link rel="alternate" hreflang="x-default" href="{url_for(path)}">\n')
    body = expand_charts(meta["body"], chart_map)
    tag, note = analytics(lang)
    head = HEAD.format(
        lang=lang, title=htmlmod.escape(meta["title"]), site=SITE, description=htmlmod.escape(meta["description"]),
        canonical=url_for(out_path), alternates=alternates, og_locale="ja_JP" if lang == "ja" else "en_US",
        jpfont="&family=Noto+Sans+JP:wght@400;500;700" if lang == "ja" else "",
        rel=rel, L=L, logo=LOGO, bodyclass=meta["section"] + (" ja" if lang == "ja" else ""),
        searchurl=f"{rel}{'ja/' if lang == 'ja' else ''}search.json",
        topnav=build_nav(L, path, lang), switch_href=switch_href, domain=DOMAIN, analytics=tag, ui=ui,
    )
    if meta["section"] == "page":
        main = f'\n<main id="main" class="page-main">\n{body}\n</main>\n'
    else:
        main = f'\n<main id="main">\n{body}\n</main>\n'
    page_links = "\n".join(f'          <li><a href="{L}{h}">{label(item, lang)}</a></li>' for item in NAV_TOP for h in (item[2],))
    eco_links = "\n".join(f'          <li><a href="{h}" rel="noopener">{t}</a></li>' for h, t in ui["ecosystem_links"])
    foot = FOOT.format(rel=rel, logo=LOGO, page_links=page_links, eco_links=eco_links, ui=ui,
                       meta=ui["meta"], analytics_note=note)
    return head + main + foot, body, out_path


def load_pages():
    out = {"en": [], "ja": []}
    for lang in LANGS:
        d = PAGES if lang == "en" else os.path.join(PAGES, "ja")
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".html"):
                continue
            meta = parse(os.path.join(d, name))
            meta["file"] = name
            out[lang].append(meta)
    return out


def main():
    if os.path.isdir(PUBLIC):
        for name in os.listdir(PUBLIC):
            p = os.path.join(PUBLIC, name)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(PUBLIC, exist_ok=True)
    for static in os.listdir(os.path.join(ROOT, "static")):
        if static == "crypto-catalog-sources.json" or static == "technical-math.js":
            continue
        shutil.copy(os.path.join(ROOT, "static", static), os.path.join(PUBLIC, static))
    pages = load_pages()
    available = {lang: {m["path"] for m in pages[lang]} for lang in LANGS}
    en_files = {m["file"] for m in pages["en"]}
    for m in pages["ja"]:
        if m["file"] not in en_files:
            sys.exit(f"pages/ja/{m['file']} has no English original")
    written, urls = [], {}
    for lang in LANGS:
        chart_map = charts.all_charts(lang)
        index = []
        for meta in pages[lang]:
            html, body, out_path = render(meta, lang, chart_map, available)
            out = os.path.join(PUBLIC, out_path)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(html)
            written.append(out_path)
            urls.setdefault(meta["path"], {})[lang] = out_path
            index.extend(search_entries(meta, body, out_path))
        idx = os.path.join(PUBLIC, "search.json" if lang == "en" else "ja/search.json")
        os.makedirs(os.path.dirname(idx), exist_ok=True)
        with open(idx, "w", encoding="utf-8") as f:
            json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
        for path, by_lang in urls.items():
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url_for(p)}"/>' for l, p in by_lang.items()) if len(by_lang) > 1 else ""
            for l, p in by_lang.items():
                f.write(f"  <url><loc>{url_for(p)}</loc>{alts}</url>\n")
        f.write("</urlset>\n")
    print(f"built {len(written)} pages ({len(pages['en'])} en, {len(pages['ja'])} ja) into {PUBLIC}")


if __name__ == "__main__":
    main()
