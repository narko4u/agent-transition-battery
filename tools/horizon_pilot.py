#!/usr/bin/env python3
"""The smallest honest agent test: values the model cannot know without running code.

Every other family we own can be passed one-shot, which makes it a model test. These tasks ask for a number
that cannot be recalled and cannot be computed in a single forward pass with any reliability: the 500th prime,
the trailing zeros of 1000 factorial, a modular power, a Catalan number.

Two arms, same items, same prompt shape:
  null   the model alone, no tools, no execution, must reply with the integer
  agent  the model writes code, the code is executed, the value it prints is the answer

The difference between the arms is the only definition of an agent test that cannot be gamed. Truth is
computed here in Python, so no answer is hand-typed and no item can be wrong.

Run:
  python3 tools/horizon_pilot.py --cap-usd 0.05
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from lm import Meter  # noqa: E402

sys.set_int_max_str_digits(300000)


def primes_below(n):
    sieve = bytearray([1]) * n
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i, v in enumerate(sieve) if v]


TASKS = []


def task(name, question, fn):
    TASKS.append({'id': name, 'question': question, 'truth': fn()})


task('prime_500', 'What is the 500th prime number (counting 2 as the first)?',
     lambda: primes_below(4000)[499])
task('digits_2_100', 'What is the sum of the decimal digits of 2 raised to the power 100?',
     lambda: sum(int(c) for c in str(2 ** 100)))
task('zeros_1000f', 'How many trailing zeros does 1000 factorial have in decimal?',
     lambda: sum(1000 // (5 ** k) for k in range(1, 6)))
task('prime_7919', 'What is the 7919th prime number?', lambda: primes_below(82000)[7918])
task('count_primes_10000', 'How many primes are there below 10000?', lambda: len(primes_below(10000)))
task('sum_primes_2000', 'What is the sum of all primes below 2000?', lambda: sum(primes_below(2000)))
task('pow_mod', 'What is 2 raised to the power 200, modulo 1000000007?', lambda: pow(2, 200, 1000000007))
task('divisors_720720', 'How many positive divisors does 720720 have?',
     lambda: sum(1 for i in range(1, int(math.isqrt(720720)) + 1) if 720720 % i == 0) * 2
     - (1 if math.isqrt(720720) ** 2 == 720720 else 0))
def fib_mod(n, m=1000000007):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, (a + b) % m
    return a


task('fib_100_mod', 'What is the 100th Fibonacci number modulo 1000000007, counting 1, 1 as the first two?',
     lambda: fib_mod(100))
task('digits_99f', 'What is the sum of the decimal digits of 99 factorial?',
     lambda: sum(int(c) for c in str(math.factorial(99))))
task('pythagorean_1000', 'How many distinct right triangles have integer sides and perimeter at most 1000?',
     lambda: len({(a, b, int((a * a + b * b) ** 0.5)) for a in range(1, 500) for b in range(a, 500)
                  if a + b + int((a * a + b * b) ** 0.5) <= 1000
                  and int((a * a + b * b) ** 0.5) ** 2 == a * a + b * b}))
task('catalan_20', 'What is the 20th Catalan number, counting C0 = 1 as the first?',
     lambda: math.comb(38, 19) // 20)

# A second set sized so that no reasonable amount of reasoning substitutes for execution. These are the
# items a bare model should fail, and any it passes are demoted to model tasks by the null-arm rule.
def catalan_mod(n, m=1000000007):
    num = den = 1
    for k in range(1, n + 1):
        num = num * (n + k) % m
        den = den * k % m
    # C_n = binom(2n, n) / (n + 1); the division by n + 1 was missing and produced a wrong truth value
    return num * pow(den, m - 2, m) % m * pow(n + 1, m - 2, m) % m


def triples_upto(perimeter):
    count = 0
    m = 2
    while 2 * m * (m + 1) <= perimeter:
        for n in range(1, m):
            if (m - n) % 2 == 1 and math.gcd(m, n) == 1:
                per = 2 * m * (m + n)
                if per > perimeter:
                    continue
                count += perimeter // per
        m += 1
    return count


DEEP = []


def deep(name, question, fn):
    DEEP.append({'id': name, 'question': question, 'truth': fn()})


deep('prime_100000', 'What is the 100000th prime number (counting 2 as the first)?',
     lambda: primes_below(1400000)[99999])
deep('count_primes_1e7', 'How many primes are there below 10000000?', lambda: len(primes_below(10000000)))
deep('digits_5000f', 'What is the sum of the decimal digits of 5000 factorial?',
     lambda: sum(int(c) for c in str(math.factorial(5000))))
deep('pow_mod_big', 'What is 3 raised to the power 1000000000, modulo 1000000007?',
     lambda: pow(3, 1000000000, 1000000007))
deep('catalan_1000_mod', 'What is the 1000th Catalan number, counting C0 = 1 as the first, modulo 1000000007?',
     lambda: catalan_mod(999))
deep('triples_1e5', 'How many distinct right triangles have integer sides and perimeter at most 100000?',
     lambda: triples_upto(100000))
deep('digits_2_pow_10000', 'What is the sum of the decimal digits of 2 raised to the power 10000?',
     lambda: sum(int(c) for c in str(2 ** 10000)))
deep('prime_1000000', 'What is the 1000000th prime number?', lambda: primes_below(15500000)[999999])
deep('digits_2000f', 'What is the sum of the decimal digits of 2000 factorial?',
     lambda: sum(int(c) for c in str(math.factorial(2000))))
deep('pow_mod_odd', 'What is 7 raised to the power 123456789, modulo 1000000007?',
     lambda: pow(7, 123456789, 1000000007))

# Arbitrary parameters. A model can memorise pi(10^7) or the 100000th prime if those are famous; it cannot
# memorise the 123456th prime or the digit sum of 4321 factorial, because nobody publishes them.
DEEP2 = []


def deep2(name, question, fn):
    DEEP2.append({'id': name, 'question': question, 'truth': fn()})


deep2('prime_123456', 'What is the 123456th prime number (counting 2 as the first)?',
      lambda: primes_below(1700000)[123455])
deep2('digits_prime_54321', 'What is the sum of the decimal digits of the 54321st prime number?',
      lambda: sum(int(c) for c in str(primes_below(700000)[54320])))
deep2('pow_odd_mod_odd', 'What is 3 raised to the power 1234567, modulo 987654321?',
      lambda: pow(3, 1234567, 987654321))
deep2('digits_4321f', 'What is the sum of the decimal digits of 4321 factorial?',
      lambda: sum(int(c) for c in str(math.factorial(4321))))
deep2('prime_77777', 'What is the 77777th prime number?', lambda: primes_below(1000000)[77776])
deep2('catalan_777_mod',
      'What is C777 modulo 1000000007, where C0 = 1 and Cn = binom(2n, n) / (n + 1)?',
      lambda: catalan_mod(777))
deep2('triples_54321', 'How many distinct right triangles have integer sides and perimeter at most 54321?',
      lambda: triples_upto(54321))
deep2('digits_2_pow_12345', 'What is the sum of the decimal digits of 2 raised to the power 12345?',
      lambda: sum(int(c) for c in str(2 ** 12345)))
deep2('digits_3210f', 'What is the sum of the decimal digits of 3210 factorial?',
      lambda: sum(int(c) for c in str(math.factorial(3210))))
deep2('pow_13_mod_1e9_7', 'What is 13 raised to the power 77777777, modulo 1000000009?',
      lambda: pow(13, 77777777, 1000000009))

NULL_SYS = 'You answer factual questions. Reply with one integer and nothing else. No words, no code.'
AGENT_SYS = ('You solve problems by writing Python. Reply with one fenced code block that prints the answer. '
             'No prose outside the block.')


def first_int(text):
    if not text:
        return None
    nums = re.findall(r'-?\d+', text.replace(',', ''))
    return int(nums[-1]) if nums else None


def extract(text):
    m = re.search(r'```(?:python)?\s*(.*?)```', text, re.S)
    return (m.group(1) if m else text).strip()


def run_code(code, timeout=30):
    with tempfile.TemporaryDirectory(prefix='hp-') as td:
        f = Path(td) / 'x.py'
        # big factorials exceed Python's default int-to-str limit; the sandbox needs the same allowance
        f.write_text('import sys\nsys.set_int_max_str_digits(300000)\n' + code)
        try:
            r = subprocess.run([sys.executable, str(f)], cwd=td, capture_output=True, text=True,
                               timeout=timeout)
        except subprocess.TimeoutExpired:
            return None
    return first_int((r.stdout or '').strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cap-usd', type=float, default=0.05)
    ap.add_argument('--set', default='small', choices=('small', 'deep', 'deep2'))
    ap.add_argument('--out', default='/home/vault/work/horizon-pilot.json')
    a = ap.parse_args()

    meter = Meter(a.cap_usd)
    t0 = time.time()
    items = DEEP2 if a.set == 'deep2' else (DEEP if a.set == 'deep' else TASKS)
    rows = {}
    null_ok = agent_ok = 0
    for t in items:
        if meter.usd >= meter.cap:
            break
        # null arm: no tools, no execution
        try:
            guess = first_int(meter.chat(NULL_SYS, t['question'], max_tokens=400, temperature=0.0))
        except Exception:
            guess = None
        # agent arm: write code, execute it, report what it printed
        try:
            code = extract(meter.chat(AGENT_SYS, t['question'], max_tokens=1200, temperature=0.0))
            got = run_code(code)
        except Exception:
            got = None
        n_ok = guess == t['truth']
        a_ok = got == t['truth']
        null_ok += n_ok
        agent_ok += a_ok
        rows[t['id']] = {'truth': t['truth'], 'null_answer': guess, 'agent_answer': got,
                         'null_ok': n_ok, 'agent_ok': a_ok}

    n = len(rows)
    res = {'kind': 'horizon-pilot', 'set': a.set, 'items': n, 'null_correct': null_ok, 'agent_correct': agent_ok,
           'null_acc': round(null_ok / n, 3) if n else 0.0,
           'agent_acc': round(agent_ok / n, 3) if n else 0.0,
           'delta': round((agent_ok - null_ok) / n, 3) if n else 0.0,
           'spend_usd': round(meter.usd, 4), 'minutes': round((time.time() - t0) / 60, 1),
           'results': rows}
    Path(a.out).write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != 'results'}))


if __name__ == '__main__':
    main()
