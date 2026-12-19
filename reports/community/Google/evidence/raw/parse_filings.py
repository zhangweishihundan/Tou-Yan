import re, html
d = r"<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw"
for n in ["def14a_2026.htm","10q_q3_2026.htm","10k_2025.htm"]:
    s = open(d+"\\"+n, encoding="utf-8", errors="ignore").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t\xa0]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n", s)
    open(d+"\\"+n.replace(".htm",".txt"),"w",encoding="utf-8").write(s)
    print(n, len(s))
