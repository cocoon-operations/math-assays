import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from dataclasses import replace
from itertools import combinations
from random import Random
from search import Q, cells, parse, load, ceiling, discover
from proofs import generate, strict_variant, witness

base,extras = load()
pair = tuple(r for r in extras if r.name in ('C2','C5'))


class Test(unittest.TestCase):
    def test_proof_source(self):
        # Compare generated text. Lean checks the statements separately.
        with redirect_stdout(StringIO()) as output:
            generate()
        self.assertEqual(output.getvalue(),
                         Path(__file__).with_name("Replay.lean").read_text(encoding="utf-8"))

    def test_existing(self):
        self.assertEqual(discover((),base)[:2], (Q(13,82),[('M3','M5')]))
        self.assertEqual(witness(base,Q(13,82),False),(Q(28,41),Q(13,82)))

    def test_zero_individual_gain(self):
        for r in pair:
            rules = base+(r,)
            self.assertEqual(ceiling(rules), Q(13,82))
            # No point attains the supremum. Check every cell against the level.
            for _,p,_ in cells(rules,Q(13,82)):
                self.assertLess(min(k.value(p) for k in rules if k.applies(p)),Q(13,82))
        self.assertEqual(discover(base,extras)[:2],(Q(3,20),[('C2','C5')]))
        self.assertEqual(min(ceiling(base+(r,)) for r in extras),Q(5,32))

    def test_two_witnesses(self):
        for p,name in [(Q(17,25),'C5'),(Q(137,200),'C2')]:
            self.assertEqual([r.name for r in base+extras if r.applies(p)
                              and r.value(p)<=Q(3,20)],[name])

    def test_single_point(self):
        changed=strict_variant(extras,('C2','C5'))
        self.assertEqual(discover(base,changed)[:2],(Q(5,32),[('C4',)]))
        rules=base+changed
        failed=[(a,b) for a,p,b in cells(rules,Q(3,20))
                if all(not r.applies(p) or r.value(p)>Q(3,20) for r in rules)]
        self.assertEqual(failed,[(Q(28,41),Q(28,41))])
        for name in ('C2','C5'):
            self.assertEqual(ceiling(base+strict_variant(extras,(name,))),Q(3,20))

    def test_no_pair_assumption(self):
        triple=tuple(parse([n,span,[['0','1/9']]]) for n,span in
                     [('X','[0,1/2)'),('Y','(1/2,1]'),('Z','[1/2,1/2]')])
        self.assertEqual(discover((),triple)[:2],(Q(1,9),[('X','Y','Z')]))
        with self.assertRaises(ValueError):
            discover((),triple[:2])
        self.assertEqual(discover(triple,())[:2],(Q(1,9),[()]))

    def test_renaming(self):
        rng=Random(234)
        for _ in range(15):
            shuffled=rng.sample(extras,len(extras))
            renamed=tuple(replace(r,name='N'+str(i)) for i,r in enumerate(shuffled))
            self.assertEqual(discover(base,renamed)[:2],
                (Q(3,20),[tuple(r.name for r,s in zip(renamed,shuffled) if s in pair)]))

    def test_exhaustive_crosscheck(self):
        # Independently enumerate subsets. Use the same exact ceiling evaluator.
        for fixed,pool in [((),base),(base,extras),(base,strict_variant(extras,('C2','C5'))),
                           (base,pair+(replace(pair[0],name='Clone'),))]:
            t,solutions,_=discover(fixed,pool)
            options=[(ceiling(fixed+x),tuple(sorted(r.name for r in x)))
                     for size in range(len(pool)+1) for x in combinations(pool,size)]
            score=min((v,len(names)) for v,names in options if v is not None)
            self.assertEqual((t,len(solutions[0])),score)
            self.assertEqual(solutions,sorted(names for v,names in options if (v,len(names))==score))

if __name__=='__main__':
    unittest.main()
