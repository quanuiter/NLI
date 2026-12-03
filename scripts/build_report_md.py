"""Ghép báo cáo Markdown: bản xuất text của Google Docs BaoCao_NLI (mục 1–3, 5) + docs/bao_cao_muc4.md.

Chạy: python scripts/build_report_md.py <baocao_docs.md> docs/bao_cao_muc4.md docs/BaoCao_NLI.md
Sau đó: python scripts/verify_report.py docs/BaoCao_NLI.md; python scripts/report_pdf.py
"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from report_polish import polish, APPENDIX, REF24
src, m4, out = sys.argv[1], sys.argv[2], sys.argv[3]
lines = open(src, encoding='utf-8').read().split('\n')

def fix_tables(ls):
    res, i = [], 0
    while i < len(ls):
        l = ls[i]
        if l.startswith('|') and i + 2 < len(ls) and re.fullmatch(r'\|(\s*\|)+', l.strip()) and re.fullmatch(r'\|(\s*:?-+:?\s*\|)+', ls[i+1].strip()):
            hdr = ls[i+2]; ncol = hdr.count('|') - 1
            hdr = re.sub(r'\*\*(.*?)\*\*', r'\1', hdr)
            res += [hdr, '|' + '---|' * ncol]; i += 3
            continue
        res.append(l); i += 1
    return res

body = lines[4:]                      # bỏ khối bìa xuất từ Docs, viết lại ở dưới
body = [l for l in body if not l.startswith('*(Điền ở W5-04')]
body = fix_tables(body)
spaced = []
for l in body:
    if spaced and l.strip() and spaced[-1].strip():
        prev_tbl, cur_tbl = spaced[-1].startswith('|'), l.startswith('|')
        if not (prev_tbl and cur_tbl):
            spaced.append('')
    spaced.append(l)
body = spaced
txt = '\n'.join(body)
txt = re.sub(r'^(#+) (\d+)\\\. ', r'\1 \2. ', txt, flags=re.M)
txt = txt.replace('\\[', '[').replace('\\]', ']').replace('\\*', '*').replace('\\<', '<').replace('\\_', '_').replace('\\#', '#').replace('"<s\\> premise </s\\></s\\> hypothesis </s\\>"', '`<s> premise </s></s> hypothesis </s>`').replace('token <s\\>', 'token `<s>`').replace('\\~', '~')
txt = re.sub(r'^\\([-+])', r'\1', txt, flags=re.M).replace('| \\+', '| +')
imgs = iter([('Phân bố độ dài hypothesis', '../results/figures/eda_do_dai.png'),
             ('Độ trùng lặp từ theo nhãn', '../results/figures/eda_jaccard.png'),
             ('Tỉ lệ hypothesis có từ phủ định', '../results/figures/eda_phu_dinh.png')])
txt = re.sub(r'^\[image\]\s*$', lambda m: '![%s](%s)' % next(imgs), txt, flags=re.M)
# bảng phân công: thêm dòng thí nghiệm bổ sung
txt = txt.replace('| Phân tích lỗi | So sánh M1-h với M1, phân tích mô hình cổ điển | Phân tích lỗi PhoBERT, XLM-R |',
  '| Thí nghiệm bổ sung | Chạy khử mẹo PhoBERT S1 và PhoBERT S1 thêm seed (W7-01) | Code khử mẹo; chạy thêm seed M2, M3, XLM-R (W7-02); khử mẹo kết hợp S3 (W7-04); kiểm định bootstrap, McNemar (W7-05) |\n| Phân tích lỗi | So sánh M1-h với M1, phân tích mô hình cổ điển | Phân tích lỗi PhoBERT, XLM-R |')
txt = polish(txt)
# mục 4 từ bản nháp
s4 = open(m4, encoding='utf-8').read()
s4 = s4[s4.index('## 4. Cài đặt và đánh giá'):].rstrip()
assert 'scripts/' not in s4 and 'src/' not in s4
s4 = s4.replace('| Không cần GPU (M1 dùng scikit-learn 1.9) |', '| Không cần GPU |').replace('Mô hình nhỏ, không cần GPU (M1 dùng scikit-learn 1.9)', 'Mô hình nhỏ, không cần GPU')
n = iter(range(1, 20)); s4 = re.sub(r'\*\*Bảng 4\.x', lambda m: '**Bảng 4.%d' % next(n), s4)
s4 = re.sub(r'\*\*Hình 4\.x', '**Hình 4.1', s4)
s4 = s4.replace('(`results/figures/so_sanh_mo_hinh.png`,\nvẽ bằng `scripts/plot_results.py`).', '(vẽ bằng `scripts/plot_results.py`).\n\n![So sánh accuracy các mô hình](../results/figures/so_sanh_mo_hinh.png)')
assert txt.count('## 4. Cài đặt và đánh giá\n\n## 5.') == 1
txt = txt.replace('## 4. Cài đặt và đánh giá\n\n## 5.', s4 + '\n\n## 5.')
# mục lục
heads = re.findall(r'^(##|###) (.+?)\s*$', txt, flags=re.M)
def anchor(h):
    a = h.strip().lower(); a = re.sub(r'[^\w\s-]', '', a); return re.sub(r'\s+', '-', a)
toc = ['## Mục lục', '']
for lv, h in heads:
    if h.startswith('Mục lục'): continue
    toc.append(('' if lv == '##' else '  ') + '- [%s](#%s)' % (h.strip(), anchor(h)))
cover = '''<div align="center">

**ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH**<br>
**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**

# SUY LUẬN NGÔN NGỮ TỰ NHIÊN TIẾNG VIỆT TRÊN XNLI-vi VÀ ViANLI

**Đồ án môn học Xử lý ngôn ngữ tự nhiên – CS221**

Giảng viên hướng dẫn: TS. Nguyễn Trọng Chỉnh

Nhóm sinh viên thực hiện:<br>
Ngô Nhật Quân – 23521258<br>
Trương Thanh Quang – 23521295

TP. Hồ Chí Minh, năm 2026

</div>

---
'''
note = ''
_unused = '> Bản Markdown của báo cáo, ghép từ bản Google Docs BaoCao_NLI (mục 1–3, 5, Kết luận, Tài liệu tham khảo) và bản nháp mục 4 (`docs/bao_cao_muc4.md`). Mọi số liệu truy về `results/`; đối chiếu bằng `python scripts/verify_report.py docs/BaoCao_NLI.md`.\n'
txt = txt.strip() + '\n\n' + REF24 + '\n\n' + APPENDIX
heads.append(('##', 'Phụ lục A. Tổ chức mã nguồn và tái lập kết quả'))
toc.append('- [Phụ lục A. Tổ chức mã nguồn và tái lập kết quả](#%s)' % anchor('Phụ lục A. Tổ chức mã nguồn và tái lập kết quả'))
open(out, 'w', encoding='utf-8').write(cover + '\n' + '\n'.join(toc) + '\n\n---\n\n' + txt)
print('ok', len(heads))
