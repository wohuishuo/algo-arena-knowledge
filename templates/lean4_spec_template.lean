/-!
  Lean 4 Specification & Equivalence Skeleton (Zero `sorry` Policy).
  Always audit target theorems with `#print axioms`.
-/

namespace AlgoArenaTemplate

/-- Reference specification: simple, obviously total definition. -/
def specSumPrefix (xs : List Int) : Int :=
  xs.foldl (· + ·) 0

/-- Optimized / tail-recursive candidate. -/
def fastSumAux (acc : Int) : List Int → Int
  | [] => acc
  | x :: rest => fastSumAux (acc + x) rest

theorem fastSumAux_eq_foldl (acc : Int) (xs : List Int) :
    fastSumAux acc xs = xs.foldl (· + ·) acc := by
  induction xs generalizing acc with
  | nil => rfl
  | cons x rest ih =>
    simp [fastSumAux, List.foldl, ih]

theorem fastSum_correct (xs : List Int) :
    fastSumAux 0 xs = specSumPrefix xs :=
  fastSumAux_eq_foldl 0 xs

#print axioms fastSum_correct

end AlgoArenaTemplate
