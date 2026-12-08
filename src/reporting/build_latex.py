"""Dựng report/report.pdf theo template LaTeX của UIT từ report/report.md.

    python -m src.reporting.build_latex

Các bước: bỏ trang bìa và mục lục viết tay trong report.md (template đã có bìa và \\tableofcontents), dùng pandoc
chuyển thân bài sang LaTeX, ghi report/latex/main.tex, biên dịch report/latex/report.tex bằng pdflatex cho tới khi
mục lục ổn định rồi chép PDF thành report/report.pdf. Không sửa tay main.tex: nội dung sửa ở report_template.md,
trang bìa và khai báo ký tự Unicode sửa ở report/latex/report.tex.

Cần pandoc và pdflatex (TinyTeX-1 kèm các gói vntex, babel-vietnamese, hyphen-vietnamese, fancyhdr, tocloft,
pdflscape, cm-super). Không có trên PATH thì tìm ở D:\\Programs\\pandoc và D:\\Programs\\TinyTeX\\bin\\windows.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys

from ..config import ROOT

LATEX = ROOT / "report" / "latex"
TOOLS = {  # lệnh: (thư mục thử khi không có trên PATH, hướng dẫn cài)
    "pandoc": (r"D:\Programs\pandoc", "Tải pandoc-*-windows-x86_64.zip ở https://github.com/jgm/pandoc/releases, giải nén vào D:\\Programs\\pandoc."),
    "pdflatex": (r"D:\Programs\TinyTeX\bin\windows", "Tải TinyTeX-1 cho Windows ở https://github.com/rstudio/tinytex-releases/releases, giải nén vào "
                 "D:\\Programs\\TinyTeX rồi chạy: tlmgr install vntex babel-vietnamese hyphen-vietnamese fancyhdr tocloft pdflscape cm-super."),
}
# Markdown của pandoc, tắt các phần mở rộng mà src.reporting.md2docx không hiểu để hai bản PDF/Word đọc report.md giống nhau
FORMAT = ("markdown+autolink_bare_uris-auto_identifiers-fancy_lists-example_lists-raw_html-raw_tex-latex_macros"
          "-citations-superscript-subscript-yaml_metadata_block")
VIET = set("àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ")
VIET |= {c.upper() for c in VIET} | set("“”‘’–—")

# Bố cục bảng. Bề rộng tính bằng "ký tự" = CHAR em; kích thước trang lấy theo geometry trong report.tex (pt).
W_PORTRAIT, W_LANDSCAPE = 469.5, 745.0      # \textwidth của trang dọc, \textheight (bề ngang khi xoay trang)
SIZES = [("small", 10.95), ("footnotesize", 10.0), ("scriptsize", 8.0)]
SEP, CHAR, BOLD = 4, 0.5, 1.15      # \tabcolsep (pt), em mỗi ký tự, hệ số chữ đậm của hàng tiêu đề
PM = "\N{NO-BREAK SPACE}±\N{NO-BREAK SPACE}"    # "a ± b" nối bằng dấu cách không ngắt
RAW = "```{=latex}\n%s\n```"


def tool(name: str) -> str:
    exe = shutil.which(name) or shutil.which(name, path=TOOLS[name][0])
    if not exe:
        raise SystemExit(f"Không tìm thấy {name} trên PATH hoặc trong {TOOLS[name][0]}. {TOOLS[name][1]}")
    return exe


def warn(msg: str):
    print("CẢNH BÁO:", msg)


def kind(l: str) -> str:
    """Loại dòng Markdown, phân biệt giống src.reporting.md2docx."""
    if not l.strip():
        return "blank"
    if l.strip().startswith("<!--") and l.strip().endswith("-->"):
        return "comment"
    if l.startswith("```"):
        return "fence"
    if l.startswith("|"):
        return "table"
    if re.match(r"#{1,6}\s", l):
        return "head"
    if re.match(r"!\[.*\]\([^()]+\)$", l.strip()):
        return "img"
    if re.match(r"\s*([-*]|\d+\.)\s+", l):
        return "list"
    return "text"


def esc(l: str) -> str:
    """Dấu \\ ngoài `code` và $công thức$ là ký tự thường (pandoc coi là ký tự thoát)."""
    return "".join(p if k % 2 else p.replace("\\", "\\\\") for k, p in enumerate(re.split(r"(`[^`]*`|\$[^$ ][^$]*\$)", l)))


def table(block: list[str], max_size: str | None = None, caption: str = "") -> list[str]:
    """Viết lại một bảng: bề rộng từng cột theo nội dung (số gạch ở dòng phân cách), kèm lệnh chọn cỡ chữ
    và xoay ngang trang nếu bảng quá nhiều cột. `max_size`: cỡ chữ lớn nhất được thử (dòng chú thích
    `<!-- table-size: footnotesize -->` ngay trước bảng trong report.md), dùng khi bảng ngang tràn vài hàng sang trang sau.
    `caption`: tên bảng (dòng "Bảng: ..." ngay sau bảng trong report.md); pandoc đặt thành \\caption nên bảng có số."""
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in block if not re.match(r"^\|\s*:?-{2,}", l.strip())]
    n = max(len(r) for r in rows)
    rows = [r + [""] * (n - len(r)) for r in rows]

    def widths(glue: bool) -> tuple[list[float], list[float]]:
        """Mỗi cột: bề rộng tối thiểu (từ dài nhất không ngắt được, cột có ô từ 4 từ trở lên thì ít nhất 10 ký tự)
        và bề rộng để không ô nào phải xuống dòng."""
        lo, nat = [3.0] * n, [3.0] * n
        for i, r in enumerate(rows):
            for j, c in enumerate(r):
                c = re.sub(r"[*`]", "", c).replace(" ± ", PM if glue else " ± ")
                size = lambda t: (BOLD if i == 0 else 1.0) * (len(t) + 0.5 * sum(ch.isupper() for ch in t)) + 1
                word = max(size(t) for t in re.split(r"[ \t]+|(?<=[/_])|(?<=\w-)(?=[^\W\d])", c))
                lo[j] = max(lo[j], word, 10.0 if i and c.count(" ") >= 3 else 0.0)
                nat[j] = max(nat[j], size(c))
        return lo, nat

    # thứ tự thử: trang dọc trước trang ngang, giữ "a ± b" trên một dòng trước khi cho ngắt, cỡ chữ lớn trước nhỏ
    sizes = SIZES[[s for s, _ in SIZES].index(max_size):] if max_size else SIZES
    tries = [(land, glue, size, pt) for land in (False, True) for glue in (True, False) for size, pt in sizes]
    for land, glue, size, pt in tries + [(True, False, "tiny", 6.0)]:
        cap = ((W_LANDSCAPE if land else W_PORTRAIT) - 2 * SEP * (n - 1)) / (CHAR * pt)
        lo, nat = widths(glue)
        if sum(lo) <= cap:
            break
    hi = [max(a, min(b, 40.0)) for a, b in zip(lo, nat)]        # cột chữ dài: mong muốn tối đa 40 ký tự
    if sum(hi) > cap:                                           # thiếu chỗ: chia phần dư theo nhu cầu của từng cột
        w = [a + (cap - sum(lo)) * (b - a) / (sum(hi) - sum(lo) or 1) for a, b in zip(lo, hi)]
    else:                                                       # thừa chỗ: nới các cột chữ dài, bảng hẹp thì thu lại
        more = [max(b - a, 0.0) for a, b in zip(hi, nat)]
        extra = min(cap - sum(hi), sum(more))
        w = [a + (extra * m / sum(more) if extra else 0.0) for a, m in zip(hi, more)]
    part = (sum(w) * CHAR * pt + 2 * SEP * (n - 1)) / (W_LANDSCAPE if land else W_PORTRAIT)
    pre = (f"\\begingroup\\{size}\\setlength{{\\tabcolsep}}{{{SEP}pt}}\\renewcommand{{\\arraystretch}}{{1.2}}"
           + (f"\\setlength{{\\linewidth}}{{{part:.3f}\\linewidth}}" if part < 0.95 else ""))
    lines = ["| " + " | ".join(esc(c.replace(" ± ", PM if glue else " ± ")) for c in r) + " |" for r in rows]
    lines.insert(1, "|" + "|".join("-" * max(3, round(300 * x / sum(w))) for x in w) + "|")
    capt = ["", ": " + esc(caption)] if caption else []        # đoạn ": tên" ngay sau bảng là caption của pandoc
    return [RAW % ("\\begin{landscape}\n" * land + pre), "", *lines, *capt, "", RAW % ("\\endgroup" + "\n\\end{landscape}" * land)]


def heading(l: str) -> list[str]:
    """Tiêu đề đánh số tay ("### 5.13 Tên mục"): bỏ số tay và đặt bộ đếm của LaTeX đúng bằng số đó, để số mục
    trong bài và trong mục lục khớp với các chỗ nhắc "mục 5.13" mà không bị lặp số."""
    m = re.match(r"(#{2,4})\s+(\d+(?:\.\d+)*)\.?\s+(.*)", l)
    nums = [int(x) for x in m.group(2).split(".")] if m else []
    if not m or len(nums) != len(m.group(1)) - 1:
        warn("tiêu đề không có số tay đúng cấp, LaTeX tự đánh số tiếp: " + l.strip())
        return [esc(l)]
    names = ["section", "subsection", "subsubsection"][:len(nums)]
    return [RAW % "".join(f"\\setcounter{{{c}}}{{{v}}}" for c, v in zip(names, nums[:-1] + [nums[-1] - 1])), "", f"{m.group(1)} {esc(m.group(3))}"]


def prepare(md: str) -> tuple[str, int, int]:
    """Markdown đưa cho pandoc: bỏ bìa và mục lục viết tay, tách các khối bằng dòng trống, viết lại bảng và
    tiêu đề. Trả về (markdown, số bảng, số hình)."""
    md = re.sub(r"<!-- cover -->.*?<!-- /cover -->", "", md, flags=re.S)
    md = re.sub(r"^## Mục lục[ \t]*\n(?:[ \t]*\n|[ \t]*\d+\..*\n)*", "", md, flags=re.M)
    lines, out, prev, i, n_tab, n_fig, n_head, size_hint = md.splitlines(), [], "blank", 0, 0, 0, 0, None
    while i < len(lines):
        l, k, j = lines[i], kind(lines[i]), i + 1
        if k == "comment" or l.strip() == "---":
            if "pagebreak" in l and n_head:         # ngắt trang trước mục đầu tiên chỉ để tách bìa trong bản Word
                out += ["", RAW % "\\newpage", ""]
            size_hint = (re.search(r"table-size:\s*(\w+)", l) or [None, size_hint])[1]
            i, prev = j, "blank"
            continue
        if k != prev or k in ("img", "head"):       # pandoc cần dòng trống giữa các khối khác loại, md2docx thì không
            out.append("")
        if k == "fence":
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            j += 1
            out += lines[i:j]
        elif k == "table":
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            end, capt = j, ""
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].startswith("Bảng: "):     # tên bảng ngay sau bảng (build_report thêm sau mỗi {{T:...}})
                capt, j = lines[j][len("Bảng: "):].strip(), j + 1
            else:
                j = end
            out += table(lines[i:end], size_hint, capt); n_tab += 1; size_hint = None
        elif k == "head":
            out += heading(l); n_head += 1
        elif k == "img" and not (ROOT / "report" / re.search(r"\(([^()]+)\)$", l.strip()).group(1)).exists():
            warn("thiếu file hình, đã thay bằng dòng chữ: " + l.strip()[-70:])
            out.append("*(thiếu hình: " + esc(l.strip()[1:]) + ")*")
        else:
            out.append(esc(l)); n_fig += k == "img"
        i, prev = j, k
    return "\n".join(out) + "\n", n_tab, n_fig


def postprocess(tex: str) -> str:
    tex = tex.replace("\\begin{minipage}[b]{\\linewidth}\\raggedright\n", "\\begin{minipage}[b]{\\linewidth}\\raggedright\\bfseries\n")
    # cho phép ngắt dòng sau "/" và "_" (đường dẫn, tên file), trừ trong \url và đường dẫn hình
    parts = re.split(r"(\\url\{[^}]*\}|\\href\{[^}]*\}|\\includegraphics.*)", tex)
    return "".join(p if k % 2 else re.sub(r"(/|\\_)", r"\1\\allowbreak{}", p) for k, p in enumerate(parts))


def check(tex: str, n_tab: int, n_fig: int):
    """Tự kiểm tra: pandoc phải nhận đủ số bảng và số hình, mọi ký tự ngoài tiếng Việt phải được khai báo trong report.tex."""
    got = (tex.count("\\begin{longtable}"), tex.count("\\begin{figure}"))
    if got != (n_tab, n_fig):
        warn(f"report.md có {n_tab} bảng, {n_fig} hình nhưng main.tex có {got[0]} bảng, {got[1]} hình")
    known = {chr(int(h, 16)) for h in re.findall(r"\\DeclareUnicodeCharacter\{([0-9A-Fa-f]+)\}", (LATEX / "report.tex").read_text(encoding="utf-8"))}
    odd = sorted({c for c in tex if ord(c) > 127} - VIET - known)
    if odd:
        warn("ký tự chưa khai báo, pdflatex sẽ báo lỗi; thêm \\DeclareUnicodeCharacter vào report/latex/report.tex cho: "
             + " ".join(f"{c} (U+{ord(c):04X})" for c in odd))


def build() -> int:
    """Chạy pdflatex tới khi không còn yêu cầu chạy lại (mục lục, bề rộng bảng), in cảnh báo, trả về số trang."""
    cmd = [tool("pdflatex"), "-interaction=nonstopmode", "-halt-on-error", "report.tex"]
    for _ in range(5):
        r = subprocess.run(cmd, cwd=LATEX, capture_output=True)
        log = (LATEX / "report.log").read_text(encoding="utf-8", errors="replace")
        if r.returncode != 0:
            err = log.find("\n!")
            raise SystemExit("pdflatex lỗi (xem report/latex/report.log):" + (log[err:err + 600] if err >= 0 else log[-1500:]))
        if not re.search(r"Rerun to get|Rerun LaTeX|Table widths have changed", log):
            break
    flat = log.replace("\n", "")        # log bị cắt dòng ở cột 79
    over = sorted(((float(pt), where) for pt, where in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\) (in \w+ at lines \d+--\d+|detected at line \d+)", flat)), reverse=True)
    if over:
        print(f"tràn lề (Overfull hbox): {len(over)} chỗ, lớn nhất {over[0][0]:.1f}pt")
    if over and over[0][0] > 10:
        warn("tràn lề hơn 10pt (số dòng tính trong main.tex): " + "; ".join(f"{pt:.0f}pt {w}" for pt, w in over[:12] if pt > 10))
    for pat, what in [(r"Missing character[^\n]*", "thiếu ký tự trong font"), (r"LaTeX Warning: (?:Reference|Citation)[^\n]*", "tham chiếu chưa xác định")]:
        found = sorted(set(re.findall(pat, log)))
        if found:
            warn(f"{what}: " + "; ".join(found[:8]))
    return int(re.search(r"\((\d+) pages?", flat).group(1))


def main():
    sys.stdout.reconfigure(errors="replace")       # console không phải UTF-8 vẫn in được cảnh báo
    md, n_tab, n_fig = prepare((ROOT / "report" / "report.md").read_text(encoding="utf-8"))
    r = subprocess.run([tool("pandoc"), "-f", FORMAT, "-t", "latex", "--wrap=none", "--columns=1", "--shift-heading-level-by=-1",
                        "--syntax-highlighting=none"], input=md.encode("utf-8"), capture_output=True)
    if r.returncode != 0:
        raise SystemExit("pandoc lỗi:\n" + r.stderr.decode("utf-8", errors="replace"))
    tex = postprocess(r.stdout.decode("utf-8").replace("\r\n", "\n"))
    check(tex, n_tab, n_fig)
    (LATEX / "main.tex").write_text("% File tự sinh bởi python -m src.reporting.build_latex từ report/report.md. Không sửa tay.\n" + tex, encoding="utf-8", newline="")
    pages = build()
    shutil.copyfile(LATEX / "report.pdf", ROOT / "report" / "report.pdf")
    print(f"đã ghi report/latex/main.tex ({n_tab} bảng, {n_fig} hình) và report/report.pdf ({pages} trang)")


if __name__ == "__main__":
    main()
