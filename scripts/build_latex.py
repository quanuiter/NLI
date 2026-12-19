"""Chuyển docs/BaoCao_NLI.md thành dự án LaTeX cho Overleaf (pdfLaTeX, vntex).

Chạy: python scripts/build_latex.py [docs/BaoCao_NLI.md] [docs/latex]
Kết quả: docs/latex/main.tex, docs/latex/noidung.tex, docs/latex/figures/*.png
Số liệu giữ nguyên từ bản Markdown (đã đối chiếu bằng verify_report.py).
"""

import re
import shutil
import sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/BaoCao_NLI.md")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "docs/latex")

RAW = []  # đoạn LaTeX dựng sẵn, chèn lại sau khi thoát ký tự đặc biệt


def raw(tex):
    RAW.append(tex)
    return f"@@RAW{len(RAW) - 1}@@"


def eq(body):
    return raw("\\begin{equation}" + body + "\\end{equation}")


def m(body):
    return raw("$" + body + "$")


U, V, X = r"\mathbf{u}", r"\mathbf{v}", r"\mathbf{x}"
PAIR = rf"[{U};{V};|{U}-{V}|;{U}\odot {V}]"

# Công thức: (chuỗi gốc trong Markdown, LaTeX thay thế)
MATH = [
    # 3.1
    ("của từ t trong văn bản d là: tfidf(t, d) = tf(t, d) · log(N / df(t)), với tf(t, d) là số lần t xuất hiện trong d, N là tổng số văn bản và df(t) là số văn bản chứa t.",
     "của từ " + m("t") + " trong văn bản " + m("d") + " là"
     + eq(r"\mathrm{tfidf}(t,d)=\mathrm{tf}(t,d)\cdot\log\frac{N}{\mathrm{df}(t)},")
     + "với " + m(r"\mathrm{tf}(t,d)") + " là số lần " + m("t") + " xuất hiện trong " + m("d") + ", " + m("N")
     + " là tổng số văn bản và " + m(r"\mathrm{df}(t)") + " là số văn bản chứa " + m("t") + "."),
    ("chọn nhãn y có", "chọn nhãn " + m("y") + " có"),
    ("khi biết nhãn: P(y | x) ∝ P(y) · Π_i P(x_i | y).", "khi biết nhãn:" + eq(r"P(y\mid \mathbf{x})\propto P(y)\prod_i P(x_i\mid y).")),
    ("cho mỗi nhãn k bằng một tổ hợp tuyến tính của đặc trưng: z_k = w_k · x + b_k, rồi đổi các điểm này thành xác suất bằng hàm softmax: p_k = exp(z_k) / Σ_j exp(z_j) [21] .",
     "cho mỗi nhãn " + m("k") + " bằng một tổ hợp tuyến tính của đặc trưng, " + m(r"z_k=\mathbf{w}_k\cdot\mathbf{x}+b_k")
     + ", rồi đổi các điểm này thành xác suất bằng hàm softmax [21]:" + eq(r"p_k=\frac{\exp(z_k)}{\sum_j \exp(z_j)}.")),
    ("trên N mẫu: L = −(1/N) · Σ_i log p_{y_i}, với y_i là nhãn đúng",
     "trên " + m("N") + " mẫu:" + eq(r"\mathcal{L}=-\frac{1}{N}\sum_{i=1}^{N}\log p_{y_i},") + "với " + m("y_i") + " là nhãn đúng"),
    ("điều khiển bởi siêu tham số C.", "điều khiển bởi siêu tham số " + m("C") + "."),
    # 3.2 M2, M3
    ("một vector, u cho premise và v cho hypothesis, rồi ghép thành vector đặc trưng của cặp câu: x = [u ; v ; |u − v| ; u ⊙ v], trong đó dấu \";\" là phép ghép vector, |u − v| là trị tuyệt đối hiệu từng thành phần và ⊙ là phép nhân từng thành phần. Thành phần |u − v| có",
     "một vector, " + m(U) + " cho premise và " + m(V) + " cho hypothesis, rồi ghép thành vector đặc trưng của cặp câu:"
     + eq(rf"{X}={PAIR},") + "trong đó dấu ``;'' là phép ghép vector, " + m(rf"|{U}-{V}|")
     + " là trị tuyệt đối hiệu từng thành phần và " + m(r"\odot") + " là phép nhân từng thành phần. Thành phần " + m(rf"|{U}-{V}|") + " có"),
    ("còn u ⊙ v lớn", "còn " + m(rf"{U}\odot {V}") + " lớn"),
    ("Vector x đi qua", "Vector " + m(X) + " đi qua"),
    ("h = ReLU(W1 · x + b1)", m(rf"\mathbf{{h}}=\mathrm{{ReLU}}(W_1{X}+\mathbf{{b}}_1)")),
    ("gồm n âm tiết w_1, …, w_n là trung bình vector embedding của các âm tiết: u = (1/n) · Σ_i e(w_i).",
     "gồm " + m("n") + " âm tiết " + m(r"w_1,\dots,w_n") + " là trung bình vector embedding của các âm tiết:"
     + eq(rf"{U}=\frac{{1}}{{n}}\sum_{{i=1}}^{{n}} e(w_i).")),
    ("cos(u, v) = (u · v) / (‖u‖ · ‖v‖), tổng cộng 4 × 300 + 1 = 1.201 chiều",
     eq(rf"\cos({U},{V})=\frac{{{U}\cdot {V}}}{{\lVert {U}\rVert\,\lVert {V}\rVert}},") + "tổng cộng " + m(r"4\times 300+1=1.201") + " chiều"),
    ("u là trung bình của 10 vector", m(U) + " là trung bình của 10 vector"),
    ("và v là trung bình của 11 vector", "và " + m(V) + " là trung bình của 11 vector"),
    ("(cos(u, v) = 0,80)", "(" + m(rf"\cos({U},{V})=0{{,}}80") + ")"),
    ("với vector đầu vào x_t và trạng thái ẩn trước đó h_{t−1}, LSTM tính ba cổng: cổng quên f_t = σ(W_f · [h_{t−1} ; x_t] + b_f) quyết định giữ lại bao nhiêu phần bộ nhớ cũ; cổng vào i_t = σ(W_i · [h_{t−1} ; x_t] + b_i) quyết định ghi thêm bao nhiêu thông tin mới; cổng ra o_t = σ(W_o · [h_{t−1} ; x_t] + b_o) quyết định đưa ra bao nhiêu phần bộ nhớ. Bộ nhớ và trạng thái ẩn được cập nhật theo: c_t = f_t ⊙ c_{t−1} + i_t ⊙ tanh(W_c · [h_{t−1} ; x_t] + b_c) và h_t = o_t ⊙ tanh(c_t), với σ là hàm sigmoid.",
     "với vector đầu vào " + m(r"\mathbf{x}_t") + " và trạng thái ẩn trước đó " + m(r"\mathbf{h}_{t-1}")
     + ", LSTM tính ba cổng: cổng quên " + m(r"\mathbf{f}_t") + " quyết định giữ lại bao nhiêu phần bộ nhớ cũ, cổng vào "
     + m(r"\mathbf{i}_t") + " quyết định ghi thêm bao nhiêu thông tin mới, cổng ra " + m(r"\mathbf{o}_t")
     + " quyết định đưa ra bao nhiêu phần bộ nhớ; sau đó bộ nhớ " + m(r"\mathbf{c}_t") + " và trạng thái ẩn " + m(r"\mathbf{h}_t") + " được cập nhật:"
     + raw(r"\begin{equation}\begin{aligned}"
           r"\mathbf{f}_t&=\sigma(W_f[\mathbf{h}_{t-1};\mathbf{x}_t]+\mathbf{b}_f), &"
           r"\mathbf{i}_t&=\sigma(W_i[\mathbf{h}_{t-1};\mathbf{x}_t]+\mathbf{b}_i),\\"
           r"\mathbf{o}_t&=\sigma(W_o[\mathbf{h}_{t-1};\mathbf{x}_t]+\mathbf{b}_o), &"
           r"\mathbf{h}_t&=\mathbf{o}_t\odot\tanh(\mathbf{c}_t),\\"
           r"\mathbf{c}_t&=\mathbf{f}_t\odot\mathbf{c}_{t-1}+\mathbf{i}_t\odot\tanh(W_c[\mathbf{h}_{t-1};\mathbf{x}_t]+\mathbf{b}_c), &&"
           r"\end{aligned}\end{equation}")
     + "với " + m(r"\sigma") + " là hàm sigmoid."),
    ("Tại vị trí t, với", "Tại vị trí " + m("t") + ", với"),
    ("u_j = max_t h_{t,j}", m(r"u_j=\max_t h_{t,j}")),
    ("rồi ghép thành [u ; v ; |u − v| ; u ⊙ v] và đưa vào FFNN", "rồi ghép thành " + m(PAIR) + " và đưa vào FFNN"),
    # 3.2 Transformer
    ("mọi token khác trong chuỗi: Attention(Q, K, V) = softmax(Q · Kᵀ / √d_k) · V, trong đó Q, K, V là ba phép chiếu tuyến tính của các vector token, tích Q · Kᵀ đo mức liên quan giữa từng cặp token, và phép chia cho √d_k giữ",
     "mọi token khác trong chuỗi:" + eq(r"\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d_k}}\right)V,")
     + "trong đó " + m("Q, K, V") + " là ba phép chiếu tuyến tính của các vector token, tích " + m(r"QK^{\top}")
     + " đo mức liên quan giữa từng cặp token, và phép chia cho " + m(r"\sqrt{d_k}") + " giữ"),
    # 3.4
    ("tỉ lệ mẫu được dự đoán đúng: accuracy = số mẫu đúng / tổng số mẫu.",
     "tỉ lệ mẫu được dự đoán đúng:" + eq(r"\mathrm{accuracy}=\frac{\text{số mẫu đúng}}{\text{tổng số mẫu}}.")),
    ("Với mỗi nhãn k, gọi TP_k là số mẫu thuộc nhãn k được đoán đúng là k, FP_k là số mẫu không thuộc k nhưng bị đoán là k, và FN_k là số mẫu thuộc k nhưng bị đoán thành nhãn khác. Khi đó: precision_k = TP_k / (TP_k + FP_k) cho biết trong các mẫu mô hình đoán là k, bao nhiêu phần trăm đúng; recall_k = TP_k / (TP_k + FN_k) cho biết trong các mẫu thật sự thuộc k, mô hình tìm ra được bao nhiêu phần trăm; và F1_k = 2 · precision_k · recall_k / (precision_k + recall_k) là trung bình điều hòa của hai đại lượng trên.",
     "Với mỗi nhãn " + m("k") + ", gọi " + m(r"\mathrm{TP}_k") + " là số mẫu thuộc nhãn " + m("k") + " được đoán đúng là " + m("k")
     + ", " + m(r"\mathrm{FP}_k") + " là số mẫu không thuộc " + m("k") + " nhưng bị đoán là " + m("k") + ", và " + m(r"\mathrm{FN}_k")
     + " là số mẫu thuộc " + m("k") + " nhưng bị đoán thành nhãn khác. Khi đó"
     + raw(r"\begin{equation}\mathrm{P}_k=\frac{\mathrm{TP}_k}{\mathrm{TP}_k+\mathrm{FP}_k},\qquad"
           r"\mathrm{R}_k=\frac{\mathrm{TP}_k}{\mathrm{TP}_k+\mathrm{FN}_k},\qquad"
           r"\mathrm{F1}_k=\frac{2\,\mathrm{P}_k\,\mathrm{R}_k}{\mathrm{P}_k+\mathrm{R}_k}.\end{equation}")
     + "Precision " + m(r"\mathrm{P}_k") + " cho biết trong các mẫu mô hình đoán là " + m("k")
     + ", bao nhiêu phần trăm đúng; recall " + m(r"\mathrm{R}_k") + " cho biết trong các mẫu thật sự thuộc " + m("k")
     + ", mô hình tìm ra được bao nhiêu phần trăm; " + m(r"\mathrm{F1}_k") + " là trung bình điều hòa của hai đại lượng trên."),
    ("trung bình cộng F1 của ba nhãn: macro F1 = (F1_entailment + F1_neutral + F1_contradiction) / 3.",
     "trung bình cộng F1 của ba nhãn:"
     + eq(r"\text{macro F1}=\tfrac{1}{3}\left(\mathrm{F1}_{\text{entailment}}+\mathrm{F1}_{\text{neutral}}+\mathrm{F1}_{\text{contradiction}}\right).")),
    ("Ma trận nhầm lẫn (confusion matrix) là bảng 3 × 3", "Ma trận nhầm lẫn (confusion matrix) là bảng " + m(r"3\times 3")),
    # Lũy thừa
    ("3·10⁻⁴", m(r"3\cdot 10^{-4}")), ("2·10⁻⁵", m(r"2\cdot 10^{-5}")),
    ("10⁻⁵", m(r"10^{-5}")), ("10⁻³", m(r"10^{-3}")),
    ("1990 − 1984 = 6", m("1990-1984=6")), ("100% − 37% = 63%", m(r"100\%-37\%=63\%")),
    ("*SEM", raw("*SEM")),
    ('ký tự HTML như `&quot;` thành', raw(r"ký tự HTML như \texttt{\&quot;} thành")),
    ('có dạng "từ ."', raw(r"có dạng ``\texttt{từ .}''")),
    ("[u, v, |u − v|, u * v]", m(r"[\mathbf{u},\mathbf{v},|\mathbf{u}-\mathbf{v}|,\mathbf{u}*\mathbf{v}]")),
]

UNICODE_TEX = r"""
\newunicodechar{±}{\ensuremath{\pm}}
\newunicodechar{·}{\ensuremath{\cdot}}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{≈}{\ensuremath{\approx}}
\newunicodechar{∈}{\ensuremath{\in}}
\newunicodechar{√}{\ensuremath{\surd}}
\newunicodechar{∝}{\ensuremath{\propto}}
\newunicodechar{⊙}{\ensuremath{\odot}}
\newunicodechar{‖}{\ensuremath{\Vert}}
\newunicodechar{Π}{\ensuremath{\Pi}}
\newunicodechar{Σ}{\ensuremath{\Sigma}}
\newunicodechar{κ}{\ensuremath{\kappa}}
\newunicodechar{σ}{\ensuremath{\sigma}}
\newunicodechar{ᵀ}{\ensuremath{^{\top}}}
\newunicodechar{³}{\textsuperscript{3}}
\newunicodechar{⁴}{\textsuperscript{4}}
\newunicodechar{⁵}{\textsuperscript{5}}
\newunicodechar{⁻}{\textsuperscript{\textendash}}
\newunicodechar{✓}{\ensuremath{\checkmark}}
\newunicodechar{†}{\textsuperscript{\dag}}
\newunicodechar{…}{\ldots}
\newunicodechar{Ł}{\L}
"""

ESC = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
       "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def esc(s):
    return "".join(ESC.get(c, c) for c in s)


LABELS = {"tab": set(), "fig": set(), "sec": set()}


def inline(s, cell=False):
    s = s.strip()
    keep = []

    def hold(tex):
        keep.append(tex)
        return f"@@K{len(keep) - 1}@@"

    s = re.sub(r"`([^`]+)`", lambda mo: hold(r"\texttt{" + re.sub(r"([/_\-])", r"\1\\allowbreak{}", esc(mo.group(1))) + "}"), s)
    s = re.sub(r"\[(https?://[^\]]+)\]\((https?://[^)]+)\)", lambda mo: hold(r"\url{" + mo.group(2) + "}"), s)
    s = re.sub(r"(?<![({])(https?://[^\s)]+[^\s).,])", lambda mo: hold(r"\url{" + mo.group(1) + "}"), s)
    s = re.sub(r"\[(\d+)\]", lambda mo: hold(r"\cite{r" + mo.group(1) + "}"), s)
    s = s.replace("<br>", "@@BR@@")
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])", r"\\emph{\1}", s)
    s = s.replace("*", r"\textsuperscript{*}")
    s = re.sub(r'"([^"]+)"', r"``\1''", s)
    s = s.replace(" ± ", "~±~")
    s = s.replace("@@BR@@", r"\newline " if cell else r"\\ ")

    def ref(kind, word):
        def f(mo):
            key = mo.group(2)
            return f"{mo.group(1)}~\\ref{{{kind}:{key}}}" if key in LABELS[kind] else mo.group(0)
        return f

    s = re.sub(r"(Bảng) ([0-9A-B]\.\d+)(?!\d)", ref("tab", "Bảng"), s)
    s = re.sub(r"(Hình) (\d\.\d+)(?!\d)", ref("fig", "Hình"), s)
    s = re.sub(r"([Mm]ục) (\d(?:\.\d)?)(?![\d.,]\d)", ref("sec", "mục"), s)
    for _ in range(3):
        s = re.sub(r"@@K(\d+)@@", lambda mo: keep[int(mo.group(1))], s)
    return s


def unraw(s):
    for _ in range(3):
        s = re.sub(r"@@RAW(\d+)@@", lambda mo: RAW[int(mo.group(1))], s)
    return s


CAP_TAB = re.compile(r"^\*{0,2}Bảng ([0-9A-B]\.\d+)\.\*{0,2}\s*(.*)$")
CAP_FIG = re.compile(r"^\*{0,2}Hình (\d\.\d+)\.\*{0,2}\s*(.*)$")


def split_caption(text):
    """'*Tiêu đề.* Ghi chú' → (tiêu đề ngắn, toàn bộ)."""
    text = text.strip()
    mo = re.match(r"^\*(.+?)\*\s*(.*)$", text)
    if mo:
        short = mo.group(1).strip().rstrip(".")
        rest = mo.group(2).strip()
        return short, (short + ". " + rest) if rest else short
    return text.rstrip("."), text.rstrip(".")


def cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def parse_two_tier_header(head):
    """Nhận diện bảng kết quả có cặp cột '<Tập> (Acc)' và '<Tập> (Macro F1)' để dựng header 2 tầng."""
    if len(head) < 5 or (len(head) - 1) % 2 != 0:
        return None
    groups = []
    for idx in range(1, len(head), 2):
        m1 = re.fullmatch(r"(.+?)\s*\((Acc)\)", head[idx])
        m2 = re.fullmatch(r"(.+?)\s*\((Macro F1)\)", head[idx + 1])
        if not (m1 and m2 and m1.group(1).strip() == m2.group(1).strip()):
            return None
        groups.append((m1.group(1).strip(), idx + 1, idx + 2))
    return groups


def table(lines, num, caption):
    head = cells(lines[0])
    rows = [cells(l) for l in lines[2:]]
    n = len(head)
    rows = [(r + [""] * n)[:n] for r in rows]
    two_tier = parse_two_tier_header(head)
    plain = lambda c: re.sub(r"[*`]", "", c)
    width = [max(len(plain(r[j])) for r in [head] + rows) for j in range(n)]
    land = num in ("4.4", "5.1")  # bảng rộng: đặt ngang trang
    wide = False
    size = r"\footnotesize" if land else r"\scriptsize" if n >= 9 else r"\footnotesize" if n >= 6 else r"\small"
    cap = 150 if land else 115 if size == r"\scriptsize" else 100 if size == r"\footnotesize" else 88  # số ký tự vừa một dòng (ước lượng)
    isx = [width[j] > (20 if n >= 5 else 28) or (wide and j > 0) or width[j] == max(width) for j in range(n)]
    # Đổi dần cột rộng nhất sang X cho tới khi phần cột cố định vừa trang
    while sum(width[j] + 2 for j in range(n) if not isx[j]) + 14 * sum(isx) > cap and not all(isx):
        j = max((j for j in range(n) if not isx[j]), key=lambda j: width[j])
        isx[j] = True
    avg = [(sum(len(plain(r[j])) for r in rows) / max(1, len(rows)) + 4) ** 0.5 for j in range(n)]
    xs = [j for j in range(n) if isx[j]]
    wts = {j: min(2.2, max(0.75, avg[j] / (sum(avg[k] for k in xs) / len(xs)))) for j in xs}
    tot = sum(wts.values())
    wts = {j: w * len(xs) / tot for j, w in wts.items()}
    spec = [rf">{{\raggedright\arraybackslash\hsize={wts[j]:.2f}\hsize}}X" if isx[j] else "l" for j in range(n)]
    if two_tier:
        col0 = r">{\raggedright\arraybackslash}p{5.2cm}" if land else r">{\raggedright\arraybackslash}p{5.0cm}"
        spec = [col0] + [r">{\centering\arraybackslash}X"] * (n - 1)
    elif land:
        spec = ["l"] + [r">{\centering\arraybackslash}X"] * (n - 1)
    elif num == "3.6":
        spec = [r">{\raggedright\arraybackslash}X"] + ["c"] * (n - 1)
    short, full = split_caption(caption) if caption else (None, None)
    out = ([r"\begin{landscape}"] if land else []) + ["\\begingroup" + size + r"\setstretch{1.05}\setlength{\tabcolsep}{" + ("3pt" if wide else "4pt") + "}",
           r"\begin{xltabular}{\linewidth}{" + "".join(spec) + "}"]
    if caption:
        out.append(f"\\caption[{inline(short)}]{{{inline(full)}}}\\label{{tab:{num}}}\\\\")
    if two_tier:
        top_hdr = (
            r"\multirow{2}{*}{\textbf{" + inline(head[0], True) + "}} & "
            + " & ".join(r"\multicolumn{2}{c}{\textbf{" + inline(g, True) + "}}" for g, _, _ in two_tier)
            + r" \\"
        )
        cmids = "".join(f"\\cmidrule(lr){{{a}-{b}}}" for _, a, b in two_tier)
        sub_hdr = " & " + " & ".join(r"\textbf{Acc} & \textbf{Macro F1}" for _ in two_tier) + r" \\"
        hdr_block = [r"\toprule", top_hdr, cmids, sub_hdr, r"\midrule"]
    else:
        hdr = " & ".join(r"\textbf{" + inline(c, True) + "}" if c else "" for c in head) + r" \\"
        hdr_block = [r"\toprule", hdr, r"\midrule"]
    out += hdr_block + [r"\endfirsthead",
            r"\multicolumn{" + str(n) + r"}{l}{\textit{(tiếp theo trang trước)}}\\"] + hdr_block + [r"\endhead",
            r"\midrule\multicolumn{" + str(n) + r"}{r}{\textit{(còn tiếp)}}\\", r"\endfoot", r"\bottomrule", r"\endlastfoot"]
    for r in rows:
        out.append(" & ".join(inline(c, True).replace(r"\_", r"\_\allowbreak{}") for c in r) + r" \\")
    out += [r"\end{xltabular}", r"\endgroup"] + ([r"\end{landscape}"] if land else []) + [""]
    return "\n".join(out)


def main():
    md = SRC.read_text(encoding="utf-8")
    for old, new in MATH:
        assert md.count(old) >= 1, f"không tìm thấy: {old[:60]}"
        md = md.replace(old, new)
    lines = md.split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("## Bảng phân công"))
    lines = [l.rstrip() for l in lines[start:] if l.strip() != "---"]

    # Gom khối: đoạn văn cách nhau bởi dòng trống; bảng là dãy dòng bắt đầu bằng "|"
    blocks, cur = [], []
    for l in lines:
        if not l.strip():
            if cur:
                blocks.append(cur)
            cur = []
        elif cur and (l.startswith("|") != cur[-1].startswith("|")):
            blocks.append(cur)
            cur = [l]
        else:
            cur.append(l)
    if cur:
        blocks.append(cur)

    # Thu thập nhãn trước để tham chiếu chéo
    for b in blocks:
        for l in b:
            if (mo := CAP_TAB.match(l)):
                LABELS["tab"].add(mo.group(1))
            if (mo := CAP_FIG.match(l)):
                LABELS["fig"].add(mo.group(1))
            if (mo := re.match(r"^#{2,3} (\d(?:\.\d)?)\. ", l)):
                LABELS["sec"].add(mo.group(1))

    out, sec, i = [], "", 0
    pending_cap = None
    expected = {"tab": {}, "fig": {}}
    in_refs = False
    LEAD = {"1.3", "1.4", "2.2", "3.1", "3.4", "5.5"}
    while i < len(blocks):
        b = blocks[i]
        first = b[0]
        text = " ".join(b)
        i += 1
        if first.startswith("#### "):
            out.append(f"\\subsubsection{{{inline(first[5:].strip())}}}\n")
            continue
        if first.startswith("## ") or first.startswith("### "):
            title = first.lstrip("#").strip()
            in_refs = False
            if (mo := re.match(r"^(\d)\. (.+)$", title)):
                sec = mo.group(1)
                out.append(f"\\clearpage\n\\section{{{inline(mo.group(2))}}}\\label{{sec:{sec}}}\n")
            elif (mo := re.match(r"^(\d\.\d)\. (.+)$", title)):
                sec = mo.group(1)
                out.append(f"\\subsection{{{inline(mo.group(2))}}}\\label{{sec:{sec}}}\n")
            elif title.startswith("Tài liệu tham khảo"):
                in_refs = True
                out.append("\\clearpage\n\\begin{thebibliography}{99}\n\\addcontentsline{toc}{section}{Tài liệu tham khảo}\n\\markboth{Tài liệu tham khảo}{}\n")
            elif (mo := re.match(r"^Phụ lục ([A-Z])\. (.+)$", title)):
                letter = mo.group(1)
                prefix = "\\clearpage\n\\appendix\n" if letter == "A" else "\\clearpage\n"
                out.append(f"{prefix}\\section{{{inline(mo.group(2))}}}\\label{{sec:{letter}}}\n")
            else:
                sec = title
                out.append(("\\clearpage\n" if title == "Kết luận" else "") + f"\\section*{{{inline(title)}}}\\addcontentsline{{toc}}{{section}}{{{inline(title)}}}\\markboth{{{inline(title)}}}{{}}\n")
            continue
        if in_refs:
            for l in b:
                mo = re.match(r"^\[(\d+)\]\s*(.+)$", l)
                out.append(f"\\bibitem{{r{mo.group(1)}}} {inline(mo.group(2))}\n")
            if i >= len(blocks) or blocks[i][0].startswith("## "):
                out.append("\\end{thebibliography}\n")
                in_refs = False
            continue
        if first.startswith("|"):
            num, cap = pending_cap if pending_cap else (None, None)
            pending_cap = None
            out.append(table(b, num, cap))
            continue
        if len(b) == 1 and (mo := CAP_TAB.match(first)) and i < len(blocks) and blocks[i][0].startswith("|"):
            pending_cap = (mo.group(1), mo.group(2))
            expected["tab"][mo.group(1)] = len(expected["tab"])
            continue
        if first.startswith("!["):
            mo = re.match(r"^!\[[^\]]*\]\(([^)]+)\)", first)
            img = Path(mo.group(1)).name
            cap_line = b[1] if len(b) > 1 else blocks[i][0]
            if len(b) == 1:
                i += 1
            cm = CAP_FIG.match(cap_line)
            short, full = split_caption(cm.group(2))
            out.append("\\begin{figure}[htbp]\n\\centering\n"
                       f"\\includegraphics[width=0.88\\linewidth]{{figures/{img}}}\n"
                       f"\\caption[{inline(short)}]{{{inline(full)}}}\\label{{fig:{cm.group(1)}}}\n\\end{{figure}}\n")
            continue
        if all(l.startswith("- ") for l in b):
            out.append("\\begin{itemize}\n" + "\n".join("\\item " + inline(l[2:]) for l in b) + "\n\\end{itemize}\n")
            continue
        if all(re.match(r"^\d+\.\s+", l) for l in b):
            items = [re.sub(r"^\d+\.\s+", "", l) for l in b]
            out.append("\\begin{enumerate}\n" + "\n".join("\\item " + inline(it) for it in items) + "\n\\end{enumerate}\n")
            continue
        if re.fullmatch(r"@@RAW\d+@@", text.strip()):
            out.append(text.strip() + "\n")
            continue
        # Mục 3.2: tiêu đề con cho từng mô hình
        if sec == "3.2":
            if len(b) == 1 and len(first) <= 40 and not first.endswith("."):
                if first.strip() == "Bảng tóm tắt":
                    out.append("\\subsubsection{Tóm tắt các mô hình nơron}\n")
                continue
            mo = re.match(r"^((?:M\d(?:-h)?|Phần chung của M\d và M\d)\b[^.]*?)\.\s+(.*)$", text)
            if mo and (re.match(r"^M\d(?:-h)? – ", text) or text.startswith("Phần chung")):
                out.append(f"\\subsubsection{{{inline(mo.group(1))}}}\n{inline(mo.group(2))}\n")
                continue
        mo = re.match(r"^(CH\d): (.+?\?) (.*)$", text)
        if mo:
            out.append(f"\\textbf{{{mo.group(1)}.}} \\emph{{{inline(mo.group(2))}}} {inline(mo.group(3))}\n")
            continue
        if sec in LEAD:
            mo = re.match(r"^([^.:?!]{3,80}?)\. (?=[A-ZĐÀ-Ỹ])(.*)$", text)
            if mo and len(mo.group(1).split()) <= 12 and len(text) > 200 and "," not in mo.group(1) or \
                    (mo and mo.group(1).startswith(("Logistic Regression,", "Precision, recall"))):
                out.append(f"\\paragraph{{{inline(mo.group(1))}.}} {inline(mo.group(2))}\n")
                continue
        note = text.startswith("* ")
        body = inline(text)
        if note and out and out[-1].rstrip().endswith(r"\end{landscape}"):
            out[-1] = out[-1].rstrip()[:-len(r"\end{landscape}")] + "{\\footnotesize " + body + "\\par}\n\\end{landscape}\n"
            continue
        out.append(("{\\footnotesize " + body + "\\par}" if note else body) + "\n")

    tex = unraw("\n".join(out))
    tex = tex.replace("\\\\ \n", "\\\\\n")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "noidung.tex").write_text(tex, encoding="utf-8")
    fig = OUT / "figures"
    fig.mkdir(exist_ok=True)
    for p in re.findall(r"figures/([\w.]+\.png)", tex):
        shutil.copy(Path("results/figures") / p, fig / p)
    (OUT / "unicode.tex").write_text(UNICODE_TEX.lstrip(), encoding="utf-8")
    # Kiểm tra thứ tự đánh số bảng khớp với bộ đếm của LaTeX (theo mục)
    last = {}
    for key in expected["tab"]:
        s, k = key.split(".")
        assert int(k) == last.get(s, 0) + 1, f"Bảng {key} không liên tiếp"
        last[s] = int(k)
    print(f"Đã ghi {OUT}/noidung.tex: {len(expected['tab'])} bảng, {tex.count('begin{figure}')} hình, "
          f"{tex.count('begin{equation}')} phương trình")


if __name__ == "__main__":
    main()
