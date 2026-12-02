# Runtime check (smoke run)

Showcase: `showcase/runs/published-01/showcase.md` · jar: `aspose-words-26.10-jdk17.jar` · Java: `openjdk version "17.0.21" 2026-10-20` · extra jars: `freehep-graphics2d-2.4.jar`, `freehep-graphicsbase-2.4.jar`, `freehep-graphicsio-2.4.jar`, `freehep-graphicsio-emf-2.4.jar`, `freehep-graphicsio-tests-2.4.jar`, `freehep-io-2.2.2.jar`, `hamcrest-core-1.1.jar`, `junit-4.10.jar`

Every Java block was compiled with the showcase settings and run against sample inputs made with Aspose.Words (and a keytool test certificate). Arguments come from each program's "Usage:" message. A block passes when it exits cleanly and every file it writes is valid: documents open in Aspose.Words; images and XLSX have the right signature. This shows that the code runs; it does not check that the output content is what the question asked for. AI answers need an external API key and are not run; LINQ Reporting answers have their own [runtime check](linq-runtime-check.md). Without a license, Aspose.Words runs in evaluation mode. Generated with `python showcase/scripts/check_runtime.py`.

Summary: 72 passed, 13 fail, 9 no code, 5 not run, 5 see LINQ check.

| Case | Block | Result | Notes |
| --- | --- | --- | --- |
| ai-01 |  | no code | conceptual answer |
| ai-02 |  | not run | needs an AI provider API key and network access |
| ai-03 |  | not run | needs an AI provider API key and network access |
| ai-04 |  | not run | needs an AI provider API key and network access |
| ai-05 |  | passed | ran in 2 s; 1 valid file(s) written |
| ai-06 |  | not run | needs an AI provider API key and network access |
| ai-07 |  | not run | starts processes or opens network connections |
| ai-08 |  | no code | conceptual answer |
| compare-01 |  | passed | ran in 2 s; 1 valid file(s) written |
| compare-02 |  | passed | ran in 2 s with arguments `first.docx second.docx`; 1 valid file(s) written |
| compare-03 |  | passed | ran in 2 s; 1 valid file(s) written |
| compare-04 |  | passed | ran in 2 s; 1 valid file(s) written |
| compare-05 |  | passed | ran in 2 s with arguments `original.docx revised.docx output.docx`; 1 valid file(s) written |
| compare-06 |  | passed | ran in 2 s; 1 valid file(s) written |
| compare-07 |  | passed | ran in 2 s; 1 valid file(s) written |
| digital-signatures-01 |  | passed | ran in 2 s with arguments `input.docx output.docx certificate.pfx`; 1 valid file(s) written |
| digital-signatures-02 |  | passed | ran in 2 s with arguments `input.docx output.docx certificate.pfx`; 1 valid file(s) written |
| digital-signatures-03 |  | passed | ran in 2 s with arguments `document.docx`; no file written (console output only) |
| digital-signatures-04 |  | passed | ran in 2 s; no file written (console output only) |
| digital-signatures-05 |  | passed | ran in 2 s with arguments `input.docx signed-output.docx certificate.pfx`; 1 valid file(s) written |
| digital-signatures-06 |  | fail | exited with code 1: Exception in thread "main" java.io.FileNotFoundException: Can't find file: signed.docx. |
| digital-signatures-07 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-01 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-02 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-03 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-04 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-05 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-06 |  | passed | ran in 2 s; 1 valid file(s) written |
| find-replace-07 |  | passed | ran in 3 s; 1 valid file(s) written |
| linq-reporting-01 |  | no code | conceptual answer |
| linq-reporting-02 |  | see LINQ check | run by check_linq_runtime.py |
| linq-reporting-03 |  | see LINQ check | run by check_linq_runtime.py |
| linq-reporting-04 |  | see LINQ check | run by check_linq_runtime.py |
| linq-reporting-05 |  | see LINQ check | run by check_linq_runtime.py |
| linq-reporting-06 |  | no code | conceptual answer |
| linq-reporting-07 |  | see LINQ check | run by check_linq_runtime.py |
| linq-reporting-08 |  | no code | conceptual answer |
| mail-merge-01 |  | no code | conceptual answer |
| mail-merge-02 |  | passed | ran in 2 s; 1 valid file(s) written |
| mail-merge-03 |  | passed | ran in 2 s; 1 valid file(s) written |
| mail-merge-04 |  | passed | ran in 2 s; 2 valid file(s) written |
| mail-merge-05 |  | passed | ran in 3 s; 1 valid file(s) written |
| mail-merge-06 |  | passed | ran in 2 s; 1 valid file(s) written |
| mail-merge-07 |  | passed | ran in 3 s; 1 valid file(s) written |
| mail-merge-08 |  | no code | conceptual answer |
| merge-01 |  | passed | ran in 2 s with arguments `output.docx input1.docx input2.docx`; 1 valid file(s) written |
| merge-02 |  | passed | ran in 2 s with arguments `output.docx input1.docx input2.docx`; 1 valid file(s) written |
| merge-03 |  | passed | ran in 2 s; 1 valid file(s) written |
| merge-04 |  | passed | ran in 2 s; 1 valid file(s) written |
| merge-05 |  | passed | ran in 2 s; 1 valid file(s) written |
| merge-06 |  | no code | conceptual answer |
| merge-07 |  | passed | ran in 2 s; 1 valid file(s) written |
| pdf-to-other-01 | 1 | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-01 | 2 | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-02 |  | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-03 |  | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-04 |  | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-05 |  | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-06 |  | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| pdf-to-other-07 |  | fail | exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| split-01 |  | passed | ran in 3 s; 3 valid file(s) written |
| split-02 |  | passed | ran in 3 s; 3 valid file(s) written |
| split-03 |  | passed | ran in 3 s with arguments `input.docx out`; 3 valid file(s) written |
| split-04 |  | passed | ran in 2 s; 1 valid file(s) written |
| split-05 |  | passed | ran in 4 s with arguments `input.docx output.html`; 5 valid file(s) written |
| split-06 |  | passed | ran in 3 s; 3 valid file(s) written |
| split-07 |  | passed | ran in 4 s; 5 valid file(s) written |
| watermark-01 |  | passed | ran in 3 s; 1 valid file(s) written |
| watermark-02 |  | passed | ran in 3 s; 1 valid file(s) written |
| watermark-03 |  | passed | ran in 2 s; 1 valid file(s) written |
| watermark-04 |  | passed | ran in 2 s; 1 valid file(s) written |
| watermark-05 |  | passed | ran in 3 s; 1 valid file(s) written |
| watermark-06 |  | passed | ran in 3 s; 1 valid file(s) written |
| watermark-07 |  | passed | ran in 3 s; 1 valid file(s) written |
| word-to-excel-01 |  | passed | ran in 3 s; 1 valid file(s) written |
| word-to-excel-02 | 1 | passed | ran in 3 s; 1 valid file(s) written |
| word-to-excel-02 | 2 | passed | ran in 3 s; 1 valid file(s) written |
| word-to-excel-03 |  | passed | ran in 3 s; 1 valid file(s) written |
| word-to-excel-04 |  | passed | ran in 4 s; 1 valid file(s) written |
| word-to-excel-05 |  | passed | ran in 3 s; 1 valid file(s) written |
| word-to-excel-06 |  | passed | ran in 3 s; 1 valid file(s) written |
| word-to-html-01 |  | passed | ran in 4 s; 2 valid file(s) written |
| word-to-html-02 | 1 | passed | ran in 4 s; 2 valid file(s) written |
| word-to-html-02 | 2 | passed | ran in 4 s; 2 valid file(s) written |
| word-to-html-03 |  | passed | ran in 4 s; 2 valid file(s) written |
| word-to-html-04 |  | passed | ran in 4 s; 2 valid file(s) written |
| word-to-image-01 |  | passed | ran in 4 s; 1 valid file(s) written |
| word-to-image-02 |  | passed | ran in 5 s; 3 valid file(s) written |
| word-to-image-03 |  | passed | ran in 4 s; 3 valid file(s) written |
| word-to-image-04 |  | passed | ran in 4 s; 3 valid file(s) written |
| word-to-image-05 |  | passed | ran in 4 s; 1 valid file(s) written |
| word-to-image-06 |  | no code | conceptual answer |
| word-to-markdown-01 |  | passed | ran in 2 s; 2 valid file(s) written |
| word-to-markdown-02 | 1 | passed | ran in 4 s; 2 valid file(s) written |
| word-to-markdown-02 | 2 | passed | ran in 4 s; 2 valid file(s) written |
| word-to-markdown-03 |  | passed | ran in 5 s with arguments `input.doc output.md`; 2 valid file(s) written |
| word-to-markdown-04 |  | passed | ran in 5 s with arguments `input.doc output.md`; 2 valid file(s) written |
| word-to-markdown-05 | 1 | passed | ran in 3 s; 2 valid file(s) written |
| word-to-markdown-05 | 2 | passed | ran in 4 s; 2 valid file(s) written |
| word-to-markdown-06 |  | passed | ran in 4 s; 2 valid file(s) written |
| word-to-pdf-01 |  | fail | output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| word-to-pdf-02 |  | fail | output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| word-to-pdf-03 |  | fail | output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |
| word-to-pdf-04 |  | fail | output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files. |

## ai-05: How to use a large language model to process Word documents?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `llm-prompt.txt`

## compare-01: How to compare two Word documents in Java?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `comparison.docx`

## compare-02: How to find differences between DOCX documents using Aspose.Words?

Result: **passed**: ran in 2 s with arguments `first.docx second.docx`; 1 valid file(s) written

Files written: `comparison.docx`

## compare-03: How to compare two documents and identify changes?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `comparison-result.docx`

## compare-04: How to generate a document that shows differences between two versions?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `comparison.docx`

## compare-05: How to compare Word documents programmatically?

Result: **passed**: ran in 2 s with arguments `original.docx revised.docx output.docx`; 1 valid file(s) written

Files written: `output.docx`

## compare-06: Can Aspose.Words compare documents and mark revisions?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `Compared.docx`

## compare-07: How to compare documents while ignoring formatting changes?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `comparison-result.docx`

## digital-signatures-01: How to digitally sign a Word document in Java?

Result: **passed**: ran in 2 s with arguments `input.docx output.docx certificate.pfx`; 1 valid file(s) written

Files written: `output.docx`

## digital-signatures-02: How to add a digital signature to a DOCX file using Aspose.Words?

Result: **passed**: ran in 2 s with arguments `input.docx output.docx certificate.pfx`; 1 valid file(s) written

Files written: `output.docx`

## digital-signatures-05: How to sign a document with a PFX certificate?

Result: **passed**: ran in 2 s with arguments `input.docx signed-output.docx certificate.pfx`; 1 valid file(s) written

Files written: `signed-output.docx`

## digital-signatures-06: How to remove digital signatures from a Word document?

Result: **fail**: exited with code 1: Exception in thread "main" java.io.FileNotFoundException: Can't find file: signed.docx.

Console output:

```text
Exception in thread "main" java.io.FileNotFoundException: Can't find file: signed.docx.
	at com.aspose.words.internal.zzWSy.<init>(Unknown Source)
	at com.aspose.words.internal.zzZLc.zzZWq(Unknown Source)
	at com.aspose.words.DigitalSignatureUtil.removeAllSignatures(Unknown Source)
	at RemoveSignatures.main(RemoveSignatures.java:9)
```

## digital-signatures-07: How to use DigitalSignatureUtil in Aspose.Words?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `signed.docx`

## find-replace-01: How to find and replace text in a Word document using Java?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## find-replace-02: How to replace a string in a DOCX file with Aspose.Words?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## find-replace-03: How to replace all occurrences of a word in a document?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## find-replace-04: How to find and replace text using regular expressions?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## find-replace-05: How to perform a case-insensitive text replacement in Word documents?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## find-replace-06: How to replace text while preserving document formatting?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## find-replace-07: How to use FindReplaceOptions in Aspose.Words?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.docx`

## mail-merge-02: How to perform mail merge in Java?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `merged.docx`

## mail-merge-03: How to populate a Word template with data using Mail Merge?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `MailMergeResult.docx`

## mail-merge-04: How to generate personalized documents from a template?

Result: **passed**: ran in 2 s; 2 valid file(s) written

Files written: `output/letter-1.docx`, `output/letter-2.docx`

## mail-merge-05: How to perform mail merge with a data source in Java?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `merged.docx`

## mail-merge-06: How to use mail merge fields in a Word document?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `merged.docx`

## mail-merge-07: How to execute mail merge with regions in Aspose.Words?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `merged.docx`

## merge-01: How to merge multiple Word documents into one document in Java?

Result: **passed**: ran in 2 s with arguments `output.docx input1.docx input2.docx`; 1 valid file(s) written

Files written: `output.docx`

## merge-02: How to combine DOCX files using Aspose.Words?

Result: **passed**: ran in 2 s with arguments `output.docx input1.docx input2.docx`; 1 valid file(s) written

Files written: `output.docx`

## merge-03: How to append one Word document to another?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `combined.docx`

## merge-04: How to insert the contents of one document into another?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `merged.docx`

## merge-05: How to merge Word documents while preserving formatting?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `merged.docx`

## merge-07: How to combine several Word documents into a single DOCX file?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `Combined.docx`

## pdf-to-other-01 block 1: How to convert PDF to other document formats?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at ConvertPdfFormats.main(ConvertPdfFormats.java:6)
```

## pdf-to-other-01 block 2: How to convert PDF to other document formats?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at ConvertPdfPage.main(ConvertPdfPage.java:11)
```

## pdf-to-other-02: How to convert PDF to DOCX in Java?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at ConvertPdfToDocx.main(ConvertPdfToDocx.java:6)
```

## pdf-to-other-03: How to convert a PDF document to Word in Java?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at PdfToWord.main(PdfToWord.java:6)
```

## pdf-to-other-04: How do I convert PDF to DOC or DOCX using Aspose.Words?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at ConvertPdf.main(ConvertPdf.java:6)
```

## pdf-to-other-05: How to convert PDF to HTML or an image in Java?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at ConvertPdf.main(ConvertPdf.java:7)
```

## pdf-to-other-06: Can Aspose.Words convert PDF to other formats?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at ConvertPdfToDocx.main(ConvertPdfToDocx.java:8)
```

## pdf-to-other-07: How to load a PDF document with PdfLoadOptions?

Result: **fail**: exited with code 1: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Console output:

```text
Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.
	at com.aspose.words.zzXQq.zzQn(Unknown Source)
	at com.aspose.words.Document.zzZWq(Unknown Source)
	at com.aspose.words.Document.zzls(Unknown Source)
	at com.aspose.words.Document.<init>(Unknown Source)
	at LoadPdf.main(LoadPdf.java:7)
```

## split-01: How to split a Word document into multiple documents in Java?

Result: **passed**: ran in 3 s; 3 valid file(s) written

Files written: `output/page-1.docx`, `output/page-2.docx`, `output/page-3.docx`

## split-02: How to split a DOCX file by pages using Aspose.Words?

Result: **passed**: ran in 3 s; 3 valid file(s) written

Files written: `pages/page-001.docx`, `pages/page-002.docx`, `pages/page-003.docx`

## split-03: How to extract each page of a Word document into a separate file?

Result: **passed**: ran in 3 s with arguments `input.docx out`; 3 valid file(s) written

Files written: `out/page-1.docx`, `out/page-2.docx`, `out/page-3.docx`

## split-04: How to split a Word document by sections?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `section-1.docx`

## split-05: How to split a document by headings or other structural elements?

Result: **passed**: ran in 4 s with arguments `input.docx output.html`; 5 valid file(s) written

Files written: `output-01.html`, `output-02.html`, `output-03.html`, `output.001.png`, `output.html`

## split-06: How to save each page of a Word document separately?

Result: **passed**: ran in 3 s; 3 valid file(s) written

Files written: `pages/page-1.docx`, `pages/page-2.docx`, `pages/page-3.docx`

## split-07: How to use DocumentSplitCriteria in Aspose.Words?

Result: **passed**: ran in 4 s; 5 valid file(s) written

Files written: `output-01.html`, `output-02.html`, `output-03.html`, `output.001.png`, `output.html`

## watermark-01: How to add a watermark to a Word document in Java?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.docx`

## watermark-02: How to insert a text watermark into a DOCX file?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `watermarked.docx`

## watermark-03: How to add an image watermark to a Word document?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `watermarked.docx`

## watermark-04: How to remove a watermark from a Word document using Aspose.Words?

Result: **passed**: ran in 2 s; 1 valid file(s) written

Files written: `output.docx`

## watermark-05: How to change the font, size, or color of a text watermark?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.docx`

## watermark-06: How to add a diagonal watermark to a document?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `Output.docx`

## watermark-07: How to use the Watermark class in Aspose.Words?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.docx`

## word-to-excel-01: How to convert DOC/DOCX to Excel?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-excel-02 block 1: How to convert a Word document to Excel?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-excel-02 block 2: How to convert a Word document to Excel?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-excel-03: How to convert DOC/DOCX to XLSX in Java?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-excel-04: How do I convert a DOC/DOCX document to Excel in Java?

Result: **passed**: ran in 4 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-excel-05: How to convert Word to XLSX in Java?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-excel-06: Can Aspose.Words convert DOCX to Excel?

Result: **passed**: ran in 3 s; 1 valid file(s) written

Files written: `output.xlsx`

## word-to-html-01: How to convert DOC/DOCX to HTML?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.html`

## word-to-html-02 block 1: How to convert a document to HTML?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.html`

## word-to-html-02 block 2: How to convert a document to HTML?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.html`

## word-to-html-03: How to convert DOC/DOCX to HTML in Java?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.html`

## word-to-html-04: How do I convert a DOC/DOCX document to HTML in Java?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.html`

## word-to-image-01: How to convert DOC/DOCX to an image?

Result: **passed**: ran in 4 s; 1 valid file(s) written

Files written: `output.png`

## word-to-image-02: How to convert a Word document to an image?

Result: **passed**: ran in 5 s; 3 valid file(s) written

Files written: `page-1.png`, `page-2.png`, `page-3.png`

## word-to-image-03: How to convert DOC/DOCX to PNG in Java?

Result: **passed**: ran in 4 s; 3 valid file(s) written

Files written: `page-1.png`, `page-2.png`, `page-3.png`

## word-to-image-04: How do I convert a DOC/DOCX document to an image in Java?

Result: **passed**: ran in 4 s; 3 valid file(s) written

Files written: `page-001.png`, `page-002.png`, `page-003.png`

## word-to-image-05: How to save a Word document as an image?

Result: **passed**: ran in 4 s; 1 valid file(s) written

Files written: `output.png`

## word-to-markdown-01: How to convert DOC/DOCX to Markdown?

Result: **passed**: ran in 2 s; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-02 block 1: How to convert a Word document to Markdown?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-02 block 2: How to convert a Word document to Markdown?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-03: How to convert DOC/DOCX to Markdown in Java?

Result: **passed**: ran in 5 s with arguments `input.doc output.md`; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-04: How do I convert a DOC/DOCX document to Markdown in Java?

Result: **passed**: ran in 5 s with arguments `input.doc output.md`; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-05 block 1: How to save a Word document as a Markdown file?

Result: **passed**: ran in 3 s; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-05 block 2: How to save a Word document as a Markdown file?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-markdown-06: Can Aspose.Words convert DOCX to Markdown?

Result: **passed**: ran in 4 s; 2 valid file(s) written

Files written: `output.001.png`, `output.md`

## word-to-pdf-01: How to convert DOC/DOCX to PDF?

Result: **fail**: output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Files written: `output.pdf (does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.)`

## word-to-pdf-02: How to convert a document to PDF?

Result: **fail**: output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Files written: `output.pdf (does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.)`

## word-to-pdf-03: How to convert DOC/DOCX to PDF in Java?

Result: **fail**: output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Files written: `output.pdf (does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.)`

## word-to-pdf-04: How do I convert a DOC/DOCX document to PDF in Java?

Result: **fail**: output.pdf: does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.

Files written: `output.pdf (does not open: Exception in thread "main" com.aspose.words.UnsupportedFileFormatException: Pdf format is not supported by Aspose.Words for Java. Use Aspose.PDF to import PDF files.)`
