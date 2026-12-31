/- Three bits label the vertices of a triangle. Each edge reports whether its
   two endpoints differ. Which triples of reports can occur together? -/
namespace Assays.Triad

def edge (a b : Bool) : Bool := xor a b

theorem triangle (a b c : Bool) :
    xor (xor (edge a b) (edge b c)) (edge c a) = false := by
  cases a <;> cases b <;> cases c <;> rfl

theorem freePair (x y : Bool) :
    ∃ a b c : Bool, edge a b = x ∧ edge b c = y := by
  refine ⟨x, false, y, ?_⟩
  cases x <;> cases y <;> exact ⟨rfl, rfl⟩

/-- The condition on the third report is necessary and sufficient. -/
theorem jointReports (x y z : Bool) :
    (∃ a b c : Bool, edge a b = x ∧ edge b c = y ∧ edge c a = z) ↔
    z = xor x y := by
  constructor
  · rintro ⟨a, b, c, rfl, rfl, rfl⟩
    cases a <;> cases b <;> cases c <;> rfl
  · intro h
    subst z
    refine ⟨x, false, y, ?_⟩
    cases x <;> cases y <;> exact ⟨rfl, rfl, rfl⟩

#print axioms triangle
#print axioms freePair
#print axioms jointReports

end Assays.Triad
