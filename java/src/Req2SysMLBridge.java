// SPDX-License-Identifier: MIT
//
// Req2SysMLBridge: a thin, headless bridge around the official OMG SysML v2
// Pilot Implementation (org.omg.sysml.interactive.SysMLInteractive).
//
// It parses SysML v2 text with the real Xtext grammar, runs the pilot
// implementation's full validator (syntax, linking/name resolution and
// semantic checks), and exports a compact JSON view of the resulting semantic
// model (requirements, parts, satisfy and verify relationships) so the Python
// side can perform traceability analysis on the parsed model instead of text.
//
// Usage:
//   java -cp <kernel-all.jar>:<classes> Req2SysMLBridge --library <sysml.library> FILE...
//   java -cp <kernel-all.jar>:<classes> Req2SysMLBridge --library <sysml.library> --server
//
// Server mode reads one JSON object per line from stdin:
//   {"id": "...", "text": "<sysml source>"}   or   {"id": "...", "path": "/abs/file.sysml"}
// and writes one JSON result per line to stdout. A line {"ready": true, ...}
// is written once the standard library has been loaded.

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.IdentityHashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

import org.eclipse.emf.ecore.EObject;
import org.eclipse.xtext.nodemodel.ICompositeNode;
import org.eclipse.xtext.nodemodel.util.NodeModelUtils;
import org.eclipse.xtext.validation.Issue;
import org.omg.sysml.interactive.SysMLInteractive;
import org.omg.sysml.lang.sysml.Element;
import org.omg.sysml.lang.sysml.Feature;
import org.omg.sysml.lang.sysml.FeatureTyping;
import org.omg.sysml.lang.sysml.ObjectiveMembership;
import org.omg.sysml.lang.sysml.Relationship;
import org.omg.sysml.lang.sysml.RequirementDefinition;
import org.omg.sysml.lang.sysml.RequirementUsage;
import org.omg.sysml.lang.sysml.RequirementVerificationMembership;
import org.omg.sysml.lang.sysml.SatisfyRequirementUsage;
import org.omg.sysml.lang.sysml.Type;

public class Req2SysMLBridge {

    private static final Set<String> TRACKED_KINDS = Set.of(
        "Package", "LibraryPackage",
        "PartDefinition", "PartUsage",
        "PortDefinition", "PortUsage",
        "InterfaceDefinition", "InterfaceUsage",
        "ConnectionDefinition", "ConnectionUsage", "FlowUsage", "SuccessionFlowUsage",
        "ItemDefinition", "ItemUsage",
        "AttributeDefinition", "AttributeUsage",
        "ConstraintDefinition", "ConstraintUsage",
        "RequirementDefinition", "RequirementUsage",
        "VerificationCaseDefinition", "VerificationCaseUsage",
        "ActionDefinition", "ActionUsage",
        "StateDefinition", "StateUsage",
        "UseCaseDefinition", "UseCaseUsage",
        "AllocationDefinition", "AllocationUsage"
    );

    private final SysMLInteractive sysml;
    private final Gson gson = new GsonBuilder().disableHtmlEscaping().serializeNulls().create();

    public Req2SysMLBridge(String libraryPath) {
        // Silence the pilot implementation's chatter on stdout while loading.
        PrintStream out = System.out;
        System.setOut(System.err);
        try {
            this.sysml = SysMLInteractive.getInstance();
            this.sysml.loadLibrary(libraryPath);
        } finally {
            System.setOut(out);
        }
    }

    // ------------------------------------------------------------------ validate

    public Map<String, Object> validate(String id, String text) {
        Map<String, Object> result = new LinkedHashMap<>();
        result.put("id", id);
        long start = System.nanoTime();
        List<Map<String, Object>> diagnostics = new ArrayList<>();
        Map<String, Object> model = null;
        String exception = null;
        PrintStream out = System.out;
        System.setOut(System.err);
        try {
            sysml.next(SysMLInteractive.SYSML_EXTENSION);
            sysml.parse(text);
            List<Issue> issues = sysml.validate();
            for (Issue issue : issues) {
                diagnostics.add(toDiagnostic(issue));
            }
            Element root = sysml.getRootElement();
            if (root != null) {
                model = extractModel(root);
            }
        } catch (Throwable t) {
            exception = t.getClass().getName() + ": " + t.getMessage();
        } finally {
            try {
                sysml.removeResource();
            } catch (Throwable ignored) {
                // best effort
            }
            System.setOut(out);
        }
        long errors = diagnostics.stream().filter(d -> "error".equals(d.get("severity"))).count();
        result.put("valid", exception == null && errors == 0);
        result.put("exception", exception);
        result.put("diagnostics", diagnostics);
        result.put("model", model);
        result.put("elapsed_ms", (System.nanoTime() - start) / 1_000_000.0);
        return result;
    }

    private static Map<String, Object> toDiagnostic(Issue issue) {
        Map<String, Object> d = new LinkedHashMap<>();
        String severity = issue.getSeverity() == null ? "error" : issue.getSeverity().name().toLowerCase();
        d.put("severity", severity);
        d.put("message", issue.getMessage());
        d.put("line", issue.getLineNumber());
        d.put("column", issue.getColumn());
        d.put("end_line", issue.getLineNumberEnd());
        d.put("end_column", issue.getColumnEnd());
        d.put("offset", issue.getOffset());
        d.put("length", issue.getLength());
        d.put("code", issue.getCode());
        String category;
        String code = issue.getCode() == null ? "" : issue.getCode();
        String message = issue.getMessage() == null ? "" : issue.getMessage();
        if (issue.isSyntaxError()) {
            category = "syntax";
        } else if (code.endsWith("Linking") || message.startsWith("Couldn't resolve reference")) {
            category = "unresolved_reference";
        } else {
            category = "semantic";
        }
        d.put("category", category);
        d.put("check_type", issue.getType() == null ? null : issue.getType().name());
        return d;
    }

    // --------------------------------------------------------------- extraction

    private Map<String, Object> extractModel(Element root) {
        List<Map<String, Object>> elements = new ArrayList<>();
        List<Map<String, Object>> requirements = new ArrayList<>();
        List<Map<String, Object>> satisfies = new ArrayList<>();
        List<Map<String, Object>> verifies = new ArrayList<>();
        walk(root, elements, requirements, satisfies, verifies, new IdentityHashMap<>());
        Map<String, Object> model = new LinkedHashMap<>();
        model.put("elements", elements);
        model.put("requirements", requirements);
        model.put("satisfy", satisfies);
        model.put("verify", verifies);
        return model;
    }

    private void walk(Element element,
                      List<Map<String, Object>> elements,
                      List<Map<String, Object>> requirements,
                      List<Map<String, Object>> satisfies,
                      List<Map<String, Object>> verifies,
                      IdentityHashMap<Element, Boolean> seen) {
        if (element == null || seen.containsKey(element)) {
            return;
        }
        seen.put(element, Boolean.TRUE);
        String kind = element.eClass().getName();

        if (element instanceof SatisfyRequirementUsage satisfy) {
            satisfies.add(describeSatisfy(satisfy));
        } else if (element instanceof RequirementUsage req
                && !(req.getOwningMembership() instanceof RequirementVerificationMembership)
                && !(req.getOwningMembership() instanceof ObjectiveMembership)) {
            requirements.add(describeRequirement(req, "usage"));
        } else if (element instanceof RequirementDefinition def) {
            requirements.add(describeRequirement(def, "definition"));
        }

        if (TRACKED_KINDS.contains(kind) && !(element instanceof SatisfyRequirementUsage)
                && !(element.getOwningMembership() instanceof RequirementVerificationMembership)) {
            Map<String, Object> e = new LinkedHashMap<>();
            e.put("kind", kind);
            e.put("name", safe(element::getName));
            e.put("short_name", safe(element::getShortName));
            e.put("qualified_name", safe(element::getQualifiedName));
            e.put("owner", element.getOwner() == null ? null : safe(element.getOwner()::getQualifiedName));
            e.put("types", typesOf(element));
            e.put("line", lineOf(element));
            elements.add(e);
        }

        for (Relationship rel : element.getOwnedRelationship()) {
            if (rel instanceof RequirementVerificationMembership rvm) {
                verifies.add(describeVerify(rvm));
            }
        }
        for (Element child : element.getOwnedElement()) {
            walk(child, elements, requirements, satisfies, verifies, seen);
        }
    }

    private Map<String, Object> describeRequirement(Element req, String role) {
        Map<String, Object> r = new LinkedHashMap<>();
        r.put("role", role);
        r.put("name", safe(req::getName));
        r.put("short_name", safe(req::getShortName));
        r.put("qualified_name", safe(req::getQualifiedName));
        String reqId = null;
        if (req instanceof RequirementUsage ru) {
            reqId = safe(ru::getReqId);
            RequirementDefinition def = safeGet(ru::getRequirementDefinition);
            r.put("definition", def == null ? null : safe(def::getQualifiedName));
        } else if (req instanceof RequirementDefinition rd) {
            reqId = safe(rd::getReqId);
            r.put("definition", null);
        }
        r.put("req_id", reqId);
        List<String> docs = new ArrayList<>();
        req.getDocumentation().forEach(d -> docs.add(d.getBody()));
        r.put("documentation", docs);
        r.put("line", lineOf(req));
        return r;
    }

    private Map<String, Object> describeSatisfy(SatisfyRequirementUsage satisfy) {
        Map<String, Object> s = new LinkedHashMap<>();
        RequirementUsage target = safeGet(satisfy::getSatisfiedRequirement);
        Feature by = safeGet(satisfy::getSatisfyingFeature);
        // "satisfy requirement X by y;" declares a *new* requirement named X
        // instead of referencing an existing one; report it as non-referencing.
        boolean selfReference = target == satisfy;
        s.put("declares_new_requirement", selfReference);
        if (selfReference) {
            target = null;
        }
        s.put("requirement", resolvedName(target));
        s.put("requirement_req_id", target == null || target.eIsProxy() ? null : safe(target::getReqId));
        s.put("requirement_resolved", target != null && !target.eIsProxy());
        s.put("satisfied_by", resolvedName(by));
        s.put("satisfied_by_kind", by == null || by.eIsProxy() ? null : by.eClass().getName());
        s.put("satisfied_by_types", by == null || by.eIsProxy() ? List.of() : typesOf(by));
        s.put("satisfied_by_resolved", by != null && !by.eIsProxy());
        s.put("owner", satisfy.getOwner() == null ? null : safe(satisfy.getOwner()::getQualifiedName));
        s.put("source_text", sourceText(satisfy));
        s.put("line", lineOf(satisfy));
        return s;
    }

    private Map<String, Object> describeVerify(RequirementVerificationMembership rvm) {
        Map<String, Object> v = new LinkedHashMap<>();
        RequirementUsage target = safeGet(rvm::getVerifiedRequirement);
        Element vc = rvm.getOwningRelatedElement();
        while (vc != null) {
            String k = vc.eClass().getName();
            if (k.equals("VerificationCaseUsage") || k.equals("VerificationCaseDefinition")) {
                break;
            }
            vc = vc.getOwner();
        }
        v.put("verification_case", vc == null ? null : safe(vc::getQualifiedName));
        v.put("verification_case_kind", vc == null ? null : vc.eClass().getName());
        v.put("requirement", resolvedName(target));
        v.put("requirement_req_id", target == null || target.eIsProxy() ? null : safe(target::getReqId));
        v.put("requirement_resolved", target != null && !target.eIsProxy());
        v.put("source_text", sourceText(rvm.getOwnedRequirement()));
        v.put("line", lineOf(rvm.getOwnedRequirement()));
        return v;
    }

    private static String resolvedName(Element e) {
        if (e == null || e.eIsProxy()) {
            return null;
        }
        String qn = safe(e::getQualifiedName);
        return qn != null ? qn : safe(e::getName);
    }

    private static List<String> typesOf(Element element) {
        List<String> types = new ArrayList<>();
        if (element instanceof Feature f) {
            try {
                for (Relationship rel : f.getOwnedRelationship()) {
                    if (rel instanceof FeatureTyping ft) {
                        Type t = ft.getType();
                        if (t != null && !t.eIsProxy()) {
                            types.add(t.getQualifiedName() != null ? t.getQualifiedName() : t.getName());
                        }
                    }
                }
            } catch (Throwable ignored) {
                // best effort
            }
        }
        return types;
    }

    private static Integer lineOf(EObject element) {
        try {
            ICompositeNode node = NodeModelUtils.findActualNodeFor(element);
            return node == null ? null : node.getStartLine();
        } catch (Throwable t) {
            return null;
        }
    }

    private static String sourceText(EObject element) {
        try {
            ICompositeNode node = NodeModelUtils.findActualNodeFor(element);
            if (node == null) {
                return null;
            }
            String text = NodeModelUtils.getTokenText(node);
            return text.length() > 300 ? text.substring(0, 300) : text;
        } catch (Throwable t) {
            return null;
        }
    }

    private interface ThrowingSupplier<T> {
        T get() throws Exception;
    }

    private static <T> T safeGet(ThrowingSupplier<T> supplier) {
        try {
            return supplier.get();
        } catch (Throwable t) {
            return null;
        }
    }

    private static String safe(ThrowingSupplier<String> supplier) {
        return safeGet(supplier);
    }

    // --------------------------------------------------------------------- main

    public static void main(String[] args) throws Exception {
        String library = null;
        boolean server = false;
        List<String> files = new ArrayList<>();
        for (int i = 0; i < args.length; i++) {
            switch (args[i]) {
                case "--library" -> library = args[++i];
                case "--server" -> server = true;
                default -> files.add(args[i]);
            }
        }
        if (library == null) {
            System.err.println("--library <path to sysml.library> is required");
            System.exit(2);
        }
        long t0 = System.nanoTime();
        Req2SysMLBridge bridge = new Req2SysMLBridge(library);
        double loadMs = (System.nanoTime() - t0) / 1_000_000.0;
        Gson gson = bridge.gson;

        if (server) {
            JsonObject ready = new JsonObject();
            ready.addProperty("ready", true);
            ready.addProperty("library_load_ms", loadMs);
            System.out.println(gson.toJson(ready));
            System.out.flush();
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
            String line;
            while ((line = in.readLine()) != null) {
                if (line.isBlank()) {
                    continue;
                }
                Map<String, Object> result;
                try {
                    JsonObject req = JsonParser.parseString(line).getAsJsonObject();
                    String id = req.has("id") ? req.get("id").getAsString() : null;
                    String text = req.has("text") ? req.get("text").getAsString()
                        : Files.readString(Path.of(req.get("path").getAsString()), StandardCharsets.UTF_8);
                    result = bridge.validate(id, text);
                } catch (Throwable t) {
                    result = new LinkedHashMap<>();
                    result.put("valid", false);
                    result.put("exception", t.getClass().getName() + ": " + t.getMessage());
                    result.put("diagnostics", List.of());
                    result.put("model", null);
                }
                System.out.println(gson.toJson(result));
                System.out.flush();
            }
            return;
        }

        List<Map<String, Object>> results = new ArrayList<>();
        Set<String> done = new HashSet<>();
        for (String f : files) {
            if (!done.add(f)) {
                continue;
            }
            String text = Files.readString(Path.of(f), StandardCharsets.UTF_8);
            results.add(bridge.validate(f, text));
        }
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("library_load_ms", loadMs);
        out.put("results", results);
        System.out.println(gson.toJson(out));
        boolean allValid = results.stream().allMatch(r -> Boolean.TRUE.equals(r.get("valid")));
        System.exit(allValid ? 0 : 1);
    }
}
