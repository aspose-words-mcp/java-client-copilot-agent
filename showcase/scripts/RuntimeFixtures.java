import com.aspose.words.BreakType;
import com.aspose.words.CertificateHolder;
import com.aspose.words.DigitalSignatureUtil;
import com.aspose.words.Document;
import com.aspose.words.DocumentBuilder;
import com.aspose.words.ImageSaveOptions;
import com.aspose.words.SaveFormat;
import com.aspose.words.StyleIdentifier;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

// Helper for check_runtime.py: creates sample inputs and opens produced documents.
public class RuntimeFixtures {
    public static void main(String[] args) throws Exception {
        PrintStream out = new PrintStream(System.out, true, StandardCharsets.UTF_8);
        if (args[0].equals("make")) {
            make(Paths.get(args[1]));
        } else if (args[0].equals("sign")) {
            DigitalSignatureUtil.sign(args[1], args[2], CertificateHolder.create(args[3], args[4]));
        } else if (args[0].equals("open")) {
            Document doc = new Document(args[1]);
            out.println("pages=" + doc.getPageCount() + " chars=" + doc.getText().length());
        } else {
            throw new IllegalArgumentException("Unknown mode " + args[0]);
        }
    }

    private static Document sample(boolean revised) throws Exception {
        Document doc = new Document();
        DocumentBuilder builder = new DocumentBuilder(doc);
        String[] chapters = {"Introduction", "Details", "Summary"};
        for (int i = 0; i < chapters.length; i++) {
            if (i > 0) {
                builder.insertBreak(BreakType.PAGE_BREAK);
            }
            builder.getParagraphFormat().setStyleIdentifier(StyleIdentifier.HEADING_1);
            builder.writeln(chapters[i]);
            builder.getParagraphFormat().setStyleIdentifier(StyleIdentifier.NORMAL);
            builder.writeln("Hello World. This is the sample document for chapter " + (i + 1) + ".");
            builder.writeln(revised ? "This sentence contains new text." : "This sentence contains old text.");
            builder.writeln("Aspose.Words for Java sample paragraph with a date 2026-11-27 and an email info@example.com.");
        }
        if (revised) {
            builder.writeln("An extra paragraph added in the revised version.");
        }
        builder.startTable();
        for (int r = 0; r < 3; r++) {
            for (int c = 0; c < 3; c++) {
                builder.insertCell();
                builder.write("Cell " + (r + 1) + "," + (c + 1));
            }
            builder.endRow();
        }
        builder.endTable();
        return doc;
    }

    private static void make(Path dir) throws Exception {
        Files.createDirectories(dir);
        Document doc = sample(false);
        doc.save(dir.resolve("input.docx").toString());
        doc.save(dir.resolve("input.doc").toString(), SaveFormat.DOC);
        doc.save(dir.resolve("input.rtf").toString(), SaveFormat.RTF);
        doc.save(dir.resolve("input.odt").toString(), SaveFormat.ODT);
        doc.save(dir.resolve("input.html").toString(), SaveFormat.HTML);
        doc.save(dir.resolve("input.txt").toString(), SaveFormat.TEXT);
        doc.save(dir.resolve("input.md").toString(), SaveFormat.MARKDOWN);
        doc.save(dir.resolve("input.pdf").toString(), SaveFormat.PDF);
        doc.save(dir.resolve("image.png").toString(), new ImageSaveOptions(SaveFormat.PNG));
        doc.save(dir.resolve("image.jpg").toString(), new ImageSaveOptions(SaveFormat.JPEG));
        sample(true).save(dir.resolve("input2.docx").toString());

        Document template = new Document();
        DocumentBuilder builder = new DocumentBuilder(template);
        builder.write("Dear ");
        builder.insertField("MERGEFIELD FirstName");
        builder.write(" ");
        builder.insertField("MERGEFIELD LastName");
        builder.writeln(",");
        builder.write("Company: ");
        builder.insertField("MERGEFIELD Company");
        builder.writeln();
        template.save(dir.resolve("template.docx").toString());

        Files.writeString(dir.resolve("data.json"),
                "{\"Name\": \"Aspose\", \"Items\": [{\"Name\": \"Pen\", \"Price\": 5}]}", StandardCharsets.UTF_8);
        Files.writeString(dir.resolve("data.xml"),
                "<root><Name>Aspose</Name><Item><Name>Pen</Name><Price>5</Price></Item></root>", StandardCharsets.UTF_8);
        Files.writeString(dir.resolve("data.csv"), "Name,Price\nPen,5\nBook,12\n", StandardCharsets.UTF_8);
    }
}
