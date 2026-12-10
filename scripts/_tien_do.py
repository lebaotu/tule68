import sys
line = sys.argv[1]
p = "TIEN_DO.md"
s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
marker = "| Rà soát cuối (Mục 4–5)"
i = s.index(marker)
j = s.index(nl, i)
s = s[:j] + nl + line + s[j:]
open(p, "w", encoding="utf-8", newline="").write(s)
