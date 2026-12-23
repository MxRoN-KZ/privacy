"""Собирает страницы политик из папки «шаблоны»: python3 fill.py "Имя разработчика" почта@пример.com"""
import datetime, html, pathlib, re, sys

name, email = (sys.argv[1].strip(), sys.argv[2].strip()) if len(sys.argv) == 3 else sys.exit(__doc__)
if not name or not re.fullmatch(r"[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+", email):
    sys.exit("Нужны имя и правильный адрес почты.")
d = datetime.date.today()
name = html.escape(name)
mail = html.escape(email, quote=True)
swap = {
    "ИМЯ ИЛИ НАЗВАНИЕ РАЗРАБОТЧИКА": name, "DEVELOPER NAME": name,
    "EMAIL": f'<a href="mailto:{mail}">{mail}</a>',
    "ДД.ММ.ГГГГ": d.strftime("%d.%m.%Y"), "DD.MM.YYYY": d.strftime("%B %d, %Y"),
}
pattern = re.compile("|".join(map(re.escape, swap)))
for src in sorted(pathlib.Path("шаблоны").glob("*.html")):
    pathlib.Path(src.name).write_text(pattern.sub(lambda m: swap[m[0]], src.read_text("utf-8")), "utf-8")
    print("готово:", src.name)
