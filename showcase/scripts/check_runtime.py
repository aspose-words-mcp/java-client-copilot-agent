#!/usr/bin/env python3
"""Smoke-run every Java answer of a showcase run against the real Aspose.Words for Java jar.

Compilation proves that an answer builds; this checks that it also runs. For each java block:

- sample inputs are made with Aspose.Words itself (DOCX, DOC, RTF, ODT, HTML, TXT, MD, PDF, PNG,
  JPG, a mail-merge template, JSON/XML/CSV) plus a test certificate from the JDK's keytool;
  every input file name the code mentions is provided from the sample of the same type;
- command-line arguments are taken from the program's own "Usage:" message;
- the program runs in its own folder with a time limit; PFX_PASSWORD is set for signing examples;
- it passes when it exits cleanly and every file it writes is valid (documents open in
  Aspose.Words; PDF, images, XLSX and other binaries have the right signature and are not empty).

AI answers (external API key and network), LINQ Reporting answers (see check_linq_runtime.py)
and code that starts processes or opens network connections are listed but not run.

  python showcase/scripts/check_runtime.py [--showcase <showcase.md>] [--jar <jar>] [--only <id>]

Writes runtime-check.md next to the showcase; working files stay in showcase/runs/runtime-check/.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FENCE = re.compile(r'^```java[ \t]*\n(.*?)^```[ \t]*$', re.M | re.S)
PUBLIC_CLASS = re.compile(r'^public\s+(?:final\s+)?class\s+(\w+)', re.M)
LITERAL = re.compile(r'"((?:[^"\\\n]|\\.)*)"')
LINT = ['--release', '17', '-Xlint:deprecation,removal,unchecked,rawtypes', '-Werror', '-encoding', 'UTF-8']
PASSWORD = 'certificate-password'

FIXTURE = {'docx': 'input.docx', 'dotx': 'input.docx', 'docm': 'input.docx', 'doc': 'input.doc',
           'rtf': 'input.rtf', 'odt': 'input.odt', 'html': 'input.html', 'htm': 'input.html',
           'txt': 'input.txt', 'md': 'input.md', 'pdf': 'input.pdf', 'png': 'image.png',
           'jpg': 'image.jpg', 'jpeg': 'image.jpg', 'json': 'data.json', 'xml': 'data.xml',
           'csv': 'data.csv', 'pfx': 'certificate.pfx', 'p12': 'certificate.pfx'}
SECOND = re.compile(r'(revised|second|modified|edited|changed|new|2)\.', re.I)
OUTPUT_NAME = re.compile(r'(output|result|merged|combined|compar|watermark|translat|summary|report|^signed|-signed|'
                         r'page|split|converted|out\.|export)', re.I)
# Aspose.Words for Java cannot load PDF, so PDF output is checked by its signature, not by opening it.
DOCUMENT_TYPES = {'docx', 'doc', 'dotx', 'docm', 'rtf', 'odt', 'html', 'htm', 'mhtml', 'txt', 'md', 'epub', 'xml'}
SIGNATURES = {'pdf': [b'%PDF'], 'png': [b'\x89PNG'], 'jpg': [b'\xff\xd8'], 'jpeg': [b'\xff\xd8'], 'gif': [b'GIF8'], 'bmp': [b'BM'],
              'tif': [b'II*\x00', b'MM\x00*'], 'tiff': [b'II*\x00', b'MM\x00*'], 'xlsx': [b'PK'], 'zip': [b'PK'],
              'svg': [b'<'], 'emf': [b'\x01\x00\x00\x00'], 'xps': [b'PK']}
SKIP_AI = re.compile(r'\b(AiModel|OpenAiModel|GoogleAiModel|AnthropicAiModel|IAiModelText)\b')
SKIP_UNSAFE = re.compile(r'Runtime\.getRuntime\(\)|ProcessBuilder|HttpClient|HttpURLConnection|new\s+Socket|URI\.create')


def run(command, cwd, timeout=120, env=None):
    try:
        done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                              errors='replace', timeout=timeout, env=env)
        output = '\n'.join(l for l in (done.stdout + '\n' + done.stderr).splitlines() if not l.startswith('Picked up '))
        return done.returncode, output.strip()
    except subprocess.TimeoutExpired:
        return 'timeout', f'timed out after {timeout} s'


def default_jar():
    if os.environ.get('ASPOSE_WORDS_JAR'):
        return Path(os.environ['ASPOSE_WORDS_JAR'])
    return Path.home()/'.m2'/'repository'/'com'/'aspose'/'aspose-words'/'26.10'/'aspose-words-26.10-jdk17.jar'


def sections(text):
    found = {}
    for part in re.split(r'(?=<a id="[^"]+"></a>)', text):
        m = re.match(r'<a id="([^"]+)"></a>', part)
        if m:
            found[m.group(1)] = part
    return found


def extension(name):
    return name.rsplit('.', 1)[-1].lower() if '.' in name else ''


READS = re.compile(r'(?:new\s+Document|loadSignatures|removeAllSignatures|DigitalSignatureUtil\.sign|'
                   r'CertificateHolder\.create|new\s+FileInputStream|appendDocument\(\s*new\s+Document)\(\s*"([^"]+)"')


def input_names(code):
    """File names the code may read: literals with a known input type, plus every name it opens."""
    names = {re.split(r'[\\/]', v)[-1] for v in READS.findall(code) if extension(v) in FIXTURE}
    for value in LITERAL.findall(code):
        base = re.split(r'[\\/]', value)[-1]
        if (base and not base.startswith('.') and '%' not in base and ' ' not in base
                and extension(base) in FIXTURE and not OUTPUT_NAME.search(base)):
            names.add(base)
    return names


def usage_arguments(code):
    """Arguments derived from the program's "Usage:" message; None when it reads no arguments."""
    if not re.search(r'\bargs\s*\[\s*\d+\s*\]', code):
        return None
    message = next((v for v in LITERAL.findall(code) if 'usage' in v.lower()), '')
    tokens = re.findall(r'<([^>]+)>', message)
    if not tokens:
        words = message.split(':', 1)[-1].split()
        words = [w for w in words if w not in ('java',) and not w.startswith('[')]
        tokens = words[1:] if words and '.' not in words[0] else words
    argv = []
    for token in tokens:
        choice = token.split('|')[0].strip()
        if re.search(r'\.\w+$', choice):
            argv.append(re.split(r'[\\/]', choice)[-1])
        elif re.search(r'dir|folder', choice, re.I):
            argv.append('out')
        elif re.search(r'pfx|cert', choice, re.I):
            argv.append('certificate.pfx')
        elif re.search(r'output', choice, re.I):
            argv.append('output.docx')
        else:
            argv.append('input.docx')
    return argv


class Runner:
    def __init__(self, jar, work, lib=None):
        self.jar, self.work = jar, work
        self.extra = sorted(lib.glob('*.jar')) if lib and lib.is_dir() else []
        self.tools = work/'_fixtures'
        self.samples = work/'_samples'
        self.tools.mkdir(parents=True)
        code, text = run(['javac', '--release', '17', '-encoding', 'UTF-8', '-cp', str(jar), '-d', str(self.tools),
                          str(HERE/'RuntimeFixtures.java')], self.tools)
        if code != 0:
            sys.exit('Cannot compile RuntimeFixtures.java:\n' + text)
        code, text = self.java(self.tools, 'RuntimeFixtures', 'make', self.samples)
        if code != 0:
            sys.exit('Cannot create the sample files:\n' + text)
        keytool = shutil.which('keytool')
        if keytool:
            run([keytool, '-genkeypair', '-alias', 'test', '-keyalg', 'RSA', '-keysize', '2048', '-validity', '30',
                 '-storetype', 'PKCS12', '-keystore', str(self.samples/'certificate.pfx'), '-storepass', PASSWORD,
                 '-keypass', PASSWORD, '-dname', 'CN=Showcase Test'], self.samples)
            self.java(self.samples, 'RuntimeFixtures', 'sign', self.samples/'input.docx', self.samples/'signed.docx',
                      self.samples/'certificate.pfx', PASSWORD)

    def cp(self, *extra):
        return os.pathsep.join([str(self.jar), *map(str, self.extra), *map(str, extra)])

    def java(self, cwd, cls, *args, classes=None, env=None):
        return run(['java', '-Djava.awt.headless=true', '-cp', self.cp(classes or self.tools), cls, *map(str, args)],
                   cwd, env=env)

    def provide(self, folder, name):
        sample = self.samples/FIXTURE[extension(name)]
        if extension(name) == 'docx' and re.search(r'(^|[^n])signed', name, re.I):
            sample = self.samples/'signed.docx'
        elif extension(name) == 'docx' and 'template' in name.lower():
            sample = self.samples/'template.docx'
        elif extension(name) == 'docx' and SECOND.search(name):
            sample = self.samples/'input2.docx'
        if sample.is_file() and not (folder/name).exists():
            shutil.copy(sample, folder/name)

    def check_file(self, folder, path):
        ext = extension(path.name)
        if path.stat().st_size == 0:
            return 'empty'
        if ext in SIGNATURES:
            head = path.read_bytes()[:8]
            return None if any(head.startswith(s) for s in SIGNATURES[ext]) else 'not a valid ' + ext
        if ext in DOCUMENT_TYPES:
            code, text = self.java(folder, 'RuntimeFixtures', 'open', path)
            return None if code == 0 else 'does not open: ' + first_error(text)
        return None


def first_error(text):
    for line in text.splitlines():
        if re.search(r'Exception|Error|error:', line):
            return line.strip()[:220]
    return (text.splitlines() or [''])[-1][:220]


def local(text, folder):
    """Keep machine-specific paths out of the published report."""
    for base in dict.fromkeys([str(folder), Path(folder).as_posix()]):
        for prefix in (base + '\\', base + '/', base):
            text = text.replace(prefix, '')
    return text.replace(str(Path.home()), '~')


def snapshot(folder):
    return {p: (p.stat().st_size, p.stat().st_mtime_ns) for p in folder.rglob('*') if p.is_file()}


def run_block(runner, cid, index, code, folder):
    """Return (status, note, outputs, console)."""
    cls = (PUBLIC_CLASS.search(code) or [None, 'Example'])[1]
    (folder/'src').mkdir(parents=True)
    (folder/'src'/f'{cls}.java').write_text(code, encoding='utf-8')
    result, text = run(['javac', *LINT, '-cp', runner.cp(), '-d', str(folder/'classes'), str(folder/'src'/f'{cls}.java')], folder)
    text = local(text, folder)
    if result != 0:
        return 'fail', 'does not compile: ' + first_error(text), [], text
    work = folder/'run'
    work.mkdir()
    argv = usage_arguments(code) or []
    for name in input_names(code) | {a for a in argv if extension(a) in FIXTURE and not OUTPUT_NAME.search(a)}:
        runner.provide(work, name)
    before = snapshot(work)
    env = dict(os.environ, PFX_PASSWORD=PASSWORD)
    started = time.time()
    result, text = runner.java(work, cls, *argv, classes=folder/'classes', env=env)
    text = local(text, folder)
    elapsed = time.time() - started
    after = snapshot(work)
    produced = sorted(p for p, info in after.items() if before.get(p) != info)
    outputs, problems = [], []
    for path in produced:
        problem = runner.check_file(folder, path)
        rel = path.relative_to(work).as_posix()
        outputs.append(rel + (f' ({problem})' if problem else ''))
        if problem:
            problems.append(f'{rel}: {problem}')
    args_note = f' with arguments `{" ".join(argv)}`' if argv else ''
    if result == 'timeout':
        return 'fail', f'timed out{args_note}', outputs, text
    if result != 0:
        return 'fail', f'exited with code {result}{args_note}: {first_error(text)}', outputs, text
    if problems:
        return 'fail', '; '.join(problems), outputs, text
    if not produced:
        return 'passed', f'ran in {elapsed:.0f} s{args_note}; no file written (console output only)', outputs, text
    return 'passed', f'ran in {elapsed:.0f} s{args_note}; {len(produced)} valid file(s) written', outputs, text


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('--showcase', type=Path, default=ROOT/'showcase'/'runs'/'published-01'/'showcase.md')
    p.add_argument('--jar', type=Path, default=default_jar())
    p.add_argument('--work', type=Path, default=ROOT/'showcase'/'runs'/'runtime-check')
    p.add_argument('--report', type=Path, help='default: runtime-check.md next to the showcase')
    p.add_argument('--only', action='append', help='run only these query ids (repeatable)')
    p.add_argument('--lib', type=Path, default=ROOT/'showcase'/'runs'/'runtime-lib',
                   help='folder of extra jars for running (default: showcase/runs/runtime-lib, see runtime-deps.xml)')
    a = p.parse_args()
    if not a.jar.is_file():
        sys.exit(f'Jar not found: {a.jar} (run `mvn -B -q compile` in examples/ or set ASPOSE_WORDS_JAR)')
    for tool in ('javac', 'java'):
        if not shutil.which(tool):
            sys.exit(f'{tool} is not on PATH')
    work = a.work.resolve()
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    runner = Runner(a.jar.resolve(), work, a.lib.resolve())
    if not runner.extra:
        print('Note: no extra jars found in', a.lib, '- rendering to PDF or images in evaluation mode needs '
              'FreeHEP EMF (see showcase/scripts/runtime-deps.xml).', flush=True)
    answers = sections(a.showcase.read_text(encoding='utf-8'))
    rows, details = [], []
    for cid, body in answers.items():
        if a.only and cid not in a.only:
            continue
        question = (re.search(r'^### (.+)$', body, re.M) or [None, '?'])[1]
        blocks = FENCE.findall(body)
        if not blocks:
            rows.append((cid, '', 'no code', 'conceptual answer'))
            continue
        for index, code in enumerate(blocks, 1):
            label = str(index) if len(blocks) > 1 else ''
            if cid.startswith('linq-reporting-'):
                status, note, outputs, text = 'see LINQ check', 'run by check_linq_runtime.py', [], ''
            elif SKIP_AI.search(code):
                status, note, outputs, text = 'not run', 'needs an AI provider API key and network access', [], ''
            elif SKIP_UNSAFE.search(code):
                status, note, outputs, text = 'not run', 'starts processes or opens network connections', [], ''
            elif not re.search(r'\bstatic\s+void\s+main\s*\(', code):
                status, note, outputs, text = 'not run', 'fragment without main (not a runnable program)', [], ''
            else:
                status, note, outputs, text = run_block(runner, cid, index, code, work/f'{cid}-{index}')
            rows.append((cid, label, status, note))
            print(cid, label, status, '' if status == 'passed' else note, flush=True)
            if status == 'fail' or outputs:
                details += [f'## {cid}{" block " + label if label else ""}: {question}', '',
                            f'Result: **{status}**: {note}', '']
                if outputs:
                    details += ['Files written: ' + ', '.join(f'`{o}`' for o in outputs), '']
                if status == 'fail' and text:
                    details += ['Console output:', '', '```text', text[-2500:], '```', '']

    counts = {}
    for _, _, s, _ in rows:
        counts[s] = counts.get(s, 0) + 1
    java_version = run(['java', '-version'], work)[1].splitlines()[0]
    try:
        shown = a.showcase.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        shown = a.showcase.name
    summary = ', '.join(f'{v} {k}' for k, v in sorted(counts.items(), key=lambda kv: -kv[1]))
    report = ['# Runtime check (smoke run)', '',
              f'Showcase: `{shown}` · jar: `{a.jar.name}` · Java: `{java_version}` · extra jars: '
              f'{", ".join(f"`{j.name}`" for j in runner.extra) or "none"}', '',
              'Every Java block was compiled with the showcase settings and run against sample inputs made with '
              'Aspose.Words (and a keytool test certificate). Arguments come from each program\'s "Usage:" message. '
              'A block passes when it exits cleanly and every file it writes is valid: documents open in '
              'Aspose.Words; PDF, images and XLSX have the right signature (Aspose.Words for Java cannot load PDF). This shows that the code runs; it does not '
              'check that the output content is what the question asked for. AI answers need an external API key '
              'and are not run; LINQ Reporting answers have their own [runtime check](linq-runtime-check.md). '
              'Without a license, Aspose.Words runs in evaluation mode. '
              'Generated with `python showcase/scripts/check_runtime.py`.', '',
              f'Summary: {summary}.', '',
              '| Case | Block | Result | Notes |', '| --- | --- | --- | --- |']
    report += [f'| {c} | {b} | {s} | {n.replace("|", "/")} |' for c, b, s, n in rows]
    report += ['', *details]
    report_path = a.report or a.showcase.with_name('runtime-check.md')
    report_path.write_text('\n'.join(report).rstrip() + '\n', encoding='utf-8')
    print(f'\nSummary: {summary}\nReport: {report_path.resolve()}')
    if counts.get('fail'):
        sys.exit(1)


if __name__ == '__main__':
    main()
