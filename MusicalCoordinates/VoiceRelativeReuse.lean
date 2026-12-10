import MusicalCoordinates.RegisteredEvents
import MusicalCoordinates.PermanentAddressReuse
import Lean.Elab.Tactic.Omega

/-!
# v0.18 — voice-relative pitch transport and stable-point reuse

Exact pitch transformations are modeled over Nat. Restricting them to valid
MIDI 0..127 is the Python codec's separately tested responsibility.

The Lean theorems below prove reversibility of signed pitch differences from
an explicitly carried prior pitch, including mixed/interleaved voices, and
preservation of parent-diatonic chord lookup across modal-center changes.
They do not certify the Python text parser, ASCII character benchmarks, or
any psychological learning advantage. An optimized conventional alternative
may use the same signed differences and stable underlying point map.
-/

namespace MusicalCoordinates
namespace V18

inductive PitchToken where
  | seed (pitch : Nat)
  | repeat
  | upward (steps : Nat)
  | downward (steps : Nat)
  deriving Repr, DecidableEq

/-- The first pitch in each voice is fully specified. Later pitches are a
signed difference from the preceding note EVENT of that same voice. -/
def encodeToken (prior : Option Nat) (pitch : Nat) : PitchToken :=
  match prior with
  | none => .seed pitch
  | some old =>
    if pitch = old then .repeat
    else if old ≤ pitch then .upward (pitch - old)
    else .downward (old - pitch)

/-- A downward movement larger than the previous pitch is invalid. -/
def decodeToken (prior : Option Nat) (token : PitchToken) : Option Nat :=
  match prior, token with
  | none, .seed pitch => some pitch
  | some old, .repeat => some old
  | some old, .upward step => some (old + step)
  | some old, .downward step =>
    if step ≤ old then some (old - step) else none
  | _, _ => none

/-- The signed pitch token reconstructs its input, regardless of pitch size
or prior pitch. The zero, up, and down branches are considered separately. -/
theorem decode_encoded_token (prior : Option Nat) (pitch : Nat) :
    decodeToken prior (encodeToken prior pitch) = some pitch := by
  cases prior with
  | none => rfl
  | some old =>
    by_cases heq : pitch = old
    · subst pitch
      simp [encodeToken, decodeToken]
    · by_cases hle : old ≤ pitch
      · simp [encodeToken, heq, hle, decodeToken] <;> omega
      · have hstep : old - pitch ≤ old := Nat.sub_le _ _
        simp [encodeToken, heq, hle, decodeToken, hstep] <;> omega

abbrev VoiceState := Nat → Option Nat

/-- Update a single voice's previous pitch, leaving all other voices intact. -/
def updateVoice (s : VoiceState) (voice pitch : Nat) : VoiceState :=
  fun v => if v = voice then some pitch else s v

theorem update_preserves_other_voice (s : VoiceState) (voice other pitch : Nat)
    (h : other ≠ voice) : updateVoice s voice pitch other = s other := by
  simp [updateVoice, h]

theorem update_sets_voice (s : VoiceState) (voice pitch : Nat) :
    updateVoice s voice pitch voice = some pitch := by
  simp [updateVoice]

/-- Model the exact pitch-and-voice semantic portion of a music stream. -/
def encodeVoices (s : VoiceState) : List (Nat × Nat) → List (Nat × PitchToken)
  | [] => []
  | (voice, pitch) :: rest =>
    (voice, encodeToken (s voice) pitch) ::
      encodeVoices (updateVoice s voice pitch) rest

def decodeVoices (s : VoiceState) : List (Nat × PitchToken) →
    Option (List (Nat × Nat))
  | [] => some []
  | (voice, token) :: rest =>
    (decodeToken (s voice) token).bind (fun pitch =>
      (decodeVoices (updateVoice s voice pitch) rest).map (fun tail =>
        (voice, pitch) :: tail))

/-- Exact recovery holds for ANY finite interleaving of voices. -/
theorem voices_roundtrip (s : VoiceState) (events : List (Nat × Nat)) :
    decodeVoices s (encodeVoices s events) = some events := by
  induction events generalizing s with
  | nil => rfl
  | cons hd tl ih =>
    rcases hd with ⟨voice, pitch⟩
    simp [encodeVoices, decodeVoices, decode_encoded_token, ih]

/-- Pitch transport composes with the registered-note data of v0.16.
Note ID, voice, channel, velocity, and author source tags are already
covered by that version's typed payload theorem. -/
theorem registered_pitch_roundtrip (prior : Option Nat)
    (note : V16.RegisteredNote) :
    decodeToken prior (encodeToken prior note.midiPitch) =
      some note.midiPitch := by
  exact decode_encoded_token prior note.midiPitch

/-- Point-local regular diatonic chord quality is independent of where home
is placed in the same parent collection. -/
theorem stable_point_quality_survives_home_change
    (point oldHome newHome : V17.Point) :
    V17.relativeTriadQuality oldHome (V17.relativeDegree point oldHome) =
      V17.relativeTriadQuality newHome (V17.relativeDegree point newHome) := by
  rw [V17.triad_properties_are_point_invariant]
  rw [V17.triad_properties_are_point_invariant]

/-- A conventional implementation with a shared permanent point dictionary
has identical direct point lookup. We do not claim a unique advantage. -/
theorem optimized_conventional_ties_stable_point (point : V17.Point) :
    V17.optimizedConventionalPointLookup point = V17.triadQuality point := by
  exact V17.optimized_shared_map_ties_permanent_lookup point

end V18
end MusicalCoordinates
