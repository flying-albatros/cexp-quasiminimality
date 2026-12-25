import CexpQM
import CExp
import Combined
open Lean Elab Command

-- For every theorem/def declared in modules CexpQM.*, CExp.*, Combined.*, print the axioms it uses
-- when they go beyond propext / Classical.choice / Quot.sound, and count totals.
theorem axcheck_selftest : (1 : Nat) = 2 := sorry
#print axioms axcheck_selftest
#eval show CommandElabM Unit from do
  let env ← getEnv
  let std : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  let mut total : Nat := 0
  let mut bad : Nat := 0
  for (n, ci) in env.constants.toList do
    match env.getModuleIdxFor? n with
    | none => pure ()
    | some idx =>
      let m := env.header.moduleNames[idx.toNat]!
      let root := m.getRoot
      if root == `CexpQM || root == `CExp || root == `Combined then
        if n.isInternal then continue
        match ci with
        | .thmInfo _ | .defnInfo _ =>
          total := total + 1
          let axs ← liftCoreM <| Lean.collectAxioms n
          let extra := axs.toList.filter (fun a => !std.contains a)
          if !extra.isEmpty then
            bad := bad + 1
            logInfo m!"{n} ({m}): {extra}"
        | _ => pure ()
  logInfo m!"checked {total} declarations; {bad} use non-standard axioms"

-- The main theorems named in the notes, explicitly:
#print axioms CexpQM.qf_definable_coCount
#print axioms CexpQM.forall_atomic_coCount
#print axioms CexpQM.boxall
#print axioms CexpQM.zeroFree_fibres_finite
#print axioms CexpQM.coCount_of_segment
#print axioms CexpQM.not_tendsto_atTop_of_linear_speed
#print axioms CexpQM.not_tendsto_of_linear_speed_off_separated
#print axioms CexpQM.not_tendsto_of_linear_speed_off_exp_disc
#print axioms CexpQM.not_tendsto_of_linear_speed_off_walls
#print axioms CexpQM.shift_lemma
#print axioms CexpQM.shift_lemma_unique
#print axioms CexpQM.eq_zero_of_algebraic_affine_log
#print axioms CexpQM.exists_expGeneric
#print axioms CexpQM.bounded_of_potential
#print axioms CexpQM.not_tendsto_of_pinned
#print axioms CexpQM.mcG_hasDerivWithinAt_bound
#print axioms CExp.not_minimal
#print axioms CExp.countableOrCocountable_of_isQF
#print axioms CExp.countableOrCocountable_forall_eq
#print axioms CExp.not_quasiminimal_of_definable_reals
#print axioms CExp.not_quasiminimal_of_definable_log
#print axioms CExp.not_quasiminimal_of_injective₂
#print axioms CExp.uncountable_escape_points
#print axioms Combined.lift_exists
#print axioms Combined.proj_compl_subset_of_noEscape
#print axioms Combined.coCount_proj_of_noEscape
