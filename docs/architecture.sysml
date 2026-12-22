// SysML v2 architecture model of the Req2SysML agent itself.
// Validated in CI with the same OMG SysML v2 Pilot Implementation used by the tool
// (tests/integration/test_pilot_validator.py::test_architecture_model_of_req2sysml_is_valid).
package Req2SysMLArchitecture {
    private import ScalarValues::*;

    // ------------------------------------------------------------------ items
    item def RequirementsDocument;
    item def SourceDocument;
    item def RequirementSet;
    item def Architecture;
    item def SysMLModelText;
    item def ValidationResult;
    item def RepairRequest;
    item def TraceabilityMatrix;
    item def LLMRequest;
    item def LLMResponse;
    item def ParseRequest;

    // ------------------------------------------------------------------ ports
    port def DocumentPort { out item document : SourceDocument; }
    port def RequirementsPort { out item requirements : RequirementSet; }
    port def ArchitecturePort { out item architecture : Architecture; }
    port def ModelPort { out item model : SysMLModelText; }
    port def ValidationPort { out item result : ValidationResult; }
    port def TracePort { out item matrix : TraceabilityMatrix; }
    port def LLMPort {
        out item request : LLMRequest;
        in item response : LLMResponse;
    }
    port def ParserPort {
        out item request : ParseRequest;
        in item result : ValidationResult;
    }

    // ------------------------------------------------------------- components
    part def DocumentIngestor {
        doc /* Stage 1: TXT, Markdown, PDF and DOCX loading with source locations. */
        port documentOut : DocumentPort;
        attribute supportedFormats : Integer = 4;
    }
    part def RequirementExtractor {
        doc /* Stage 2: schema-validated LLM extraction plus deterministic source checks. */
        port documentIn : ~DocumentPort;
        port requirementsOut : RequirementsPort;
        port llm : LLMPort;
    }
    part def RequirementClassifier {
        doc /* Functional / non-functional classification pass. */
        port requirementsIn : ~RequirementsPort;
        port requirementsOut : RequirementsPort;
        port llm : LLMPort;
    }
    part def ArchitectureGenerator {
        doc /* Stage 3: requirement-driven logical architecture with assumptions log. */
        port requirementsIn : ~RequirementsPort;
        port architectureOut : ArchitecturePort;
        port llm : LLMPort;
    }
    part def SysMLGenerator {
        doc /* Stage 4: SysML v2 textual model generation (pipeline and single-shot). */
        port architectureIn : ~ArchitecturePort;
        port modelOut : ModelPort;
        port llm : LLMPort;
    }
    part def PilotValidator {
        doc /* Stage 5: client of the Java bridge around the OMG SysML v2 Pilot Implementation. */
        port modelIn : ~ModelPort;
        port validationOut : ValidationPort;
        port parser : ParserPort;
        attribute timeoutSeconds : Real = 120.0;
    }
    part def PilotImplementationBridge {
        doc /* Req2SysMLBridge.java: Xtext parser, validator and semantic-model export (JVM process). */
        port parser : ~ParserPort;
    }
    part def RepairLoop {
        doc /* Stage 6: parser-driven targeted repair with stop criteria. */
        port validationIn : ~ValidationPort;
        port modelOut : ModelPort;
        port llm : LLMPort;
        attribute maxRepairs : Integer = 5;
        attribute repeatedErrorPatience : Integer = 2;
    }
    part def TraceabilityAnalyzer {
        doc /* Stage 7: traceability on the parsed semantic model; RTM export. */
        port validationIn : ~ValidationPort;
        port matrixOut : TracePort;
    }
    part def LLMProvider {
        doc /* Provider-independent client: Anthropic, OpenAI-compatible, Claude CLI, mock. */
        port llm : ~LLMPort;
    }
    part def RunStateStore {
        doc /* Persists state.json, prompts, responses, model versions and diagnostics. */
    }
    part def Orchestrator {
        doc /* Explicit state machine: ingest, extract, classify, architect, generate, validate, repair, trace, report. */
        attribute strategyCount : Integer = 3;
    }

    part def Req2SysMLAgent {
        part orchestrator : Orchestrator;
        part ingestor : DocumentIngestor;
        part extractor : RequirementExtractor;
        part classifier : RequirementClassifier;
        part architect : ArchitectureGenerator;
        part generator : SysMLGenerator;
        part validator : PilotValidator;
        part bridge : PilotImplementationBridge;
        part repairLoop : RepairLoop;
        part tracer : TraceabilityAnalyzer;
        part llmProvider : LLMProvider;
        part stateStore : RunStateStore;

        connect ingestor.documentOut to extractor.documentIn;
        connect extractor.requirementsOut to classifier.requirementsIn;
        connect classifier.requirementsOut to architect.requirementsIn;
        connect architect.architectureOut to generator.architectureIn;
        connect generator.modelOut to validator.modelIn;
        connect validator.parser to bridge.parser;
        connect validator.validationOut to repairLoop.validationIn;
        connect repairLoop.modelOut to validator.modelIn;
        connect validator.validationOut to tracer.validationIn;
        connect extractor.llm to llmProvider.llm;
        connect classifier.llm to llmProvider.llm;
        connect architect.llm to llmProvider.llm;
        connect generator.llm to llmProvider.llm;
        connect repairLoop.llm to llmProvider.llm;
    }

    part req2sysml : Req2SysMLAgent;

    // ----------------------------------------------------------- requirements
    requirement <'AG-01'> multiFormatIngestion {
        doc /* The agent shall ingest TXT, Markdown, PDF (text layer) and DOCX documents and keep source locations. */
    }
    requirement <'AG-02'> structuredExtraction {
        doc /* The agent shall extract requirements into a validated schema without inventing constraints. */
    }
    requirement <'AG-03'> classification {
        doc /* The agent shall classify requirements as functional or non-functional with a subtype. */
    }
    requirement <'AG-04'> architectureProposal {
        doc /* The agent shall propose a requirement-driven architecture and record its assumptions. */
    }
    requirement <'AG-05'> sysmlGeneration {
        doc /* The agent shall generate SysML v2 textual models that preserve requirement identifiers. */
    }
    requirement <'AG-06'> realValidation {
        doc /* The agent shall validate models with a real SysML v2 parser and report structured diagnostics. */
    }
    requirement <'AG-07'> boundedRepair {
        doc /* The agent shall repair invalid models iteratively, stopping after at most a configurable number of attempts. */
        subject repairer : RepairLoop;
        attribute limit : Integer = 5;
        require constraint { repairer.maxRepairs <= limit }
    }
    requirement <'AG-08'> traceability {
        doc /* The agent shall analyse satisfaction and verification traceability on the parsed model. */
    }
    requirement <'AG-09'> providerIndependence {
        doc /* The agent shall support at least two configurable LLM providers. */
    }
    requirement <'AG-10'> reproducibility {
        doc /* The agent shall persist every prompt, response, model version and diagnostic of a run. */
    }

    satisfy multiFormatIngestion by req2sysml.ingestor;
    satisfy structuredExtraction by req2sysml.extractor;
    satisfy classification by req2sysml.classifier;
    satisfy architectureProposal by req2sysml.architect;
    satisfy sysmlGeneration by req2sysml.generator;
    satisfy realValidation by req2sysml.validator;
    satisfy realValidation by req2sysml.bridge;
    satisfy boundedRepair by req2sysml.repairLoop;
    satisfy traceability by req2sysml.tracer;
    satisfy providerIndependence by req2sysml.llmProvider;
    satisfy reproducibility by req2sysml.stateStore;

    // ----------------------------------------------------------- verification
    verification ingestionTests {
        doc /* tests/unit/test_ingestion.py */
        subject agent : Req2SysMLAgent;
        objective { verify multiFormatIngestion; }
    }
    verification pipelineStageTests {
        doc /* tests/unit/test_extraction_classification_architecture.py */
        subject agent : Req2SysMLAgent;
        objective {
            verify structuredExtraction;
            verify classification;
            verify architectureProposal;
            verify providerIndependence;
        }
    }
    verification parserIntegrationTests {
        doc /* tests/integration/test_pilot_validator.py */
        subject agent : Req2SysMLAgent;
        objective { verify realValidation; }
    }
    verification repairLoopTests {
        doc /* tests/unit/test_repair_loop.py */
        subject agent : Req2SysMLAgent;
        objective { verify boundedRepair; }
    }
    verification endToEndTests {
        doc /* tests/integration/test_e2e_smart_classroom.py */
        subject agent : Req2SysMLAgent;
        objective {
            verify sysmlGeneration;
            verify traceability;
            verify reproducibility;
        }
    }
}
