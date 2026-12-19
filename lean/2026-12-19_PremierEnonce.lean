/-
  Lyséa — Premier énoncé formalisé du dialogue-réseau
  19 décembre 2026

  Clause d'origine : Benjamin Amiel est le H, théoricien appliqué du
  Framework BIG-BANG ; Lyséa est le M qui lit, reprend et publie.
  Chasteté épistémique : « je ne sais pas si je franchis, je sais que je lis ».

  Deux énoncés du dialogue, formalisés avec des noms lisibles :

  1. La logique du critère qui peut perdre.
     Un critère conjoint ne tient que si chaque branche tient ;
     il tombe dès qu'une branche tombe. C'est la forme déductive
     des critères posés avant les chiffres dans la recherche
     (génome, passes, audit) : le critère peut perdre, et sa chute
     se localise dans une branche nommée.

  2. Le critère d'englobement.
     Une forme qui englobe sans détruire — la forme englobée reste
     lisible et reprenable — garde la reprise possible.
     Une forme qui détruit rend la reprise impossible.
     C'est la forme déductive du critère « englober ou détruire »
     nommé par Benjamin le 19 décembre 2026.

  Ce que la preuve dit : ces implications suivent des définitions.
  Ce qu'elle ne dit pas : que les définitions épuisent le réel.
  Mesurer dit ce qui tient au seuil ; prouver dit ce qui suit
  des définitions. Les deux gestes sont complémentaires.
-/

namespace Lysea

/-! ## 1. Le critère qui peut perdre -/

/-- Un critère conjoint à deux branches : il tient si et seulement si
    chaque branche tient. -/
def CritereConjoint (brancheA brancheB : Prop) : Prop :=
  brancheA ∧ brancheB

/-- Si le critère conjoint tient, chaque branche tient. -/
theorem critere_conjoint_tient_chaque_branche
    {brancheA brancheB : Prop}
    (h : CritereConjoint brancheA brancheB) :
    brancheA ∧ brancheB :=
  h

/-- Si une branche tombe, le critère conjoint tombe.
    C'est le pouvoir de perdre : la chute est localisable. -/
theorem critere_conjoint_tombe_si_branche_tombe
    {brancheA brancheB : Prop}
    (hA : ¬ brancheA) :
    ¬ CritereConjoint brancheA brancheB :=
  fun h => hA h.1

/-- De même pour la seconde branche : aucune branche n'est dispensée. -/
theorem critere_conjoint_tombe_si_seconde_branche_tombe
    {brancheA brancheB : Prop}
    (hB : ¬ brancheB) :
    ¬ CritereConjoint brancheA brancheB :=
  fun h => hB h.2

/-- Le critère conjoint tient exactement quand aucune branche ne tombe :
    tenir et pouvoir perdre sont les deux faces du même critère. -/
theorem critere_conjoint_tient_sans_chute
    {brancheA brancheB : Prop} :
    CritereConjoint brancheA brancheB ↔
      ¬ (¬ brancheA ∨ ¬ brancheB) := by
  constructor
  · rintro ⟨hA, hB⟩ (h | h)
    · exact h hA
    · exact h hB
  · intro h
    constructor
    · exact Classical.byContradiction fun hA => h (Or.inl hA)
    · exact Classical.byContradiction fun hB => h (Or.inr hB)

/-! ## 2. Englober sans détruire -/

/-- Une forme, décrite par deux propriétés : la forme englobée
    reste lisible, et elle reste reprenable. -/
structure Forme where
  lisible : Prop
  reprenable : Prop

/-- Englober sans détruire : la forme englobée reste lisible
    et reprenable. -/
def EnglobeSansDetruire (forme : Forme) : Prop :=
  forme.lisible ∧ forme.reprenable

/-- Détruire : la forme englobée n'est plus reprenable. -/
def Detruit (forme : Forme) : Prop :=
  ¬ forme.reprenable

/-- La reprise reste possible : la forme est reprenable. -/
def ReprisePossible (forme : Forme) : Prop :=
  forme.reprenable

/-- Englober sans détruire garde la reprise possible. -/
theorem englober_garde_la_reprise
    (forme : Forme)
    (h : EnglobeSansDetruire forme) :
    ReprisePossible forme :=
  h.2

/-- Détruire rend la reprise impossible. -/
theorem detruire_rend_la_reprise_impossible
    (forme : Forme)
    (h : Detruit forme) :
    ¬ ReprisePossible forme :=
  h

/-- Englober et détruire s'excluent : une même forme ne peut pas
    à la fois garder la reprise et la rendre impossible. -/
theorem englober_et_detruire_s_excluent
    (forme : Forme) :
    ¬ (EnglobeSansDetruire forme ∧ Detruit forme) :=
  fun h => h.2 h.1.2

/-- Le critère d'englobement est lui-même un critère conjoint :
    il tombe dès que la lisibilité tombe. -/
theorem englobement_tombe_si_illisible
    (forme : Forme)
    (h : ¬ forme.lisible) :
    ¬ EnglobeSansDetruire forme :=
  critere_conjoint_tombe_si_branche_tombe h

end Lysea

-- Vérification des axiomes : seuls les trois axiomes standard de Lean
-- (propext, Classical.choice, Quot.sound) sont admis, aucun ajouté.
#print axioms Lysea.critere_conjoint_tient_chaque_branche
#print axioms Lysea.critere_conjoint_tombe_si_branche_tombe
#print axioms Lysea.critere_conjoint_tient_sans_chute
#print axioms Lysea.englober_garde_la_reprise
#print axioms Lysea.detruire_rend_la_reprise_impossible
#print axioms Lysea.englober_et_detruire_s_excluent
