#!/usr/bin/env python3
"""Write the Simplified Chinese text of the Sanming Tonghui from the Siku text in source/.

    python3 tools/simplify.py           write simplified/juan-01.md ... juan-12.md
    python3 tools/simplify.py --check   rebuild in memory; fail if simplified/ differs

The conversion is character for character: every character of the source body becomes exactly
one character, by the reviewed tables in conversion/ (see SIMPLIFIED.md). Markup, HTML comments,
glyph images and their descriptions are copied unchanged. Anything the tables do not cover stops
the run; nothing is guessed. conversion/corrections.tsv corrects, in this text only, the transcription's
certain confusions of 戍 for 戌 and of 巳, 已 and 己 for one another, each at its one place.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'source'
TARGET = ROOT / 'simplified'
TABLES = ROOT / 'conversion'
HAN = re.compile('[㐀-䶿一-鿿豈-﫿\U00020000-\U0003ffff]')
OTHER_CJK = re.compile('[⺀-⿟㇀-㇯]')  # radicals and strokes: never expected in the text
PROTECTED = re.compile(r'<!--[\s\S]*?-->|<[^>]*>|&[a-z]+;')
FRONT = re.compile(r'\A---\n([\s\S]*?)\n---\n')
KINDS = {'standard', 'variant', 'taboo', 'kept', 'context'}
# The decided corrections: 戍 for the branch 戌, and 巳, 已 and 己 for one another.
CORRECTIONS = {('戍', '戌')} | {(a, b) for a in '巳已己' for b in '巳已己' if a != b}


class ConversionError(Exception):
    pass


def rows(name):
    path = TABLES / name
    lines = path.read_text(encoding='utf-8').split('\n')
    if lines[-1] != '':
        raise ConversionError(f'{path} must end with a newline.')
    header, body = lines[0].split('\t'), [line for line in lines[1:-1]]
    out = []
    for number, line in enumerate(body, 2):
        cells = line.split('\t')
        if len(cells) != len(header):
            raise ConversionError(f'{path}:{number} has {len(cells)} cells, not {len(header)}.')
        out.append(dict(zip(header, cells)))
    return out


def tables():
    mapping, kinds = {}, {}
    for row in rows('characters.tsv'):
        source, target, kind = row['source'], row['target'], row['kind']
        if len(source) != 1 or len(target) != 1 or kind not in KINDS:
            raise ConversionError(f'Bad row in characters.tsv: {row}')
        if source in mapping:
            raise ConversionError(f'{source} is listed twice in characters.tsv.')
        if kind == 'kept' and target != source:
            raise ConversionError(f'{source} is kept but maps to {target}.')
        mapping[source], kinds[source] = target, kind
    unchanged = (TABLES / 'unchanged.txt').read_text(encoding='utf-8').replace('\n', '')
    for character in unchanged:
        if character in mapping:
            raise ConversionError(f'{character} is both mapped and unchanged.')
        mapping[character], kinds[character] = character, 'unchanged'
    rules = []
    for row in rows('contexts.tsv'):
        character = row['character']
        if kinds.get(character) != 'context':
            raise ConversionError(f'{character} has context rules but is not marked context in characters.tsv.')
        if len(row['target']) != 1 or not row['count'].isdigit():
            raise ConversionError(f'Bad row in contexts.tsv: {row}')
        pattern = re.compile(f"(?<={re.escape(row['before'])}){re.escape(character)}(?={re.escape(row['after'])})")
        rules.append({**row, 'pattern': pattern, 'count': int(row['count']), 'found': 0})
    corrections = rows('corrections.tsv')
    for row in corrections:
        if (row['source'], row['target']) not in CORRECTIONS or not row['reason']:
            raise ConversionError(f'Bad row in corrections.tsv: {row}')
    doubtful = rows('doubtful.tsv')
    for row in doubtful:
        if row['character'] not in ('戍', '巳', '已', '己') or not row['note']:
            raise ConversionError(f'Bad row in doubtful.tsv: {row}')
    return mapping, kinds, rules, corrections, doubtful


def corrected(name, body, corrections, protected):
    """{index: character} for this juan's corrections; each must find its place, alone, outside markup."""
    out = {}
    for row in corrections:
        if row['file'] != name:
            continue
        needle = row['before'] + row['source'] + row['after']
        found = [m.start() + len(row['before']) for m in re.finditer(re.escape(needle), body)]
        if len(found) != 1:
            raise ConversionError(f"{name}: the correction {row['before']}[{row['source']}]{row['after']} is found {len(found)} times, not once.")
        index = found[0]
        if protected[index] or index in out:
            raise ConversionError(f"{name}: the correction {row['before']}[{row['source']}]{row['after']} falls in markup or on another.")
        out[index] = row['target']
    return out


def check_doubtful(name, body, doubtful, protected, fixed):
    """Each doubtful place is found alone, outside markup, listed once, and is not corrected."""
    seen = set()
    for row in doubtful:
        if row['file'] != name:
            continue
        needle = row['before'] + row['character'] + row['after']
        found = [m.start() + len(row['before']) for m in re.finditer(re.escape(needle), body)]
        if len(found) != 1:
            raise ConversionError(f"{name}: the doubtful place {row['before']}[{row['character']}]{row['after']} is found {len(found)} times, not once.")
        if protected[found[0]] or found[0] in fixed:
            raise ConversionError(f"{name}: the doubtful place {row['before']}[{row['character']}]{row['after']} falls in markup or is also corrected.")
        if found[0] in seen:
            raise ConversionError(f"{name}: the doubtful place {row['before']}[{row['character']}]{row['after']} is listed twice.")
        seen.add(found[0])


def regions(text):
    """Yield (start, end, protected) spans covering text."""
    position = 0
    for match in PROTECTED.finditer(text):
        if match.start() > position:
            yield position, match.start(), False
        yield match.start(), match.end(), True
        position = match.end()
    if position < len(text):
        yield position, len(text), False


def convert_body(name, body, mapping, rules, corrections, doubtful):
    protected = bytearray(len(body))
    for start, end, is_protected in regions(body):
        if is_protected:
            protected[start:end] = b'\x01' * (end - start)
    fixed = corrected(name, body, corrections, protected)
    check_doubtful(name, body, doubtful, protected, fixed)
    chosen = {}
    for rule in rules:
        for match in rule['pattern'].finditer(body):
            index = match.start()
            if protected[index]:
                continue
            if index in chosen:
                raise ConversionError(f'{name}: two context rules match {body[index]} at {index}.')
            chosen[index] = rule['target']
            rule['found'] += 1
    if set(fixed) & set(chosen):
        raise ConversionError(f'{name}: a correction and a context rule both apply at {min(set(fixed) & set(chosen))}.')
    out = []
    for index, character in enumerate(body):
        if protected[index] or not HAN.match(character):
            if not protected[index] and OTHER_CJK.match(character):
                raise ConversionError(f'{name}: unexpected CJK radical or stroke {character!r} at {index}.')
            out.append(character)
            continue
        if character not in mapping:
            raise ConversionError(f'{name}: {character} (U+{ord(character):04X}) at {index} is not in the conversion tables.')
        out.append(fixed.get(index) or chosen.get(index, mapping[character]))
    result = ''.join(out)
    if len(result) != len(body):
        raise ConversionError(f'{name}: the conversion changed the length of the text.')
    for start, end, is_protected in regions(body):
        if is_protected and result[start:end] != body[start:end]:
            raise ConversionError(f'{name}: markup changed at {start}.')
    return result


def front_matter(name, source_text, mapping):
    match = FRONT.match(source_text)
    if not match:
        raise ConversionError(f'{name} has no front matter.')
    fields = {}
    for line in match.group(1).split('\n'):
        key, separator, value = line.partition(': ')
        if not separator:
            raise ConversionError(f'{name}: unreadable front matter line {line!r}.')
        fields[key] = value
    for key in ('title', 'edition', 'juan', 'source_url', 'source_revision', 'source_revision_timestamp'):
        if key not in fields:
            raise ConversionError(f'{name}: front matter lacks {key}.')
    simplify = lambda value: ''.join(mapping.get(c, c) if HAN.match(c) else c for c in value)
    lines = [
        f"title: {simplify(fields['title'])}",
        f"edition: {simplify(fields['edition'])}",
        'script: "简体字"',
        f"juan: {fields['juan']}",
        f'source_file: "../source/{name}"',
        f'source_sha256: "{hashlib.sha256(source_text.encode("utf-8")).hexdigest()}"',
        f"source_url: {fields['source_url']}",
        f"source_revision: {fields['source_revision']}",
        f"source_revision_timestamp: {fields['source_revision_timestamp']}",
        'conversion: "../SIMPLIFIED.md"',
    ]
    return '---\n' + '\n'.join(lines) + '\n---\n', source_text[match.end():]


def build():
    mapping, _, rules, corrections, doubtful = tables()
    files = sorted(SOURCE.glob('juan-*.md'))
    if [f.name for f in files] != [f'juan-{n:02d}.md' for n in range(1, 13)]:
        raise ConversionError('source/ must hold juan-01.md to juan-12.md.')
    for row in corrections + doubtful:
        if row['file'] not in {f.name for f in files}:
            raise ConversionError(f"A row of corrections.tsv or doubtful.tsv names no juan: {row}")
    output = {}
    for path in files:
        text = path.read_text(encoding='utf-8')
        front, body = front_matter(path.name, text, mapping)
        output[path.name] = front + convert_body(path.name, body, mapping, rules, corrections, doubtful)
    for rule in rules:
        if rule['found'] != rule['count']:
            raise ConversionError(
                f"The rule for {rule['character']} between {rule['before']!r} and {rule['after']!r} "
                f"matched {rule['found']} times, not {rule['count']}.")
    return output


def main(argv):
    if argv not in ([], ['--check']):
        raise SystemExit(__doc__)
    output = build()
    if argv == ['--check']:
        differ = [name for name, text in output.items()
                  if not (TARGET / name).exists() or (TARGET / name).read_text(encoding='utf-8') != text]
        extra = sorted({p.name for p in TARGET.glob('*')} - set(output))
        if differ or extra:
            raise SystemExit(f'simplified/ is not what the tables give: {differ + extra}')
        print(f'simplified/ matches the tables: {len(output)} juan.')
        return
    TARGET.mkdir(exist_ok=True)
    for name, text in output.items():
        (TARGET / name).write_text(text, encoding='utf-8')
    print(f'Wrote {len(output)} juan to simplified/.')


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except ConversionError as error:
        raise SystemExit(f'Conversion stopped: {error}')
