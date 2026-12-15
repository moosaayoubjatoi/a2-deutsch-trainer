"""Builds vocab.js (used by the app) from a level's vocab text file.

Usage (from the app folder):
    python source/build_vocab.py source/A2-vocab.txt vocab.js

Text file format, one entry per line:
    #<lesson number>|<lesson name>              -> starts a new lesson
    type|article|German|meaning|note|tip
      type    : n = noun, v = verb, a = adjective, o = other, p = phrase / word combination
      article : der / die / das for nouns, empty otherwise
      meaning + note : English meaning and note (originals kept in A2-vocab-original-notes.txt)
      tip     : separate correction/explanation. A tip starting with "Plural" marks a plural noun.
    Pair lines (Word Opposites / Word Synonyms), one pair = one entry:
    x|pos|artA|German A|meaning A|artB|German B|meaning B|note     x = opposites, y = synonyms
    Lines starting with "# " are comments.
"""
import json, re, sys

TYPES = {'n': 'noun', 'v': 'verb', 'a': 'adjective', 'o': 'other', 'p': 'sentence'}
PAIRS = {'x': 'opposite', 'y': 'synonym'}


def slug(s):
    return re.sub(r'[^a-z0-9äöüß]+', '-', s.lower()).strip('-')


def build(src, out):
    lessons, words, order, cur = [], {}, [], None
    for num, line in enumerate(open(src, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('# '):
            continue
        if line.startswith('#'):
            n, name = line[1:].split('|')
            cur = int(n)
            lessons.append({'id': cur, 'name': name})
            continue
        p = line.split('|')
        if p[0] in PAIRS:
            if len(p) != 9:
                sys.exit(f'Line {num}: pair line needs 9 fields, got {len(p)}: {line}')
            k, pos, a1, d1, e1, a2, d2, e2, note = p
            key = f'{k}|{d1}|{d2}'.lower()
            if key in words:
                continue
            w = {'id': slug(f'{PAIRS[k][:3]} {d1} {d2}'), 'lesson': cur, 'type': PAIRS[k], 'pos': TYPES[pos],
                 'art': a1, 'de': d1, 'en': e1, 'note': note, 'tip': '', 'pair': {'art': a2, 'de': d2, 'en': e2}}
            words[key] = w; order.append(w)
            continue
        if len(p) != 6:
            sys.exit(f'Line {num}: expected 6 fields, got {len(p)}: {line}')
        t, art, de, en, note, tip = p
        if t not in TYPES:
            sys.exit(f'Line {num}: unknown type {t}')
        if not en:
            sys.exit(f'Line {num}: meaning missing: {line}')
        key = f'{t}|{art}|{de}'.lower()
        if key in words:                      # same word in a later lesson: keep the first one
            if note and not words[key]['note']:
                words[key]['note'] = note
            print(f'  repeated, kept once: {art} {de} (lesson {words[key]["lesson"]}, again in {cur})')
            continue
        w = {'id': slug(key), 'lesson': cur, 'type': TYPES[t], 'art': art, 'de': de, 'en': en, 'note': note, 'tip': tip}
        if tip.startswith('Plural'):
            w['pl'] = True
        words[key] = w
        order.append(w)
    with open(out, 'w', encoding='utf-8') as f:
        f.write('// Vocabulary built by source/build_vocab.py – edit the source .txt, not this file.\n'
                '// en + note = English meaning and note.  tip = extra grammar tip.  pair = other word of an opposite / synonym pair.\n'
                'window.VOCAB = ' + json.dumps({'lessons': lessons, 'words': order}, ensure_ascii=False, indent=0) + ';\n')
    from collections import Counter
    c = Counter(w['type'] for w in order)
    print(f'{len(order)} entries, {len(lessons)} lessons -> {out}   ' + ', '.join(f'{k}: {v}' for k, v in c.items()))
    ids = Counter(w['id'] for w in order)
    dup = [i for i, n in ids.items() if n > 1]
    if dup:
        sys.exit(f'Duplicate ids: {dup}')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'source/A2-vocab.txt',
          sys.argv[2] if len(sys.argv) > 2 else 'vocab.js')
