
import re

from re import Pattern
from typing import Iterable

def skip_timestamp(handle: Iterable[str]) -> bool:
    skip = 2

    for item in handle:
        if not item.strip():
            continue
        
        skip -= 1
        
        if skip == 0:
            return False

    return True

def sum_line(handle: Iterable[str]) -> tuple[str, bool]:
    sum = ""

    for item in handle:
        item = item.strip()

        if not item:
            return sum, False

        sum += item + " "
    
    return sum, True

_OVERRIDE_RE = re.compile(r'{[^}]*}')
_BRACKET_RE = re.compile(r'\[[^\]]*\]')
_STYLING_RE = re.compile(r'<[^>]*>')
_DASH_RE = re.compile(r'(?:^|\s)-\s*|\s*-(?=\s|$)')

def clean_line(line: str) -> str:
    line = _OVERRIDE_RE.sub('', line)
    line = _BRACKET_RE.sub('', line)
    line = _STYLING_RE.sub('', line)
    line = _DASH_RE.sub('', line)

    line = normalize_characters(line, set('-.,¡!¿?'))

    return line.strip()

_character_re_cache: dict[str, Pattern[str]] = {}

def normalize_characters(line: str, chars: set[str]) -> str:
    for c in chars:
        if c not in _character_re_cache:
            escaped = re.escape(c)
            _character_re_cache[c] = re.compile(f'{escaped}+')

        line = _character_re_cache[c].sub(c, line)

    return line

def clean_srt(handle: Iterable[str]) -> Iterable[str]:
    empty = False
    while not empty:
        if skip_timestamp(handle):
            break
        
        line, empty = sum_line(handle)
        yield clean_line(line)
