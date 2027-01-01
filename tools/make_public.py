"""Copy an exported plan viewer into viewers/<name>.html without its internal controls.

Usage: python tools/make_public.py <exported_viewer.html> <name>
"""
import sys
from pathlib import Path

HIDDEN = ['#subtitle', '#save-png', '#record', '#t-inset-row', '#t-guide-row', '#t-auto-row', '#t-graph-row']
STYLE = '\n'.join([
    '{} {{ display: none !important; }}'.format(', '.join(HIDDEN)),
    '#legend .toggles { margin-top: 0; padding-top: 0; border-top: 0; }',
    '#legend ul { margin-top: 11px; padding-top: 11px; border-top: 1px solid var(--panel-edge); }',
])
EDITS = [
    ('<label><input type="checkbox" id="t-guide">', '<label id="t-guide-row"><input type="checkbox" id="t-guide">'),
    ('<dt>&larr; &rarr;</dt><dd>Step frame</dd>', '<dt>&larr; &rarr;</dt><dd>Previous / next bar</dd>'),
    ("document.getElementById('metrics').innerHTML = rows.map(",
     "document.getElementById('metrics').innerHTML = rows.filter(([k]) => "
     "k !== 'planning time' && k !== 'execution time').map("),
    ('</head>', '<style>\n' + STYLE + '\n</style>\n</head>'),
]
LEGEND_START, LEGEND_END = '  <ul>\n', '  </ul>\n'
PANEL_END = 'Record video</button>\n'


def once(text, needle):
    count = text.count(needle)
    if count != 1:
        raise SystemExit('expected one {!r} in the viewer, found {}'.format(needle, count))
    return text.index(needle)


def move_legend_to_bottom(text):
    start = once(text, LEGEND_START)
    end = text.index(LEGEND_END, start) + len(LEGEND_END)
    legend, text = text[start:end], text[:start] + text[end:]
    at = once(text, PANEL_END) + len(PANEL_END)
    return text[:at] + legend + text[at:]


def make_public(text):
    for old, new in EDITS:
        once(text, old)
        text = text.replace(old, new)
    return move_legend_to_bottom(text)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    source, name = Path(sys.argv[1]), sys.argv[2]
    target = Path(__file__).resolve().parent.parent / 'viewers' / (name + '.html')
    target.parent.mkdir(exist_ok=True)
    target.write_text(make_public(source.read_text(encoding='utf-8')), encoding='utf-8')
    print('wrote', target)


if __name__ == '__main__':
    main()
