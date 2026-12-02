"""Offline tests for the runtime smoke run (no JDK or Aspose jar needed)."""
import unittest
from check_runtime import input_names, usage_arguments, SKIP_AI, SKIP_UNSAFE, local
from pathlib import Path


class SmokeRunTests(unittest.TestCase):
    def test_usage_placeholders(self):
        code = 'if (args.length != 2) throw new IllegalArgumentException("Usage: ConvertToPdf <input.doc|input.docx> <output.pdf>"); new Document(args[0]);'
        self.assertEqual(usage_arguments(code), ['input.doc', 'output.pdf'])
        code = 'String u = "Usage: java SplitWordPages <input.docx> <output-directory>"; args[0].length();'
        self.assertEqual(usage_arguments(code), ['input.docx', 'out'])
        code = 'String u = "Usage: SignDocx <input.docx> <output.docx> <certificate.pfx>"; String a = args[2];'
        self.assertEqual(usage_arguments(code), ['input.docx', 'output.docx', 'certificate.pfx'])

    def test_usage_plain_words(self):
        code = 'String u = "Usage: CombineDocx output.docx input1.docx input2.docx [...]"; String a = args[1];'
        self.assertEqual(usage_arguments(code), ['output.docx', 'input1.docx', 'input2.docx'])
        code = 'String u = "Usage: java SplitByHeading input.docx output.html"; String a = args[1];'
        self.assertEqual(usage_arguments(code), ['input.docx', 'output.html'])

    def test_no_arguments(self):
        self.assertIsNone(usage_arguments('new Document("input.docx").save("output.pdf");'))

    def test_input_names_skip_outputs_and_patterns(self):
        code = ('new Document("input.docx"); new Document("C:/docs/revised.docx"); doc.save("output.pdf"); '
                'doc.save("merged.docx"); String f = "page-%03d.docx"; if (p.endsWith(".docx")) {}')
        self.assertEqual(input_names(code), {'input.docx', 'revised.docx'})

    def test_opened_names_are_inputs_even_if_they_look_like_outputs(self):
        code = 'DigitalSignatureUtil.removeAllSignatures("signed.docx", "unsigned.docx"); new Document("report.docx");'
        self.assertLessEqual({'signed.docx', 'report.docx'}, input_names(code))

    def test_skips(self):
        self.assertTrue(SKIP_AI.search('AiModel model = AiModel.create(AiModelType.GPT_4_O_MINI);'))
        self.assertTrue(SKIP_UNSAFE.search('HttpClient.newHttpClient()'))
        self.assertIsNone(SKIP_UNSAFE.search('new Document("input.docx")'))

    def test_local_paths_removed(self):
        import os, tempfile
        folder = Path(tempfile.gettempdir())/'work'/'case-1'
        native = str(folder) + os.sep + 'src' + os.sep + 'A.java:2: error'
        self.assertEqual(local(native, folder), 'src' + os.sep + 'A.java:2: error')
        self.assertEqual(local(folder.as_posix() + '/src/A.java:2: error', folder), 'src/A.java:2: error')


if __name__ == '__main__':
    unittest.main()
