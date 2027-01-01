import Assays.Triad

/- Functions label the vertices. Each edge consumes two functions and returns
   a function. The three vertices see the same argument x. -/
namespace Assays.FunctionReports

abbrev Signal (X : Type) := X → Bool
variable {X : Type}

def compareAt (f g : Signal X) : Signal X :=
  fun x => Triad.edge (f x) (g x)

def reports (a b c : Signal X) : Signal X × Signal X × Signal X :=
  (compareAt a b, compareAt b c, compareAt c a)

private theorem cancel (a b : Bool) : Triad.edge (Triad.edge a b) b = a := by
  cases a <;> cases b <;> rfl

/-- For any two requested edges and any choice of the middle function,
    the endpoints are forced. The third edge has no further freedom. -/
theorem fiber (a b c u v w : Signal X) :
    reports a b c = (u, v, w) ↔
      a = compareAt u b ∧ c = compareAt v b ∧ w = compareAt u v := by
  constructor
  · intro h
    rcases Prod.mk.inj h with ⟨rfl, h'⟩
    rcases Prod.mk.inj h' with ⟨rfl, rfl⟩
    refine ⟨?_, ?_, ?_⟩ <;> funext x <;> simp only [compareAt]
    · exact (cancel _ _).symm
    · cases b x <;> cases c x <;> rfl
    · cases a x <;> cases b x <;> cases c x <;> rfl
  · rintro ⟨rfl, rfl, rfl⟩
    apply Prod.ext
    · funext x
      exact cancel _ _
    apply Prod.ext <;> funext x <;> simp only [reports, compareAt]
    · cases b x <;> cases v x <;> rfl
    · cases u x <;> cases b x <;> cases v x <;> rfl

/-- A common pointwise mask changes no edge. -/
theorem commonMask (a b c h : Signal X) :
    reports (compareAt a h) (compareAt b h) (compareAt c h) = reports a b c := by
  have pair (f g : Signal X) :
      compareAt (compareAt f h) (compareAt g h) = compareAt f g := by
    funext x
    simp only [compareAt]
    cases f x <;> cases g x <;> cases h x <;> rfl
  simp only [reports, pair]

namespace Load

/- For a positive load p/q at A, write the signed currents as
   (q * aCoeff, bNum, cNum) / den. All three drives are bits in volts. -/
def onBit (k : Int) (x : Bool) : Int := if x then k else 0
def den (p q : Int) := 19*p + 37*q
def aCoeff (a b c : Bool) := onBit 19 a - onBit 9 b - onBit 2 c
def bNum (p q : Int) (a b c : Bool) :=
  onBit (14*q + 5*p) b - onBit (9*q) a - onBit (p + q) c
def cNum (p q : Int) (a b c : Bool) :=
  onBit (8*q + 4*p) c - onBit (2*q) a - onBit (p + q) b

/-- Substitute into all three rows after clearing the current denominator
    and cancelling q in (3 + p/q) * (q * aCoeff). -/
theorem rows (p q : Int) (a b c : Bool) :
    let i := aCoeff a b c
    let j := bNum p q a b c
    let k := cNum p q a b c
    (3*q + p)*i + 2*j + k = onBit (den p q) a ∧
    2*(q*i) + 4*j + k = onBit (den p q) b ∧
    q*i + j + 5*k = onBit (den p q) c := by
  cases a <;> cases b <;> cases c <;>
    simp [aCoeff, bNum, cNum, den, onBit] <;> omega

def high (n d : Int) : Bool := decide (2*d < 15*n)

def bc (p q : Int) (a b c : Bool) : Bool :=
  Triad.edge (high (bNum p q a b c) (den p q)) (high (cNum p q a b c) (den p q))

/-- At one ohm the three comparators reproduce the three input bits. -/
theorem baseline (a b c : Bool) :
    (high (aCoeff a b c) (den 1 1), high (bNum 1 1 a b c) (den 1 1),
      high (cNum 1 1 a b c) (den 1 1)) = (a, b, c) := by
  cases a <;> cases b <;> cases c <;> decide

/-- Only the all-high input can change BC. Equality is on the low side
    of the strict current comparator. -/
theorem bcRule (p q : Int) (hp : 0 < p) (hq : 0 < q) (a b c : Bool) :
    bc p q a b c =
      xor (Triad.edge b c) (a && b && c && decide (11*p ≤ 7*q)) := by
  have hc : high (cNum p q a b c) (den p q) = c := by
    cases a <;> cases b <;> cases c <;>
      simp [high, cNum, den, onBit] <;> omega
  unfold bc
  rw [hc]
  by_cases cut : 11*p ≤ 7*q <;> cases a <;> cases b <;> cases c <;>
    simp [high, bNum, den, onBit, Triad.edge, cut] <;> omega

/-- Two BC observations of the same drives suffice to compute their AND. -/
theorem recoverAnd (a b c : Bool) :
    xor (bc 1 1 a b c) (bc 1 2 a b c) = (a && b && c) := by
  cases a <;> cases b <;> cases c <;> decide

/-- Restrict to a common drive function and retain only the BC report. -/
theorem response (p q : Int) (hp : 0 < p) (hq : 0 < q) (h : Signal X) :
    (fun x => bc p q (h x) (h x) (h x)) =
      if 11*p ≤ 7*q then h else fun _ => false := by
  funext x
  rw [bcRule p q hp hq]
  split <;> rename_i cut <;> simp [Triad.edge, cut]

/-- Control with a different observation. At six ohms the A comparator
    is always low. The AB edge reads the free coordinate of `fiber`. -/
def abAtSix (a b c : Bool) : Bool :=
  Triad.edge (high (aCoeff a b c) (den 6 1)) (high (bNum 6 1 a b c) (den 6 1))

theorem reference (a b c : Bool) :
    high (aCoeff a b c) (den 6 1) = false ∧ abAtSix a b c = b := by
  cases a <;> cases b <;> cases c <;> decide

end Load

namespace Count

abbrev Row := Bool × Bool × Bool

/-- Each row gives the three simultaneous voltages at one argument. -/
def inputs : List Row :=
  let bits := [false, true]
  bits.flatMap fun a => bits.flatMap fun b => bits.map fun c => (a, b, c)

/-- Two independently chosen rows give the whole table at false and true. -/
def tables {Y : Type} (observe : Row → Y) : List (Y × Y) :=
  inputs.flatMap fun x => inputs.map fun y => (observe x, observe y)

def original : Row → Row
  | (a, b, c) => (Triad.edge a b, Triad.edge b c, Triad.edge c a)

def augmented (r : Row) : Row × Bool :=
  (original r, Load.bc 1 2 r.1 r.2.1 r.2.2)

def withReference (r : Row) : Row × Bool :=
  (original r, Load.abAtSix r.1 r.2.1 r.2.2)

/-- Count distinct reports and how many have one, two or four preimages. -/
def profile {Y : Type} [BEq Y] (obs : List Y) : Nat × Nat × Nat × Nat :=
  let sizes := obs.eraseDups.map fun y => obs.count y
  (sizes.length, sizes.count 1, sizes.count 2, sizes.count 4)

theorem multiplicities :
    (tables original).length = 64 ∧
    profile (tables id) = (64, 64, 0, 0) ∧
    profile (tables original) = (16, 0, 0, 16) ∧
    profile (tables augmented) = (25, 4, 12, 9) ∧
    profile (tables withReference) = (64, 64, 0, 0) := by
  decide +kernel

end Count

#print axioms fiber
#print axioms commonMask
#print axioms Load.rows
#print axioms Load.baseline
#print axioms Load.bcRule
#print axioms Load.recoverAnd
#print axioms Load.response
#print axioms Load.reference
#print axioms Count.multiplicities

end Assays.FunctionReports
