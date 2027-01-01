"""Copy an exported plan viewer into viewers/<name>.html without its internal controls.

Usage: python tools/make_public.py <exported_viewer.html> <name>
"""
import sys
from pathlib import Path

HIDDEN = ['#save-png', '#record', '#t-inset-row', '#t-guide-row', '#t-auto-row', '#t-graph-row']
EDITS = [
    ('<label><input type="checkbox" id="t-guide">', '<label id="t-guide-row"><input type="checkbox" id="t-guide">'),
    ('<dt>&larr; &rarr;</dt><dd>Step frame</dd>', '<dt>&larr; &rarr;</dt><dd>Previous / next bar</dd>'),
    ('</head>', '<style>{} {{ display: none !important; }}</style>\n</head>'.format(', '.join(HIDDEN))),
]


def make_public(text):
    for old, new in EDITS:
        count = text.count(old)
        if count != 1:
            raise SystemExit('expected one {!r} in the viewer, found {}'.format(old, count))
        text = text.replace(old, new)
    return text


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
