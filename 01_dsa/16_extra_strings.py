"""16 Extra Strings  (13 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from typing import List
from harness import run, T


def longest_palindrome(s: str) -> str:
    """Longest Palindromic Substring — LC 5 · Medium
    Task. Return the longest substring that reads the same both ways. If several have that length,
        return the one that starts first.
    Input. `s`, a string.
    Output. A string: a piece of `s`.
    Example. 'babad' → 'bab'
    """
    raise NotImplementedError


def min_window(s: str, t: str) -> str:
    """Minimum Window Substring — LC 76 · Hard
    Task. Return the shortest substring of s containing every character of t, counting repeats. If
        several tie, the leftmost. '' if none.
    Input. `s`, the string to search; `t`, the characters needed.
    Output. A string: a piece of `s`, or `''`.
    Example. s='ADOBECODEBANC', t='ABC' → 'BANC'
    """
    raise NotImplementedError


def my_atoi(s: str) -> int:
    """String to Integer (atoi) — LC 8 · Medium
    Task. Skip leading spaces, read an optional + or -, then digits until the first non-digit. No
        digits means 0. Clamp to the 32-bit signed range.
    Input. `s`, any string.
    Output. An integer.
    Example. '   -42abc' → -42
    """
    raise NotImplementedError


def str_str(haystack: str, needle: str) -> int:
    """Find the Index of the First Occurrence in a String — LC 28 · Easy
    Task. Return the first index where needle appears in haystack, or -1.
    Input. `haystack`, the string to search; `needle`, the string to find.
    Output. An index (counting from 0), or `-1`.
    Example. 'sadbutsad', 'sad' → 0
    """
    raise NotImplementedError


def multiply(num1: str, num2: str) -> str:
    """Multiply Strings — LC 43 · Medium
    Task. Two non-negative integers are given as strings. Return their product as a string, without
        converting the whole string to int.
    Input. `num1` and `num2`, strings of digits.
    Output. The product, as a string.
    Example. '123', '456' → '56088'
    """
    raise NotImplementedError


def remove_duplicate_letters(s: str) -> str:
    """Remove Duplicate Letters — LC 316 · Medium
    Task. Delete characters so every letter appears exactly once. Among all possible results, return
        the alphabetically smallest.
    Input. `s`, a string of lowercase letters.
    Output. The shortened string.
    Example. 'cbacdcbc' → 'acdb'
    """
    raise NotImplementedError


def reverse_words(s: str) -> str:
    """Reverse Words in a String — LC 151 · Medium
    Task. Return the words in reverse order, separated by single spaces, with no leading or trailing
        spaces.
    Input. `s`, words separated by one or more spaces.
    Output. A string.
    Example. '  hello world  ' → 'world hello'
    """
    raise NotImplementedError


def count_and_say(n: int) -> str:
    """Count and Say — LC 38 · Medium
    Task. Term 1 is '1'. Each next term describes the previous one as count+digit for every run.
        Return term n.
    Input. `n`, which term you want (1 or more).
    Output. That term, as a string of digits.
    Example. n=4 → '1211'
    """
    raise NotImplementedError


def compare_version(version1: str, version2: str) -> int:
    """Compare Version Numbers — LC 165 · Medium
    Task. Compare dot-separated versions piece by piece as integers (missing pieces are 0). Return
        -1, 0 or 1.
    Input. `version1` and `version2`, strings such as `'1.0.2'`.
    Output. `-1` if version1 is smaller, `1` if it is larger, `0` if equal.
    Example. '1.2', '1.10' → -1
    """
    raise NotImplementedError


def longest_happy_prefix(s: str) -> str:
    """Longest Happy Prefix (KMP) — LC 1392 · Hard
    Task. Return the longest string that is both a prefix and a suffix of s, other than s itself (''
        if none). Aim for O(n).
    Input. `s`, a string.
    Output. A string, possibly `''`.
    Example. 'ababab' → 'abab'
    """
    raise NotImplementedError


def compress(chars: List[str]) -> List[str]:
    """String Compression (Run-Length Encoding) — LC 443 · Medium
    Task. Replace each run of a repeated character with the character followed by the run length
        (nothing for a run of 1). Return the compressed list of characters. Target O(1) extra space.
    Input. `chars`, a list of single-character strings.
    Output. A list of single-character strings (a count such as 12 becomes `'1','2'`).
    Example. ['a','a','b','b','c','c','c'] → ['a','2','b','2','c','3']
    """
    raise NotImplementedError


def rotate_string(s: str, goal: str) -> bool:
    """Rotate String — LC 796 · Easy
    Task. Can s become goal by repeatedly moving its first character to the end?
    Input. `s` and `goal`, strings.
    Output. `True` or `False`.
    Example. 'abcde', 'cdeab' → True
    """
    raise NotImplementedError


def is_isomorphic(s: str, t: str) -> bool:
    """Isomorphic Strings — LC 205 · Easy
    Task. Can the letters of s be renamed one-to-one to get t? Two different letters may not map to
        the same letter.
    Input. `s` and `t`, strings of the same length.
    Output. `True` or `False`.
    Example. 'egg', 'add' → True
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
if __name__ == "__main__":
    run(
        T("longest_palindrome", longest_palindrome, [
            (('babad',), 'bab'),
            (('cbbd',), 'bb'),
            (('a',), 'a'),
            (('abacdfgdcaba',), 'aba'),
            (('abcaac',), 'caac'),
            (('bc',), 'b'),
            (('c',), 'c'),
            (('aabb',), 'aa'),
            (('aa',), 'aa'),
            (('bacaaccca',), 'accca'),
            (('cbaaacabba',), 'abba'),
            (('acbccaacc',), 'ccaacc'),
            (('bacc',), 'cc'),
            (('ca',), 'c'),
            (('abccbbbcbb',), 'cbbbc'),
            (('aacaa',), 'aacaa'),
            (('bcbbcbbcaa',), 'cbbcbbc'),
            (('bababbaca',), 'babab'),
            (('cbbcbcbcb',), 'bcbcbcb'),
            (('ab',), 'a'),
            (('ccaaccbc',), 'ccaacc'),
            (('cbbcbcbabb',), 'bcbcb'),
            (('cab',), 'c'),
            (('a',), 'a'),
            (('acabb',), 'aca'),
            (('aabbcbab',), 'bcb'),
            (('bcbbcbaaa',), 'bcbbcb'),
            (('aac',), 'aa'),
            (('abca',), 'a'),
            (('baabc',), 'baab'),
            (('ccbacc',), 'cc'),
            (('cccabccbbb',), 'bccb'),
            (('abcbaaa',), 'abcba'),
            (('baab',), 'baab')]),
        T("min_window", min_window, [
            (('ADOBECODEBANC', 'ABC'), 'BANC'),
            (('a', 'a'), 'a'),
            (('a', 'aa'), ''),
            (('aab', 'aab'), 'aab'),
            (('abcaac', 'b'), 'b'),
            (('acaaabbaaa', 'bac'), 'caaab'),
            (('ac', 'cac'), ''),
            (('baaacabbac', 'c'), 'c'),
            (('ccaac', 'cab'), ''),
            (('cc', 'c'), 'c'),
            (('c', 'b'), ''),
            (('bbbcbbbaa', 'aac'), 'cbbbaa'),
            (('cbbcb', 'ca'), ''),
            (('cb', 'b'), 'b'),
            (('bba', 'acc'), ''),
            (('bcbcbc', 'aa'), ''),
            (('bccaa', 'cbc'), 'bcc'),
            (('cbbcbcbabb', 'c'), 'c'),
            (('ba', 'b'), 'b'),
            (('cab', 'ba'), 'ab'),
            (('bbc', 'ab'), ''),
            (('bcbbcbaaa', 'a'), 'a'),
            (('caab', 'abb'), ''),
            (('a', 'cb'), ''),
            (('cbacccccca', 'cc'), 'cc'),
            (('bbbabcb', 'a'), 'a'),
            (('ab', 'a'), 'a'),
            (('caaaca', 'abc'), ''),
            (('a', 'c'), ''),
            (('acbbcbb', 'a'), 'a'),
            (('bbbbaaac', 'cb'), 'baaac'),
            (('cacaacba', 'cac'), 'cac'),
            (('cacbc', 'ab'), 'acb'),
            (('cccb', 'aca'), '')]),
        T("my_atoi", my_atoi, [
            (('42',), 42),
            (('   -042',), -42),
            (('1337c0d3',), 1337),
            (('words 9',), 0),
            (('-91283472332',), -2147483648),
            (('+-12',), 0),
            (('',), 0),
            (('-9 ++',), -9),
            ((' 0 +9',), 0),
            (('+0+9 +',), 0),
            ((' 9 ',), 9),
            ((' -1',), -1),
            (('-+1-+0',), 0),
            (('++ 0a',), 0),
            (('92aa210-',), 92),
            (('+1a',), 1),
            (('a1++9',), 0),
            (('2-',), 2),
            (('9 +222a',), 9),
            (('++1a+ 1',), 0),
            (('192 a2-',), 192),
            (('a',), 0),
            (('',), 0),
            (('1-0',), 1),
            (('9a+-a9',), 9),
            (('1-919290',), 1),
            (('+-',), 0),
            (('00',), 0),
            (('',), 0),
            (('-11 -92',), -11),
            (('- a99',), 0),
            (('9+a9 0',), 9),
            (('0',), 0),
            (('-+2 + -',), 0),
            (('+2 +09-1',), 2),
            (('2a++a',), 2),
            (('aa1+-+2',), 0)]),
        T("str_str", str_str, [
            (('sadbutsad', 'sad'), 0),
            (('leetcode', 'leeto'), -1),
            (('abc', 'c'), 2),
            (('aaab', 'aab'), 1),
            (('abaaab', 'aaa'), 2),
            (('bb', 'a'), -1),
            (('ba', 'aaa'), -1),
            (('baaaabbaab', 'aaa'), 1),
            (('aaaabb', 'bb'), 4),
            (('baaaab', 'bbb'), -1),
            (('aabab', 'b'), 2),
            (('aabbbbb', 'a'), 0),
            (('baabb', 'bb'), 3),
            (('b', 'aa'), -1),
            (('aabaabbb', 'a'), 0),
            (('bbabbbbb', 'a'), 2),
            (('aa', 'a'), 0),
            (('b', 'abb'), -1),
            (('a', 'bb'), -1),
            (('abb', 'bb'), 1),
            (('bb', 'a'), -1),
            (('ab', 'a'), 0),
            (('aaaaab', 'aaa'), 0),
            (('babbbbaabb', 'bb'), 2),
            (('aa', 'bbb'), -1),
            (('aab', 'a'), 0),
            (('babbababa', 'aab'), -1),
            (('abba', 'b'), 1),
            (('babbbbaa', 'a'), 1),
            (('abababba', 'aba'), 0),
            (('abbabbba', 'aaa'), -1),
            (('a', 'bab'), -1),
            (('aaaaaa', 'aa'), 0),
            (('b', 'b'), 0)]),
        T("multiply", multiply, [
            (('2', '3'), '6'),
            (('123', '456'), '56088'),
            (('0', '52'), '0'),
            (('999', '999'), '998001'),
            (('993908', '404'), '401538832'),
            (('8797323216', '101071364'), '889157456989986624'),
            (('611097', '8'), '4888776'),
            (('614', '55'), '33770'),
            (('1171979', '1486'), '1741560794'),
            (('455824009', '9'), '4102416081'),
            (('28', '80004216501'), '2240118062028'),
            (('9', '1703729684'), '15333567156'),
            (('763', '921773490'), '703313172870'),
            (('296', '2420198'), '716378608'),
            (('126478448', '9914853944'), '1254015338983798912'),
            (('13661115787', '5101867205'), '69697198617403065335'),
            (('70', '618744967223'), '43312147705610'),
            (('9', '8133'), '73197'),
            (('58118295906', '488218'), '28374398190635508'),
            (('8261117831', '314328'), '2596700645582568'),
            (('2945', '269637315104'), '794081892981280'),
            (('73', '68838'), '5025174'),
            (('46100526', '315460340794'), '14542887642742657644'),
            (('4209818936', '65'), '273638230840'),
            (('2767604', '159367'), '441064746668'),
            (('56599395', '10'), '565993950'),
            (('97', '615281916'), '59682345852'),
            (('356644', '654339033723'), '233366090343105612'),
            (('77832216', '9229206'), '718329554900496'),
            (('34', '93555402'), '3180883668'),
            (('4574140082', '342315301686'), '1565798142123854778252'),
            (('40568718192', '976614537807'), '39619999966502512684944'),
            (('1490376253', '47709585'), '71105232524485005'),
            (('625', '63'), '39375')]),
        T("remove_duplicate_letters", remove_duplicate_letters, [
            (('bcabc',), 'abc'),
            (('cbacdcbc',), 'acdb'),
            (('a',), 'a'),
            (('bbbb',), 'b'),
            (('bdaaac',), 'bdac'),
            (('abaaddabad',), 'abd'),
            (('a',), 'a'),
            (('adab',), 'adb'),
            (('b',), 'b'),
            (('dbacb',), 'dacb'),
            (('bc',), 'bc'),
            (('aa',), 'a'),
            (('bddcddccbb',), 'bcd'),
            (('acdc',), 'acd'),
            (('caadbcbd',), 'abcd'),
            (('aacccdd',), 'acd'),
            (('ac',), 'ac'),
            (('aacdcdca',), 'acd'),
            (('cbadabcb',), 'adbc'),
            (('ddda',), 'da'),
            (('ddc',), 'dc'),
            (('dcd',), 'cd'),
            (('dbbabb',), 'dab'),
            (('badb',), 'adb'),
            (('cabdc',), 'abdc'),
            (('cbadddddad',), 'cbad'),
            (('ababdba',), 'abd'),
            (('aaabac',), 'abc'),
            (('aabdbcccda',), 'abcd'),
            (('dd',), 'd'),
            (('dcabaccd',), 'abcd'),
            (('abc',), 'abc'),
            (('aca',), 'ac'),
            (('cbcbc',), 'bc')]),
        T("reverse_words", reverse_words, [
            (('the sky is blue',), 'blue is sky the'),
            (('  hello world  ',), 'world hello'),
            (('a good   example',), 'example good a'),
            (('x',), 'x'),
            (('ab aa ',), 'aa ab'),
            (('b ',), 'b'),
            ((' ',), ''),
            (('aabb',), 'aabb'),
            (('aa',), 'aa'),
            (('ba aa   a',), 'a aa ba'),
            ((' baaa abba',), 'abba baaa'),
            (('a b  aa  ',), 'aa b a'),
            (('aba  a a ab',), 'ab a a aba'),
            ((' bbb bbbaa ',), 'bbbaa bbb'),
            (('a b ',), 'b a'),
            (('b bb aa ',), 'aa bb b'),
            (('ababba ',), 'ababba'),
            (('  ',), ''),
            (('b b b ',), 'b b b'),
            (('aabb  aa',), 'aa aabb'),
            ((' b   bb b ba',), 'ba b bb b'),
            (('ba abaab',), 'abaab ba'),
            ((' ab',), 'ab'),
            (('baabb b',), 'b baabb'),
            (('b b',), 'b b'),
            (('bb baaaaaa a',), 'a baaaaaa bb'),
            (('b',), 'b'),
            (('abbaab b  ',), 'b abbaab'),
            (('a     ',), 'a'),
            (('ab  bbbbab b',), 'b bbbbab ab'),
            (('a',), 'a'),
            (('ab',), 'ab'),
            (('ab ',), 'ab'),
            (('a',), 'a')]),
        T("count_and_say", count_and_say, [
            ((1,), '1'),
            ((2,), '11'),
            ((3,), '21'),
            ((4,), '1211'),
            ((5,), '111221'),
            ((6,), '312211'),
            ((3,), '21'),
            ((7,), '13112221'),
            ((11,), '11131221133112132113212221'),
            ((1,), '1'),
            ((2,), '11'),
            ((9,), '31131211131221'),
            ((2,), '11'),
            ((6,), '312211'),
            ((10,), '13211311123113112211'),
            ((1,), '1'),
            ((9,), '31131211131221'),
            ((4,), '1211'),
            ((1,), '1'),
            ((2,), '11'),
            ((7,), '13112221'),
            ((7,), '13112221'),
            ((2,), '11'),
            ((4,), '1211'),
            ((2,), '11'),
            ((9,), '31131211131221'),
            ((7,), '13112221'),
            ((1,), '1'),
            ((10,), '13211311123113112211'),
            ((2,), '11'),
            ((4,), '1211'),
            ((11,), '11131221133112132113212221'),
            ((11,), '11131221133112132113212221'),
            ((10,), '13211311123113112211'),
            ((1,), '1')]),
        T("compare_version", compare_version, [
            (('1.2', '1.10'), -1),
            (('1.01', '1.001'), 0),
            (('1.0', '1.0.0.0'), 0),
            (('2', '1.9.9'), 1),
            (('1.10.0', '2'), -1),
            (('01', '2'), -1),
            (('0.0', '10.0.1.0'), -1),
            (('0.2.0.1', '2'), -1),
            (('0.1.0.2', '01.10'), -1),
            (('2.0', '2.1.0'), -1),
            (('01.0', '2'), -1),
            (('2', '10.2'), -1),
            (('01.10.2.10', '01.1.1'), 1),
            (('0.2', '2.10.01'), -1),
            (('01.2.0.0', '1.01.1.10'), 1),
            (('0.0.2.2', '01.01.2'), -1),
            (('2.10.0.0', '10.0.0'), -1),
            (('2.10.01', '01.0.10.01'), 1),
            (('2.0', '0.1.01.1'), 1),
            (('10.10', '0.1.10.10'), 1),
            (('1.10.2', '10.01.10'), -1),
            (('1.0', '1.1'), -1),
            (('0.10', '01.01'), -1),
            (('1', '2.01.2.2'), -1),
            (('1.2.2', '10'), -1),
            (('10.10.10.0', '10.0.1.0'), 1),
            (('10.1', '01'), 1),
            (('0', '2'), -1),
            (('2.0', '2.0.0'), 0),
            (('2.10', '01.01'), 1),
            (('10.0.0', '10.10.10.01'), -1),
            (('1', '01'), 0),
            (('10.1.2', '1'), 1),
            (('1.2.0', '0.01.2'), 1)]),
        T("longest_happy_prefix", longest_happy_prefix, [
            (('level',), 'l'),
            (('ababab',), 'abab'),
            (('abc',), ''),
            (('aaaa',), 'aaa'),
            (('abaaab',), 'ab'),
            (('aaaabbaaab',), ''),
            (('a',), ''),
            (('abaa',), 'a'),
            (('a',), ''),
            (('baaba',), 'ba'),
            (('ab',), ''),
            (('aa',), 'a'),
            (('abbbbbbbaa',), 'a'),
            (('abbb',), ''),
            (('baababab',), 'b'),
            (('aabbbbb',), ''),
            (('ab',), ''),
            (('aabbbbba',), 'a'),
            (('baabaaba',), 'baaba'),
            (('bbba',), ''),
            (('bbb',), 'bb'),
            (('bbb',), 'bb'),
            (('baaaaa',), ''),
            (('aaba',), 'a'),
            (('baabb',), 'b'),
            (('baabbbbbab',), 'b'),
            (('aaaabaa',), 'aa'),
            (('aaaaab',), ''),
            (('aaababbbba',), 'a'),
            (('bb',), 'b'),
            (('bbaaabbb',), 'bb'),
            (('aab',), ''),
            (('aba',), 'a'),
            (('babab',), 'bab')]),
        T("compress", compress, [
            ((['a', 'a', 'b', 'b', 'c', 'c', 'c'],), ['a', '2', 'b', '2', 'c', '3']),
            ((['a'],), ['a']),
            ((['a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['a', 'b', '1', '2']),
            ((['a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a'],), ['a', '1', '4']),
            ((['a'],), ['a']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '1', '1']),
            ((['a'],), ['a']),
            ((['a', 'a', 'b', 'a'],), ['a', '2', 'b', 'a']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'a'],), ['b', '1', '1', 'a']),
            ((['a', 'a', 'a', 'a'],), ['a', '4']),
            ((['a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a'],), ['a', '1', '1']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'a'],), ['b', '1', '4', 'a']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '1', '1']),
            ((['b', 'b', 'a', 'b'],), ['b', '2', 'a', 'b']),
            ((['a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'b', 'a', 'a'],), ['a', '1', '1', 'b', 'a', '2']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'a', 'a'],), ['b', '1', '2', 'a', '2']),
            ((['a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['a', 'b', '2', '3']),
            ((['b', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'b'],), ['b', 'a', '1', '2', 'b']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '1', '2']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '1', '2']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'a', 'a'],), ['b', '2', '2', 'a', '2']),
            ((['a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a'],), ['a', '1', '2']),
            ((['b', 'b', 'a'],), ['b', '2', 'a']),
            ((['b', 'b', 'a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '2', 'a', 'b', '2', '2']),
            ((['a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'b', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a'],), ['a', '1', '1', 'b', 'a', '1', '2']),
            ((['a', 'a', 'a'],), ['a', '3']),
            ((['a'],), ['a']),
            ((['a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a', 'a'],), ['a', '1', '4']),
            ((['b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '1', '1', 'a', 'b', '1', '1']),
            ((['b', 'b', 'a', 'a', 'a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b'],), ['b', '2', 'a', '3', 'b', '1', '1']),
            ((['a', 'b'],), ['a', 'b']),
            ((['b'],), ['b']),
            ((['b', 'b', 'b'],), ['b', '3'])]),
        T("rotate_string", rotate_string, [
            (('abcde', 'cdeab'), True),
            (('abcde', 'abced'), False),
            (('aa', 'a'), False),
            (('aba', 'b'), False),
            (('aaaab', 'abaaa'), True),
            (('b', 'a'), False),
            (('abaaaa', 'aaaaab'), True),
            (('abaaa', 'aaaab'), True),
            (('aaabbb', 'bbbaaa'), True),
            (('bbaa', 'baab'), True),
            (('bbb', 'a'), False),
            (('babab', 'abbab'), True),
            (('abbbbb', 'baa'), False),
            (('bbbbba', 'bbabbb'), True),
            (('abaab', 'bbaa'), False),
            (('bbab', 'baa'), False),
            (('a', 'a'), True),
            (('ab', 'ab'), True),
            (('a', 'a'), True),
            (('baabb', 'bbbaa'), True),
            (('b', 'b'), True),
            (('a', 'a'), True),
            (('aaa', 'aaa'), True),
            (('b', 'b'), True),
            (('ba', 'bbaab'), False),
            (('bbba', 'bbab'), True),
            (('bba', 'abb'), True),
            (('baaba', 'ababa'), True),
            (('ba', 'aabaa'), False),
            (('bbaab', 'abbba'), True),
            (('bbbbaa', 'bbbbaa'), True),
            (('ba', 'abbaa'), False),
            (('abab', 'abab'), True)]),
        T("is_isomorphic", is_isomorphic, [
            (('egg', 'add'), True),
            (('foo', 'bar'), False),
            (('paper', 'title'), True),
            (('badc', 'baba'), False),
            (('abca', 'cabc'), True),
            (('caaa', 'baaa'), True),
            (('acaa', 'ccba'), False),
            (('acab', 'acac'), False),
            (('ccaa', 'bacc'), False),
            (('caca', 'ccbb'), False),
            (('cbbb', 'acaa'), False),
            (('cbbc', 'bcaa'), False),
            (('abab', 'acac'), True),
            (('bcbc', 'cbaa'), False),
            (('bcca', 'ccbc'), False),
            (('bcbc', 'abba'), False),
            (('baab', 'cabb'), False),
            (('aabb', 'abcb'), False),
            (('bcba', 'aaaa'), False),
            (('abca', 'baab'), False),
            (('ccba', 'bccb'), False),
            (('bbab', 'aaaa'), False),
            (('aabc', 'aaca'), False),
            (('bcaa', 'cbac'), False),
            (('bcbb', 'abbb'), False),
            (('baaa', 'cbbc'), False),
            (('caac', 'acca'), True),
            (('cacb', 'abac'), True),
            (('caca', 'bcaa'), False),
            (('bcaa', 'bbac'), False),
            (('bcbb', 'aaab'), False),
            (('babc', 'bcbc'), False),
            (('cabc', 'babc'), False),
            (('acbb', 'caca'), False)]),
    )
