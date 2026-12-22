"""Combines everything into one file: index.html"""
import pathlib, base64
S = pathlib.Path(__file__).parent / "src"; r = lambda n: (S/n).read_text()
def face(fam, wt, f): return f"@font-face{{font-family:'{fam}';font-weight:{wt};font-display:block;src:url(data:font/woff2;base64,{base64.b64encode((S/'fonts'/f).read_bytes()).decode()}) format('woff2')}}"
fonts = face("Jersey 15", 400, "jersey-15-latin-400-normal.woff2") + face("DM Mono", 400, "dm-mono-latin-400-normal.woff2")
h = r("template.html").replace("/*CSS*/", r("style.css").replace("/*FONTS*/", fonts)).replace("/*DATA*/", r("questions.json").replace("</", "<\\/"))
h = h.replace("/*JS*/", "const SCHEDULE=" + r("schedule.json") + ";\n" + "\n".join(r(f) for f in ["engine.js", "sprites.js", "scene.js", "audio.js", "game.js"]))
(S.parent/"index.html").write_text(h); print("index.html", len(h)//1024, "KB")
