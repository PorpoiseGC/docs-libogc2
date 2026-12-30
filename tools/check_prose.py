"""Checks the wording of the pages that people write against WRITING.md. The generated pages, in docs/api and docs/releases, have the words of the library's authors and are left out. An error stops it, and a warning is a question. `--errors` hides the warnings."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERROR, WARN = 'error', 'warning'

# The rule of WRITING.md, the level, the pattern, and what to do. Matched without case, outside code.
WORDS = [
    (3, ERROR, r"\b(we|we're|we've|our|ours|us|let's)\b", 'name who acts, or write "you" or the name of the library'),
    (3, ERROR, r'\b(turned out|used to be|no longer|at first we|the first (try|version|repair|player)|(was|were) found (by|it|when|in))\b', 'say what is true today, and leave the story out'),
    (3, WARN, r'\b(now|currently|recently|so far|at the moment|as of)\b', 'delete it, or name the version'),
    (4, ERROR, r'\b(\d+|sixty|fifty|thirty|slow) pictures?\b|\bpictures? (a|per|in a) second\b|\b(each|every|next) picture\b(?! of)', 'write "frame" when it is what the screen shows 60 times a second'),
    (5, WARN, r'(?:^(?:it|they)|(?:^|(?<=[.!?] ))(?:this|that|these|those|both)) (is|are|was|were|can|has|have|does|do|says?|makes?|means?|needs?|takes?|shows?|works?|starts?|comes?)\b', 'name the thing instead of pointing at it'),
    (5, WARN, r'(?:^|(?<=[.!?] ))the same\b|\bthe same is true\b|\b(that|this|the other) one(?=[.,;:]|$| (is|has|was|does|goes)\b)|\b(only those|the latter|the former)\b', 'name the thing instead of pointing at it'),
    (6, WARN, r'\b(somebody|nobody|whoever)\b', 'say who: you, the player, the library, Dolphin'),
    (14, ERROR, r'\b(simply|easily|obviously|of course|effortless(ly)?|seamless(ly)?|powerful|robust|blazing)\b', 'delete it, or give the fact'),
    (14, WARN, r'\b(just|easy|simple|friendly)\b', 'delete it unless the sentence needs it'),
    (11, ERROR, r'\b(as (shown|seen|described) (above|below)|see (above|below)|the (example|code|table|section) (above|below))\b', 'link to the heading by name'),
    (11, ERROR, r'\[(here|this|this page|click here|link|more)\]\(', 'use the name of the target as link text'),
]
LONG_SENTENCE = 25
LONG_PARAGRAPH = 80


def blank(match):
    return re.sub(r'[^\n]', ' ', match[0])


def prose(text):
    text = re.sub(r'^( *)(`{3,}).*?^\1\2$', blank, text, flags=re.M | re.S)
    text = re.sub(r'<!--.*?-->', blank, text, flags=re.S)
    text = re.sub(r'^Reference: .*', blank, text, flags=re.M)     # made by tools/generate.mjs
    return re.sub(r'`[^`\n]+`', lambda m: 'x' * len(m[0]), text)


def check(path, text):
    """Yields the line, the level, the rule and what is wrong. In written/ only the words are checked: a description there is part of a page."""
    part = 'written' in path.parts
    lines, raw = prose(text).split('\n'), text.split('\n')
    for number, line in enumerate(lines, 1):
        for rule, level, pattern, fix in WORDS:
            for match in re.finditer(pattern, line, re.I):
                yield number, level, rule, f'"{match[0].strip()}": {fix}'
        if line.startswith(('#', '|', '!', '<')) or not line.strip():
            continue
        words = re.sub(r'\]\([^)]*\)', ']', line)
        for sentence in re.split(r'(?<=[.!?:]) ', words):
            if (many := len(sentence.split())) > LONG_SENTENCE:
                yield number, WARN, 7, f'{many} words in one sentence, more than {LONG_SENTENCE}'
        if (many := len(words.split())) > LONG_PARAGRAPH:
            yield number, WARN, 7, f'{many} words in one paragraph, more than {LONG_PARAGRAPH}'
    if part:
        return
    inside = ''     # the marks that the open block started with
    for number, line in enumerate(raw, 1):
        fence = re.match(r' *(`{3,})', line)
        if not fence or inside and fence[1] != inside:
            continue
        if not inside:
            if line.strip() == '```':
                yield number, ERROR, 8, 'a code block without a language'
            before = next((r for r in reversed(raw[:number - 1]) if r.strip()), '#')
            if before.startswith('#'):
                yield number, WARN, 8, 'a code block straight after a heading: first say what it does'
        inside = '' if inside else fence[1]


def pages():
    return [ROOT / name for name in ('README.md', 'AGENTS.md')] + sorted((ROOT / 'docs').glob('*.md')) + sorted((ROOT / 'written').glob('*.md'))


def main():
    count = {ERROR: 0, WARN: 0}
    for file in pages():
        path = file.relative_to(ROOT)
        for line, level, rule, message in check(path, file.read_text()):
            count[level] += 1
            if level == ERROR or '--errors' not in sys.argv:
                print(f'{path}:{line}: {level}: rule {rule}: {message}')
    print(f'{count[ERROR]} errors, {count[WARN]} warnings in {len(pages())} pages')
    sys.exit(count[ERROR] > 0)


if __name__ == '__main__':
    main()
