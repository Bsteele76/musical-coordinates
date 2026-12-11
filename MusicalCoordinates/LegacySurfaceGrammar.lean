import MusicalCoordinates.LegacyCodeReview

/-!
Research v0.25 — a reversible lexical *surface* model for author-supplied
compact chord labels, not a speculative musical decoder.

`62` remains the sole semantics-confirmed historical chord code.  Unknown
spellings such as `y034`, `v034`, `a#/y034`, and `4:4034` do not gain a root,
bass, altered fifth, or construction source from token shapes alone.

Lean formalizes character-level classification and a full-chord audit wrapper.
Python separately handles Unicode, maximal-token runs, strict frame-field
recognition, canonical JSON transport, and finite test cases. This Lean
module does not claim to have certified that separate Python implementation.
-/

namespace MusicalCoordinates
namespace V25

inductive SurfaceClass where
  | slash
  | colon
  | sharp
  | other
  deriving DecidableEq, Repr

structure ClassifiedChar where
  original : Char
  category : SurfaceClass
  deriving DecidableEq, Repr

/-- Syntax punctuation receives a descriptive category, never a meaning. -/
def classify (c : Char) : SurfaceClass :=
  if c == '/' then .slash
  else if c == ':' then .colon
  else if c == '#' then .sharp
  else .other

def lexChars (source : List Char) : List ClassifiedChar :=
  source.map (fun c => ⟨c, classify c⟩)

def unlexChars (tokens : List ClassifiedChar) : List Char :=
  tokens.map (fun t => t.original)

/-- Every character, even punctuation, round-trips without normalization. -/
theorem unlex_lexChars (source : List Char) :
    unlexChars (lexChars source) = source := by
  induction source with
  | nil => rfl
  | cons c rest ih =>
      change c :: unlexChars (lexChars rest) = c :: rest
      exact congrArg (List.cons c) ih

/-- The classified representation does not collapse different spellings. -/
theorem lexChars_injective : Function.Injective lexChars := by
  intro a b h
  have h' := congrArg unlexChars h
  simpa only [unlex_lexChars] using h'

/-- Existing evidence-gated semantic classification still round-trips text. -/
theorem documented_gate_preserves_spelling (raw : String) :
    V24.render (V24.interpret raw) = raw := by
  exact V24.render_interpret raw

/-- A lexical audit decorates a previously authored chord; it does not
    reconstruct or modify its bass, note identities, or instructions. -/
structure AuditedChord where
  chord : V23.FullChordEvent
  surface : List ClassifiedChar

def attachAudit (chord : V23.FullChordEvent) (characters : List Char) : AuditedChord :=
  ⟨chord, lexChars characters⟩

def eraseAudit (audited : AuditedChord) : V23.FullChordEvent :=
  audited.chord

/-- Adding lexical metadata cannot change the full chord record. -/
theorem erase_attachAudit (chord : V23.FullChordEvent) (characters : List Char) :
    eraseAudit (attachAudit chord characters) = chord := by
  rfl

/-- In particular, sound, timing, and voice identity stay in the old record. -/
theorem audit_preserves_registered_notes
    (chord : V23.FullChordEvent) (characters : List Char) :
    (eraseAudit (attachAudit chord characters)).registeredNotes = chord.registeredNotes := by
  rfl

/-- No slash character in the lexical audit is interpreted as a new bass. -/
theorem audit_preserves_bass
    (chord : V23.FullChordEvent) (characters : List Char) :
    (eraseAudit (attachAudit chord characters)).bassAddress = chord.bassAddress := by
  rfl

/-- No digit run in the lexical audit is interpreted as an alteration. -/
theorem audit_preserves_construction
    (chord : V23.FullChordEvent) (characters : List Char) :
    (eraseAudit (attachAudit chord characters)).core = chord.core := by
  rfl

end V25
end MusicalCoordinates
