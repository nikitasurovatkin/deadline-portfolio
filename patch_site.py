import re
from pathlib import Path


def patch_block(text, block_pattern, item_pattern, insert_after, marker):
    def repl(match):
        block = match.group(0)
        if marker in block:
            return block
        return re.sub(
            item_pattern,
            lambda m: m.group(0) + insert_after,
            block,
            count=1,
            flags=re.S,
        )

    return re.sub(block_pattern, repl, text, count=1, flags=re.S)


def ensure_teal_css(text):
    if "--teal-dark:" not in text:
        if "--teal:" in text:
            text = re.sub(
                r"(--teal:\s*[^;]+;)",
                lambda m: m.group(1) + "\n      --teal-dark: #0f766e;\n      --teal-soft: #ccfbf1;",
                text,
                count=1,
            )
        else:
            text = re.sub(
                r"(--radius-xl:)",
                lambda m: "--teal: #0d9488;\n      --teal-dark: #0f766e;\n      --teal-soft: #ccfbf1;\n\n      " + m.group(1),
                text,
                count=1,
            )
    if ".switch-teal" not in text:
        css = (
            "    .nav-links a.switch-teal { color: var(--teal-dark); background: var(--teal-soft); }\n"
            "    .nav-links a.switch-teal:hover { background: #99f6e4; color: var(--teal-dark); }\n\n"
        )
        text = re.sub(r"([ \t]*\.burger-btn\s*\{)", lambda m: css + m.group(1), text, count=1)
    return text


# 1. cards.html
p = Path("cards.html")
s = p.read_text(encoding="utf-8")
green_favicon = (
    '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,'
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='18' fill='%2316a34a'/%3E"
    "%3Ccircle cx='48' cy='16' r='8' fill='%23d9f99d'/%3E"
    "%3Ctext x='12' y='44' font-family='Arial,sans-serif' font-weight='800' "
    "font-size='28' fill='%23ffffff'%3EDL%3C/text%3E%3C/svg%3E\" />"
)
s, n_fav = re.subn(r'<link\s+rel="icon"\s+type="image/svg\+xml"[^>]*>', lambda _: green_favicon, s, count=1)
s = ensure_teal_css(s)
s = patch_block(
    s,
    r'<nav class="nav-links"[^>]*>.*?</nav>',
    r'<a[^>]*href="web\.html"[^>]*>.*?</a>',
    '\n        <a href="bots.html" class="switch-teal">Telegram-боты</a>',
    'href="bots.html"',
)
s = patch_block(
    s,
    r'id="mobile-drawer"[^>]*>.*?</(?:nav|div)>',
    r'<a[^>]*href="web\.html"[^>]*>.*?</a>',
    '\n    <a href="bots.html" style="background: var(--teal-soft); color: var(--teal-dark);">Перейти к Telegram-ботам</a>',
    'href="bots.html"',
)
s = patch_block(
    s,
    r'<div class="footer-links">.*?</div>',
    r'<a[^>]*href="web\.html"[^>]*>.*?</a>',
    '\n        <a href="bots.html">Telegram-боты</a>',
    'href="bots.html"',
)
p.write_text(s, encoding="utf-8")
print(f"cards.html обновлён (favicon заменён: {bool(n_fav)})")

# 2. web.html
p = Path("web.html")
s = p.read_text(encoding="utf-8")
s, n_btn = re.subn(
    r'class="btn btn-green btn-sm"(>\s*Написать DeadLine\s*</a>)',
    r'class="btn btn-blue btn-sm"\1',
    s,
    count=1,
)
s = ensure_teal_css(s)
s = patch_block(
    s,
    r'<nav class="nav-links"[^>]*>.*?</nav>',
    r'<a[^>]*href="cards\.html"[^>]*>.*?</a>',
    '\n        <a href="bots.html" class="switch-teal">Telegram-боты</a>',
    'href="bots.html"',
)
s = re.sub(
    r'(<nav class="nav-links"[^>]*>.*?)Карточки Ozon/WB(.*?</nav>)',
    r"\1Карточки\2",
    s,
    count=1,
    flags=re.S,
)
s = re.sub(
    r'(<nav class="nav-links"[^>]*>.*?)Расчёт и бриф(.*?</nav>)',
    r"\1Бриф\2",
    s,
    count=1,
    flags=re.S,
)
s = patch_block(
    s,
    r'id="mobile-drawer"[^>]*>.*?</(?:nav|div)>',
    r'<a[^>]*href="cards\.html"[^>]*>.*?</a>',
    '\n    <a href="bots.html" style="background: var(--teal-soft); color: var(--teal-dark);">Перейти к Telegram-ботам</a>',
    'href="bots.html"',
)
s = patch_block(
    s,
    r'<div class="footer-links">.*?</div>',
    r'<a[^>]*href="cards\.html"[^>]*>.*?</a>',
    '\n        <a href="bots.html">Telegram-боты</a>',
    'href="bots.html"',
)
p.write_text(s, encoding="utf-8")
print(f"web.html обновлён (кнопка перекрашена: {bool(n_btn)})")

# 3. bots.html
p = Path("bots.html")
s = p.read_text(encoding="utf-8")
new_rail_css = """      .rail-nav {
        display: flex; flex-direction: column; gap: 8px; padding: 10px 7px;
        border-radius: 999px; background: rgba(255, 255, 255, 0.68);
        backdrop-filter: blur(14px); border: 1px solid rgba(255, 255, 255, 0.82); box-shadow: var(--shadow-sm);
      }
      .rail-dot {
        width: 30px; height: 30px; border-radius: 50%; display: grid; place-items: center;
        text-decoration: none; font-family: 'Unbounded', sans-serif; font-size: 10px;
        font-weight: 700; color: var(--muted); transition: all 0.25s var(--ease);
      }
      .rail-dot:hover, .rail-dot.active { background: var(--teal); color: #fff; transform: scale(1.08); }"""

s, n_rcss = re.subn(
    r"[ \t]*\.rail-nav\s*\{.*?\.rail-dot\.active\s*\{[^}]*\}",
    lambda _: new_rail_css,
    s,
    count=1,
    flags=re.S,
)

new_rail_html = """  <div class="side-rail-right" aria-label="Навигация по разделам">
    <nav class="rail-nav">
      <a href="#top" class="rail-dot active" data-section="top" title="Главное">01</a>
      <a href="#demo" class="rail-dot" data-section="demo" title="Живой симулятор">02</a>
      <a href="#integration" class="rail-dot" data-section="integration" title="Интеграция с сайтом">03</a>
      <a href="#scenarios" class="rail-dot" data-section="scenarios" title="Сценарии">04</a>
      <a href="#tariffs" class="rail-dot" data-section="tariffs" title="Тарифы">05</a>
      <a href="#calc" class="rail-dot" data-section="calc" title="Калькулятор и бриф">06</a>
    </nav>
  </div>"""

s, n_rhtml = re.subn(
    r'[ \t]*<div class="side-rail-right"[^>]*>.*?</div>\s*</div>',
    lambda _: new_rail_html,
    s,
    count=1,
    flags=re.S,
)
p.write_text(s, encoding="utf-8")
print(f"bots.html обновлён (CSS: {bool(n_rcss)}, HTML: {bool(n_rhtml)})")
