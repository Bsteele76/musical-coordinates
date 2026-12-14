-- Root library. Earlier verified modules remain in the build graph.
import MusicalCoordinates.PointsAndDistances
import MusicalCoordinates.PentatonicRotation
import MusicalCoordinates.Addresses
import MusicalCoordinates.ReferenceFrames
import MusicalCoordinates.EfficiencyCosts
import MusicalCoordinates.ChordCensus
import MusicalCoordinates.SemanticEquivalence
import MusicalCoordinates.ExpressiveCompleteness
import MusicalCoordinates.ConstructionPerspectives

import MusicalCoordinates.EqualInformationCosts
import MusicalCoordinates.GeneralChordConstruction
import MusicalCoordinates.CompactConstruction
import MusicalCoordinates.PassageFrames
import MusicalCoordinates.IndependentFrames
import MusicalCoordinates.RealPassageReductions

import MusicalCoordinates.RegisteredEvents

import MusicalCoordinates.PermanentAddressReuse

import MusicalCoordinates.VoiceRelativeReuse

import MusicalCoordinates.LongFormBenchmarks

import MusicalCoordinates.PublishedPolyphony

import MusicalCoordinates.IndependentScores

import MusicalCoordinates.AddressWorkloads

import MusicalCoordinates.ChordGrammar

import MusicalCoordinates.LegacyCodeReview

import MusicalCoordinates.LegacySurfaceGrammar

-- v0.26: evidence-tagged chord semantics and template noninjectivity
import MusicalCoordinates.SemanticRuleBridge

-- v0.27: perspective completeness, continental/ocean steps, and provenance
import MusicalCoordinates.PerspectiveCompleteness

-- v0.28: matched required-information perspective preservation and costs
import MusicalCoordinates.PerspectiveParity

-- v0.29: passive reframing, active transposition, source provenance
import MusicalCoordinates.DualTransformations

-- v0.30: passage sections, independently retained home, and dual transforms
import MusicalCoordinates.PassagePerspective

-- v0.31: fair implicit triads and bounded seven-point modal ranges
import MusicalCoordinates.ModalRangeAndDefaults

-- v0.32: extended stacks, exact chromatic alterations, octave/register independence
import MusicalCoordinates.ExtendedChordConstruction

-- v0.33: authored omissions/doublings, exact MIDI voices and source preservation
import MusicalCoordinates.FullInformationEquivalence

-- v0.34: directed chord modifications, addition/removal, octave replacement, provenance
import MusicalCoordinates.CanonicalChordModifications

-- v0.36: exact finite point-set edit costs and minimum-prefix certificates
import MusicalCoordinates.MinimumChordEncoding

-- v0.37: compound continental distances, chromatic and registered voices
import MusicalCoordinates.ChromaticRegisteredConstruction

-- v0.38: rule-complexity and reference-frame invariants
import MusicalCoordinates.RuleComplexity

-- v0.39: Stage I-A, isolated signed-distance versus inclusive ordinal algebra
import MusicalCoordinates.SinglePlaneDistanceAlgebra

-- v0.40: Stage I-B, isolated permanent point identity and modal relabeling
import MusicalCoordinates.PermanentPointIdentity

-- v0.41: Stage I-C, canonical measurement vocabulary and spelling selection
import MusicalCoordinates.MeasurementSelection

-- v0.42: Stage II-A, isolated bidirectional reference-frame locality
import MusicalCoordinates.ReferenceFrameLocality

-- v0.43: Stage II-B, changing collections and mixed-frame locality
import MusicalCoordinates.CollectionTransitions

-- v0.44: Stage II-C, information preservation and matched communication costs
import MusicalCoordinates.ContextTransmission

-- v0.45: Stage III-A, controlled factorial comparison
import MusicalCoordinates.ArchitectureInteraction

-- v0.46: Stage III-B, shared shortcuts and residual costs
import MusicalCoordinates.SharedShortcutRemedies

-- v0.47: Stage III-C, executable procedure transformation and conditional dominance
import MusicalCoordinates.ArchitecturalDominance

-- v0.48: adversarial audit, shared fusion and adapter counterexamples
import MusicalCoordinates.AdversarialAudit

-- v0.50: compression inventory and residual-overhead ledger
import MusicalCoordinates.CompressionReconciliation

-- v0.51: executable conditional remedies and shared optimization
import MusicalCoordinates.CompressionPortability

-- v0.52: relative musical representations, matched observations and relabeling
import MusicalCoordinates.RelativeRepresentationAudit

-- v0.53: exact modal information and knowledge reuse
import MusicalCoordinates.ModalKnowledgeReuse

-- v0.54: exact chord construction, shared shorthand and figured intervals
import MusicalCoordinates.ChordCompressionAudit

-- v0.55: generalized collection construction and contextual information
import MusicalCoordinates.GeneralizedCollectionConstruction

-- v0.56: instrument geometry, shared context and conditional shortcuts
import MusicalCoordinates.InstrumentGeometryAudit

-- v0.57: remedy selection and explicit knowledge dependencies
import MusicalCoordinates.RemedyKnowledgeAudit

-- v0.58: integrated remedy reconciliation
import MusicalCoordinates.CumulativeReconciliation

-- v0.60: stateful workflow integration and uniform correction
import MusicalCoordinates.WorkflowIntegration

-- v0.62: independent coordinate comparison, spelling-preserving transport
import MusicalCoordinates.IndependentCoordinateComparison

-- v0.63: harmonic-function abstraction and contextual identity
import MusicalCoordinates.HarmonicFunctionAudit

-- v0.64: descriptive knowledge on preserved musical geography
import MusicalCoordinates.DescriptiveKnowledge

-- v0.65: registered passage transformations and observation preservation
import MusicalCoordinates.RepresentativeWorkloads

-- v0.66: curriculum dependency closure and reusable knowledge
import MusicalCoordinates.CurriculumEfficiency

-- v0.69: incremental migration and discounted break-even economics
import MusicalCoordinates.MigrationEconomics

-- v0.70: installed-base access and compatibility thresholds
import MusicalCoordinates.NetworkCompatibility

-- v0.71: prior knowledge transfer and cohort adoption economics
import MusicalCoordinates.CohortEconomics

-- v0.72: exact conversion, ambiguity and verification economics
import MusicalCoordinates.TranslationInteroperability

-- v0.73: shared human/computational semantics and interface integration
import MusicalCoordinates.TechnologyIntegration

-- v0.74: partial adoption and staged migration economics
import MusicalCoordinates.StagedMigration

-- v0.77: generative pitch geometry, independent frames and selective views
import MusicalCoordinates.GenerativeGeometry

-- v0.78: architectural necessity, invariant keys and equivalent encodings
import MusicalCoordinates.ArchitecturalNecessity

-- v0.79: task information sufficiency and finite lower bounds
import MusicalCoordinates.TaskInformationSufficiency

-- v0.80: retained geometry, selective visualization and navigation
import MusicalCoordinates.SelectiveVisualization

import MusicalCoordinates.SharedTaskInformation

-- v0.82: matched workflow strategies and conditional cost thresholds
import MusicalCoordinates.WorkflowStrategyCosts

-- v0.84: dual lattice and full-cycle axes
import MusicalCoordinates.UniversalPitchGeography

-- v0.85: invariant keys, displaced information and transition accounting
import MusicalCoordinates.RepresentationalInvariance

-- v0.86: marginal knowledge acquisition and conditional setup cost
import MusicalCoordinates.KnowledgeAcquisition

-- v0.87: shared prerequisites and conditional compatibility economics
import MusicalCoordinates.CurriculumEconomics

-- v0.88: interdisciplinary kernels and conditional reuse economics
import MusicalCoordinates.InterdisciplinaryOverlap
