// SPDX-License-Identifier: MIT
//
// Renders a SysML v2 model to SVG with the OMG Pilot Implementation's own
// PlantUML-based visualizer (the same engine as the Jupyter %viz command):
// the pilot produces the PlantUML source, which is laid out with PlantUML's
// built-in Smetana engine (bundled in the kernel jar), so Graphviz is not needed.
//
// Usage:
//   java -cp <kernel-all.jar> scripts/java/RenderSysMLDiagram.java \
//        <sysml.library> <model.sysml> <out.svg> <element> [view] [style...]

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

import org.omg.sysml.interactive.SysMLInteractive;

public class RenderSysMLDiagram {
    public static void main(String[] args) throws Exception {
        if (args.length < 4) {
            System.err.println("usage: <library> <model.sysml> <out.svg> <element> [view] [style...]");
            System.exit(2);
        }
        SysMLInteractive sysml = SysMLInteractive.getInstance();
        sysml.loadLibrary(args[0]);
        String text = Files.readString(Path.of(args[1]));
        sysml.next(".sysml");
        var result = sysml.process(text);
        if (result.hasErrors()) {
            System.err.println(result.getSyntaxErrors()); System.err.println(result.getSemanticErrors());
            System.exit(1);
        }
        var element = sysml.resolve(args[3]);
        if (element == null) {
            System.err.println("element not found: " + args[3]);
            System.exit(1);
        }
        var svc = new org.omg.sysml.plantuml.SysML2PlantUMLSvc(
            new org.omg.sysml.plantuml.SysML2PlantUMLLinkProvider() {
                public String getLinkString(org.eclipse.emf.ecore.EObject e) { return null; }
                public String getText(org.eclipse.emf.ecore.EObject e) { return null; }
            });
        if (args.length > 4 && !args[4].isEmpty()) svc.setView(args[4]);
        List<String> styles = new ArrayList<>();
        for (int i = 5; i < args.length; i++) styles.add(args[i]);
        String puml = svc.getPlantUMLCode(List.of(element), styles);
        // Graphviz-free layout: PlantUML's built-in Smetana engine.
        puml = puml.replaceFirst("@startuml", "@startuml\n!pragma layout smetana");
        var reader = new net.sourceforge.plantuml.SourceStringReader(puml);
        var out = new java.io.ByteArrayOutputStream();
        reader.outputImage(out, new net.sourceforge.plantuml.FileFormatOption(net.sourceforge.plantuml.FileFormat.SVG));
        String svg = out.toString(java.nio.charset.StandardCharsets.UTF_8);
        Files.writeString(Path.of(args[2]), svg);
        System.out.println("wrote " + args[2]);
    }
}
