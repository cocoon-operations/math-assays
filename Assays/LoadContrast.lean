import Assays.FunctionReports

/- We begin with fixed drives, then allow a distinct drive in each trial.
   The first observer sees
   pairwise XORs of comparator bits. Other observers compare signed
   currents from two settings before thresholding. -/
namespace Assays.LoadContrast

open FunctionReports FunctionReports.Load

abbrev Row := Bool × Bool × Bool

def sensors (p q : Int) (x : Row) : Row :=
  let (a,b,c) := x
  (high (q * aCoeff a b c) (den p q),
   high (bNum p q a b c) (den p q),
   high (cNum p q a b c) (den p q))

def edges (x : Row) : Row := Count.original x

def drive (h : Bool) : Row := (h, !h, !h)

def varies (f : Row → Bool) : Prop :=
  ∃ x y, f x ≠ f y

/-- The largest possible numerator is 19q at 100. Equality is low. -/
theorem aVaries (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    varies (fun x => (sensors p q x).1) ↔ 38*p < 211*q := by
  constructor
  · rintro ⟨x,y,h⟩
    apply Int.lt_of_not_ge
    intro bound
    have low (z : Row) : (sensors p q z).1 = false := by
      rcases z with ⟨a,b,c⟩
      cases a <;> cases b <;> cases c <;>
        simp [sensors, high, den, aCoeff, onBit] <;> omega
    exact h ((low x).trans (low y).symm)
  · intro bound
    refine ⟨(true,false,false), (false,false,false), ?_⟩
    simp [sensors, high, den, aCoeff, onBit] <;> omega

/-- All three edges lose the same arbitrary bit at every active load. -/
theorem hidden (p q : Int) (hp : 0 < p) (hq : 0 < q)
    (live : 38*p < 211*q) (h : Bool) :
    edges (sensors p q (drive h)) = (true,false,true) := by
  have row : sensors p q (drive h) = drive h := by
    cases h <;> simp [drive, sensors, high, onBit, aCoeff, bNum, cNum, den] <;> omega
  rw [row]
  cases h <;> rfl

/-- The family can encode an arbitrary hidden function of any input type.
    The load is allowed to depend on the argument. -/
theorem hiddenFunction {X : Type} (h : Signal X) (p q : X → Int)
    (hp : ∀ x, 0 < p x) (hq : ∀ x, 0 < q x)
    (live : ∀ x, 38*p x < 211*q x) :
    (fun x => edges (sensors (p x) (q x) (drive (h x)))) =
    (fun _ => (true,false,true)) := by
  funext x
  exact hidden _ _ (hp x) (hq x) (live x) _

/-- Whether or not A varies, the BC edge cannot separate this family. -/
theorem bcHidden (p q : Int) (hp : 0 < p) (hq : 0 < q) (h : Bool) :
    bc p q h (!h) (!h) = false := by
  rw [bcRule p q hp hq]
  cases h <;> rfl

/-- The relaxation that makes A constant turns AB into a reference. -/
theorem referenceRange (p q : Int) (hq : 0 < q)
    (bound : 211*q ≤ 38*p) (a b c : Bool) :
    sensors p q (a,b,c) = (false,b,c) := by
  cases a <;> cases b <;> cases c <;>
    simp [sensors, high, onBit, aCoeff, bNum, cNum, den] <;> omega

/-- B current at u/v minus B current at p/q, after clearing denominators.
    The factors u*q-p*v and aCoeff respectively encode load and drive. -/
theorem twoLoads (p q u v : Int) (a b c : Bool) :
    bNum u v a b c * den p q - bNum p q a b c * den u v =
    9 * (u*q-p*v) * aCoeff a b c := by
  cases a <;> cases b <;> cases c <;> simp [aCoeff, bNum, den, onBit] <;> grind

/-- This numerator over 4200 is B's current at 2 ohms minus B's
    current at 1 ohm. These are the original circuit equations. -/
def delta (x : Row) : Int :=
  let (a,b,c) := x
  den 1 1 * bNum 2 1 a b c - den 2 1 * bNum 1 1 a b c

theorem contrast (a b c : Bool) :
    delta (a,b,c) = 9 * aCoeff a b c ∧ den 1 1 * den 2 1 = 4200 := by
  cases a <;> cases b <;> cases c <;> decide

def readA (x : Row) : Bool := decide (36 < delta x)

/-- The threshold 36/4200 has a minimum separation of 36/4200 ampere. -/
theorem margin (a b c : Bool) :
    readA (a,b,c) = a ∧
    (if a then 72 ≤ delta (a,b,c) else delta (a,b,c) ≤ 0) := by
  cases a <;> cases b <;> cases c <;> decide

def decode (d : Bool) (e : Row) : Row :=
  (d, Triad.edge d e.1, Triad.edge d e.2.2)

theorem recover (a b c : Bool) :
    decode (readA (a,b,c)) (edges (a,b,c)) = (a,b,c) := by
  cases a <;> cases b <;> cases c <;> decide

/-- The unquantized B-current difference even separates all eight rows.
    The minimum gap of 18/4200 is attained at 000 and 001. -/
theorem separation (x y : Row) :
    x = y ∨ delta x + 18 ≤ delta y ∨ delta y + 18 ≤ delta x := by
  rcases x with ⟨a,b,c⟩
  rcases y with ⟨d,e,f⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem tight : delta (false,false,false) = delta (false,false,true) + 18 := by
  decide

/-- A downstream mapping of the entire family of edge reports can never
    separate any two functions in the hidden family. -/
theorem downstream {X Y : Type} (h k : Signal X)
    (p q : X → Int) (hp : ∀ x, 0 < p x) (hq : ∀ x, 0 < q x)
    (live : ∀ x, 38*p x < 211*q x) (f : (X → Row) → Y) :
    f (fun x => edges (sensors (p x) (q x) (drive (h x)))) =
    f (fun x => edges (sensors (p x) (q x) (drive (k x)))) := by
  exact congrArg f ((hiddenFunction h p q hp hq live).trans
    (hiddenFunction k p q hp hq live).symm)

/-- A two-load observation gives an operation on functions at the vertices. -/
theorem readFunction {X : Type} (a b c : Signal X) :
    (fun x => readA (a x,b x,c x)) = a := by
  funext x
  exact (margin _ _ _).1

/-- Baseline control. A single unquantized B current, in units of 1/56 A,
    already distinguishes the rows if its absolute offset is known. -/
theorem directB (x y : Row)
    (h : bNum 1 1 x.1 x.2.1 x.2.2 = bNum 1 1 y.1 y.2.1 y.2.2) : x = y := by
  rcases x with ⟨a,b,c⟩
  rcases y with ⟨d,e,f⟩
  revert h
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

/-- Offsets added equally to the two current readings cancel, in any
    common integer scale. -/
theorem cancelOffset (x y offset : Int) :
    (x + offset) - (y + offset) = x - y := by omega

/-- A physical difference at the two retained ports, before thresholding. -/
def relativeNum (p q : Int) (x : Row) : Int :=
  let (a,b,c) := x
  bNum p q a b c - cNum p q a b c

theorem twoPort (p q u v : Int) (a b c : Bool) :
    relativeNum u v (a,b,c) * den p q - relativeNum p q (a,b,c) * den u v =
      7 * (u*q-p*v) * aCoeff a b c := by
  cases a <;> cases b <;> cases c <;>
    simp [relativeNum, aCoeff, bNum, cNum, den, onBit] <;> grind

/-- Units of 1/4200 A. Both B and C use the same loads in both trials. -/
def change (x : Row) : Int :=
  relativeNum 2 1 x * den 1 1 - relativeNum 1 1 x * den 2 1

def bit (x : Row) : Bool := decide (28 < change x)

theorem sameBC (a b c : Bool) : bc 1 1 a b c = bc 2 1 a b c := by
  cases a <;> cases b <;> cases c <;> decide

theorem relativeMargin (a b c : Bool) :
    bit (a,b,c) = a ∧
    (if a then 56 ≤ change (a,b,c) else change (a,b,c) ≤ 0) := by
  cases a <;> cases b <;> cases c <;> decide

theorem relativeFunction {X : Type} (a b c : Signal X) :
    (fun x => bit (a x,b x,c x)) = a := by
  funext x
  exact (relativeMargin _ _ _).1

theorem relativeRecover (a b c : Bool) :
    decode (bit (a,b,c)) (edges (a,b,c)) = (a,b,c) := by
  cases a <;> cases b <;> cases c <;> decide

/-- Each port has its own stable offset. Each trial can have a different
    offset shared by both ports. All currents in one common integer scale. -/
theorem cancelBoth (b₁ b₂ c₁ c₂ u v w₁ w₂ : Int) :
    ((b₂ + u + w₂) - (c₂ + v + w₂)) - ((b₁ + u + w₁) - (c₁ + v + w₁)) =
    (b₂ - c₂) - (b₁ - c₁) := by omega

/-- A false positive for the two-trial rule if the B drive changes. -/
theorem changedInput :
    relativeNum 2 1 (false,true,false) * den 1 1 -
      relativeNum 1 1 (false,false,false) * den 2 1 > 28 := by decide

/-- Measurement rows are ordered B1,C1,B2,C2, in a common unit. -/
abbrev Sample := Int × Int × Int × Int

def diff (z : Sample) : Int :=
  (z.2.2.1 - z.2.2.2) - (z.1 - z.2.1)

def shift (z : Sample) (u v w t : Int) : Sample :=
  (z.1 + u + w, z.2.1 + v + w, z.2.2.1 + u + t, z.2.2.2 + v + t)

/-- Two samples share a contrast exactly when the allowed offsets
    can turn one into the other. -/
theorem sameContrast (x y : Sample) :
    diff x = diff y ↔ ∃ u v w t, shift x u v w t = y := by
  rcases x with ⟨a,b,c,d⟩
  rcases y with ⟨e,f,g,h⟩
  constructor
  · intro eq
    refine ⟨e-a,f-b,0,g-c-(e-a),?_⟩
    simp only [diff] at eq
    simp [shift] <;> omega
  · rintro ⟨u,v,w,t,eq⟩
    rw [← eq]
    exact (cancelBoth a c b d u v w t).symm

/-- Even nonlinear offset-invariant functions must factor through diff. -/
theorem factor {Y : Type} (f : Sample → Y)
    (stable : ∀ z u v w t, f (shift z u v w t) = f z) :
    ∃ g : Int → Y, ∀ z, f z = g (diff z) := by
  refine ⟨fun n => f (0,0,n,0), ?_⟩
  intro z
  obtain ⟨u,v,w,t,eq⟩ := (sameContrast z (0,0,diff z,0)).mp (by simp [diff])
  exact (stable z u v w t).symm.trans (congrArg f eq)

/-- The four ideal measurements in the same scale as change. -/
def sample (x : Row) : Sample :=
  let (a,b,c) := x
  (den 2 1 * bNum 1 1 a b c, den 2 1 * cNum 1 1 a b c,
   den 1 1 * bNum 2 1 a b c, den 1 1 * cNum 2 1 a b c)

theorem sampleChange (x : Row) : diff (sample x) = change x := by
  rcases x with ⟨a,b,c⟩
  cases a <;> cases b <;> cases c <;> decide

theorem observedFunction {X : Type} (a b c : Signal X) (u v w t : X → Int) :
    (fun x => decide (28 < diff (shift (sample (a x,b x,c x)) (u x) (v x) (w x) (t x)))) = a := by
  funext x
  have e := (sameContrast (sample (a x,b x,c x))
    (shift (sample (a x,b x,c x)) (u x) (v x) (w x) (t x))).mpr
      ⟨u x,v x,w x,t x,rfl⟩
  rw [← e, sampleChange]
  exact (relativeMargin _ _ _).1

/-- The eight contrasts differ by at least 14 units of 1/4200 A. -/
theorem changeSeparation (x y : Row) :
    x = y ∨ change x + 14 ≤ change y ∨ change y + 14 ≤ change x := by
  rcases x with ⟨a,b,c⟩
  rcases y with ⟨d,e,f⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem changeTight :
    change (false,false,false) = change (false,false,true) + 14 := by decide

/-- Even the full row is determined if the contrast itself is retained. -/
theorem offsetRecovery (x y : Row) (u v w t u' v' w' t' : Int)
    (e : diff (shift (sample x) u v w t) = diff (shift (sample y) u' v' w' t')) : x = y := by
  have a := (sameContrast (sample x) _).mpr
    (show ∃ i j k l, shift (sample x) i j k l = shift (sample x) u v w t from ⟨u,v,w,t,rfl⟩)
  have b := (sameContrast (sample y) _).mpr
    (show ∃ i j k l, shift (sample y) i j k l = shift (sample y) u' v' w' t' from ⟨u',v',w',t',rfl⟩)
  have h := a.trans (e.trans b.symm)
  rw [sampleChange, sampleChange] at h
  rcases changeSeparation x y with eq | lt | gt
  · exact eq
  · omega
  · omega

/-- Forget one component of the sample and every pair of outcomes
    can be matched by an allowed shift. The surviving entries must be
    matched in their original positions. -/
inductive Missing where
  | b1 | c1 | b2 | c2

def retain (m : Missing) (z : Sample) : Int × Int × Int :=
  let (a,b,c,d) := z
  match m with
  | .b1 => (b,c,d)
  | .c1 => (a,c,d)
  | .b2 => (a,b,d)
  | .c2 => (a,b,c)

theorem missingOne (m : Missing) (x y : Sample) :
    ∃ u v w t, retain m (shift x u v w t) = retain m y := by
  rcases x with ⟨a,b,c,d⟩
  rcases y with ⟨e,f,g,h⟩
  cases m
  · refine ⟨g-c,h-d,f-b-(h-d),0,?_⟩ <;> simp [retain, shift] <;> omega
  · refine ⟨g-c,h-d,e-a-(g-c),0,?_⟩ <;> simp [retain, shift] <;> omega
  · refine ⟨e-a,f-b,0,h-d-(f-b),?_⟩ <;> simp [retain, shift] <;> omega
  · refine ⟨e-a,f-b,0,g-c-(e-a),?_⟩ <;> simp [retain, shift] <;> omega


/-- With one fixed position omitted, every invariant on the remaining
    entries has the same value for every underlying sample. -/
theorem threeConstant {Y : Type} (m : Missing) (f : Int × Int × Int → Y)
    (stable : ∀ z u v w t, f (retain m (shift z u v w t)) = f (retain m z))
    (x y : Sample) : f (retain m x) = f (retain m y) := by
  obtain ⟨u,v,w,t,e⟩ := missingOne m x y
  exact (stable x u v w t).symm.trans (congrArg f e)

/-- Error is measured after the four readings have been combined.
    The unit is 1/4200 A. -/
theorem robust (a b c : Bool) (err : Int) (lo : -28 < err) (hi : err < 28) :
    decide (28 < change (a,b,c) + err) = a := by
  have h := (relativeMargin a b c).2
  cases a <;> simp at h ⊢ <;> omega

/-- At the boundary, the strict comparison rejects row 111. -/
theorem boundary : decide (28 < change (true,true,true) - 28) = false := by decide

/-- With less than half a gap of error, two different drive rows
    cannot have a common measured contrast. -/
theorem uniqueNear (x y : Row) (z : Int)
    (hx : -7 < z - change x ∧ z - change x < 7)
    (hy : -7 < z - change y ∧ z - change y < 7) : x = y := by
  rcases changeSeparation x y with e | lt | gt
  · exact e
  · omega
  · omega

theorem tie : change (false,false,false) - 7 = change (false,false,true) + 7 := by decide

/-- Hold the load choices fixed but allow a different drive in each trial.
    Here the first load is 1 ohm and the second 2 ohms. -/
def mixed (x y : Row) : Int :=
  relativeNum 2 1 y * den 1 1 - relativeNum 1 1 x * den 2 1

/-- The first trial cannot distinguish 000 from 111 at 1 ohm. -/
theorem undetected (y : Row) :
    mixed (false,false,false) y = mixed (true,true,true) y := by
  rfl

/-- Change the first load to 1/2 ohm. The two denominators are 93
    and 75. Units here and below are 1/6975 A. -/
def pairSample (x y : Row) : Sample :=
  let (a,b,c) := x
  let (d,e,f) := y
  (den 2 1 * bNum 1 2 a b c, den 2 1 * cNum 1 2 a b c,
   den 1 2 * bNum 2 1 d e f, den 1 2 * cNum 2 1 d e f)

def pairValue (x y : Row) : Int :=
  93 * relativeNum 2 1 y - 75 * relativeNum 1 2 x

theorem pairFormula (x y : Row) : diff (pairSample x y) = pairValue x y := by
  rcases x with ⟨a,b,c⟩
  rcases y with ⟨d,e,f⟩
  simp [diff, pairSample, pairValue, relativeNum, den] <;> omega

/-- The residue modulo 31 determines the first drive whenever two
    pair values agree. The 1/2 ohm numerators have distinct residues. -/
theorem firstResidues (x y : Row)
    (h : relativeNum 1 2 x % 31 = relativeNum 1 2 y % 31) : x = y := by
  rcases x with ⟨a,b,c⟩
  rcases y with ⟨d,e,f⟩
  revert h
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem secondDistinct (x y : Row)
    (h : relativeNum 2 1 x = relativeNum 2 1 y) : x = y := by
  rcases x with ⟨a,b,c⟩
  rcases y with ⟨d,e,f⟩
  revert h
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem orderedPair (x y x' y' : Row) (e : pairValue x y = pairValue x' y') :
    x = x' ∧ y = y' := by
  unfold pairValue at e
  have k : relativeNum 1 2 x - relativeNum 1 2 x' =
      31 * ((relativeNum 2 1 y - relativeNum 2 1 y') / 25) := by omega
  have hx : x = x' := firstResidues _ _ (by omega)
  subst x'
  exact ⟨rfl, secondDistinct _ _ (by omega)⟩

theorem pairWithOffsets (x y x' y' : Row) (u v w t u' v' w' t' : Int)
    (e : diff (shift (pairSample x y) u v w t) =
         diff (shift (pairSample x' y') u' v' w' t')) :
    x = x' ∧ y = y' := by
  have a := (sameContrast (pairSample x y) _).mpr
    (show ∃ i j k l, shift (pairSample x y) i j k l = shift (pairSample x y) u v w t from
      ⟨u,v,w,t,rfl⟩)
  have b := (sameContrast (pairSample x' y') _).mpr
    (show ∃ i j k l, shift (pairSample x' y') i j k l = shift (pairSample x' y') u' v' w' t' from
      ⟨u',v',w',t',rfl⟩)
  have h := a.trans (e.trans b.symm)
  rw [pairFormula, pairFormula] at h
  exact orderedPair _ _ _ _ h

/-- The contrast table identifies both triples of functions pointwise.
    Neither triple is required to be the same across trials. -/
theorem functionPair {X : Type} (f g f' g' : X → Row)
    (h : ∀ x, pairValue (f x) (g x) = pairValue (f' x) (g' x)) :
    f = f' ∧ g = g' := by
  exact ⟨funext (fun x => (orderedPair _ _ _ _ (h x)).1),
         funext (fun x => (orderedPair _ _ _ _ (h x)).2)⟩

#print axioms functionPair
#print axioms undetected
#print axioms pairFormula
#print axioms firstResidues
#print axioms secondDistinct
#print axioms orderedPair
#print axioms pairWithOffsets

#print axioms aVaries
#print axioms hidden
#print axioms hiddenFunction
#print axioms bcHidden
#print axioms referenceRange
#print axioms twoLoads
#print axioms contrast
#print axioms margin
#print axioms recover
#print axioms separation
#print axioms tight

#print axioms downstream
#print axioms readFunction
#print axioms directB
#print axioms cancelOffset

#print axioms twoPort
#print axioms sameBC
#print axioms relativeMargin
#print axioms relativeFunction
#print axioms relativeRecover
#print axioms cancelBoth
#print axioms changedInput

#print axioms sameContrast
#print axioms factor
#print axioms sampleChange
#print axioms observedFunction

#print axioms changeSeparation
#print axioms changeTight
#print axioms offsetRecovery
#print axioms missingOne

#print axioms threeConstant
#print axioms robust
#print axioms boundary
#print axioms uniqueNear
#print axioms tie

end Assays.LoadContrast
