"""Exact search over guarded maxima of affine upper bounds on the real interval [0,1]."""
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json

ZERO, ONE = Q(0), Q(1)


@dataclass(frozen=True, order=True)
class Line:
    m: Q
    b: Q

    def __call__(self, p):
        return self.m * p + self.b


@dataclass(frozen=True)
class Rule:
    name: str
    lo: Q
    hi: Q
    left_closed: bool
    right_closed: bool
    terms: tuple

    def applies(self, p):
        return ((self.lo < p or (self.left_closed and self.lo == p)) and
                (p < self.hi or (self.right_closed and p == self.hi)))

    def value(self, p):
        return max(line(p) for line in self.terms)


def parse(row):
    name, span, terms = row
    lo, hi = map(Q, span[1:-1].split(','))
    if not (ZERO <= lo <= hi <= ONE and span[0] in '[(' and span[-1] in '])'
            and (lo < hi or (span[0], span[-1]) == ('[', ']')) and terms):
        raise ValueError(row)
    return Rule(name, lo, hi, span[0]=='[', span[-1]==']',
                tuple(Line(Q(m), Q(b)) for m,b in terms))


def load():
    obj = json.loads(Path(__file__).with_name('candidates.json').read_text())
    return tuple(tuple(map(parse, obj[k])) for k in ('original','hypothetical'))


def cells(rules, level=None):
    # Each open cell has fixed applicability and a fixed order of every line.
    cuts = {ZERO, ONE} | {x for r in rules for x in (r.lo,r.hi)}
    lines = {t for r in rules for t in r.terms}
    if level is not None:
        lines.add(Line(ZERO,level))
    for a,b in combinations(lines,2):
        if a.m != b.m:
            p = (b.b-a.b)/(a.m-b.m)
            if ZERO < p < ONE:
                cuts.add(p)
    points = sorted(cuts)
    for i,p in enumerate(points):
        yield p,p,p
        if i+1 < len(points):
            q = points[i+1]
            yield p,(p+q)/2,q


def ceiling(rules):
    """Least uniform ceiling, including unattained one-sided limits. None means a gap."""
    scores = []
    for a,p,b in cells(rules):
        active = [max(r.terms,key=lambda line:line(p)) for r in rules if r.applies(p)]
        if not active:
            return None
        best = min(active,key=lambda line:line(p))
        scores.append(max(best(a),best(b)))
    return max(scores)


def discover(fixed, pool):
    """Find all smallest supplements attaining the best joint ceiling.

    One constraint per cell lists the candidates that can solve it. At each
    step branch on the unsolved constraint with fewest options. No pair budget.
    """
    rules = fixed + pool
    if len(set(r.name for r in rules)) != len(rules):
        raise ValueError('Use distinct names')
    t = ceiling(rules)
    if t is None:
        raise ValueError('Even the full menu leaves part of [0,1] uncovered')
    clauses = {}
    for _, p, _ in cells(rules,t):
        def enough(r):
            return r.applies(p) and r.value(p) <= t
        if not any(map(enough,fixed)):
            options = frozenset(r.name for r in pool if enough(r))
            if not options:
                raise ArithmeticError('Internal coverage error')
            clauses.setdefault(options,p)
    solutions = set()
    best = len(pool)+1
    seen = set()

    def visit(chosen):
        nonlocal best
        if len(chosen)>best or chosen in seen:
            return
        seen.add(chosen)
        todo = [c for c in clauses if c.isdisjoint(chosen)]
        if not todo:
            if len(chosen)<best:
                best = len(chosen)
                solutions.clear()
            solutions.add(tuple(sorted(chosen)))
        elif len(chosen)<best:
            for name in sorted(min(todo,key=lambda c:(len(c),sorted(c)))):
                visit(chosen | {name})
    visit(frozenset())
    return t, sorted(solutions), clauses


def report(fixed,pool):
    t,solutions,clauses = discover(fixed,pool)
    return {
        'best_uniform_ceiling':str(t),
        'smallest_supplements': [list(s) for s in solutions],
        'individual_ceilings_with_fixed_rules': {
            r.name: str(v) if (v:=ceiling(fixed+(r,))) is not None else 'gap' for r in pool},
        'one_witness_per_distinct_requirement': [
            {'p':str(p),'any_one_of':sorted(c)} for c,p in clauses.items()]
    }


if __name__=='__main__':
    original, hypothetical = load()
    print(json.dumps({'original':report((),original),
                      'conditional':report(original,hypothetical)},indent=2))
