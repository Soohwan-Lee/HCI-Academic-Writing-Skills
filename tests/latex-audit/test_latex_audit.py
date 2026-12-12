"""Isolated lexical fixtures; no user manuscript changes or network access."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[1] / 'skills/hci-academic-writing/scripts/latex_audit.py'
spec = importlib.util.spec_from_file_location('latex_audit', SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AuditTests(unittest.TestCase):
    def temporary(self, content, files=None):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        (root / 'main.tex').write_text(content)
        for name, value in (files or {}).items():
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(value)
        return mod.audit(root / 'main.tex')

    def test_valid_acm_and_no_mutation(self):
        fixture = HERE / 'fixtures/valid'
        before = {str(p): p.read_bytes() for p in fixture.rglob('*') if p.is_file()}
        result = mod.audit(fixture / 'main.tex')
        self.assertEqual(result['errors'], 0)
        self.assertEqual(len(result['files']), 3)
        self.assertEqual([i['code'] for i in result['issues']], ['todo'])
        self.assertEqual(before, {str(p): p.read_bytes() for p in fixture.rglob('*') if p.is_file()})

    def test_broken_static_errors(self):
        result = mod.audit(HERE / 'fixtures/broken/main.tex')
        self.assertEqual({i['code'] for i in result['issues']}, {
            'duplicate_label', 'missing_tex', 'cyclic_include', 'duplicate_bib_key',
            'unresolved_citation', 'unresolved_reference'})
        self.assertEqual(result['errors'], 6)

    def test_literal_content_and_comments_are_ignored(self):
        result = self.temporary(r'''% \ref{bad}
\begin{minted}{tex}
\cite{bad}\input{bad} TODO
\end{minted}
\verb|\label{x}| \verb*+\cite{bad}+
\label{good}\ref{good} \\ref{not-a-command}
''')
        self.assertEqual(result['issues'], [])

    def test_bib_comments_and_optional_citations(self):
        result = self.temporary(r'\addbibresource[location=local]{r.bib}\parencite[see][p. 2]{a,b}\nocite{*}',
          {'r.bib': '% @article{fake,}\n@comment{ @book{nested,} }\n@string{x="foo"}\n@book{a,title={nested {braces}}}\n@article(b,title={Parentheses})'})
        self.assertEqual(result['issues'], [])
        keys = list(mod.bib_keys('@comment{@book{fake,}}\n@book{real,title={x}}'))
        self.assertEqual([x[0] for x in keys], ['real'])

    def test_dynamic_paths_and_conditional_code_warn(self):
        result = self.temporary(r'\input{\chapterfile}\ifdefined\draft\input{draft}\fi\ref{generated}')
        self.assertEqual(result['errors'], 0)
        self.assertIn('unsupported_dynamic_include', [x['code'] for x in result['issues']])
        self.assertTrue(all(x['severity'] == 'warning' for x in result['issues']))

    def test_paths_resolve_from_project_and_do_not_escape(self):
        result = self.temporary(r'\input{sections/a}', {'sections/a.tex': r'\input{sections/b}', 'sections/b.tex': r'\label{x}\ref{x}'})
        self.assertEqual(result['errors'], 0)
        self.assertEqual(len(result['files']), 3)
        escaped = self.temporary(r'\input{../outside}\ref{unknown}')
        self.assertEqual(escaped['errors'], 0)
        self.assertIn('outside_project', [x['code'] for x in escaped['issues']])

    def test_bibitem_and_external_labels(self):
        result = self.temporary(r'\bibitem[Author]{a}\cite{a}\externaldocument{elsewhere}\ref{external}')
        self.assertEqual(result['errors'], 0)
        self.assertIn('unresolved_reference', [x['code'] for x in result['issues']])

    def test_after_document_end_and_import_uncertainty(self):
        result = self.temporary(r'\label{a}\ref{a}\end{document}\input{draft}\cite{bad}')
        self.assertEqual(result['issues'], [])
        result = self.temporary(r'\import{sections/}{chapter.tex}\ref{imported}')
        self.assertEqual(result['errors'], 0)
        self.assertIn('unsupported_execution', [x['code'] for x in result['issues']])

    def test_missing_root_and_cli_exit_status(self):
        with tempfile.TemporaryDirectory() as directory:
            result = mod.audit(Path(directory) / 'missing.tex')
            self.assertEqual(result['errors'], 1)
        for name, code in [('valid', 0), ('broken', 1)]:
            run = subprocess.run([sys.executable, str(SCRIPT), str(HERE / 'fixtures' / name / 'main.tex'), '--json'], capture_output=True, text=True)
            self.assertEqual(run.returncode, code)
            self.assertIn('scope', json.loads(run.stdout))

    def test_hci_todo_category_message_and_no_duplicate(self):
        result = self.temporary(r'''\begin{document}
% HCI-TODO[evidence]: verify the condition contrast
\input{sections/rw}
% TODO: plain author note
\end{document}
% HCI-TODO[literature]: notes after the document remain authoring reminders
''', {'sections/rw.tex': '% HCI-TODO: no category given\nText.\n'})
        marks = [(i['code'], i['file'], i['line'], i['message']) for i in result['issues']]
        self.assertEqual(marks, [
            ('hci_todo', 'main.tex', 2, '[evidence] verify the condition contrast'),
            ('hci_todo', 'main.tex', 6, '[literature] notes after the document remain authoring reminders'),
            ('todo', 'main.tex', 4, 'Authoring marker: TODO'),
            ('hci_todo', 'sections/rw.tex', 1, '[unspecified] no category given')])

    def test_todos_cli_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'main.tex'
            root.write_text('\\begin{document}\n% HCI-TODO[evidence]: verify N\n'
                            '% HCI-TODO[evidence]: verify p\n\\ref{missing}\n\\end{document}\n')
            run = subprocess.run([sys.executable, str(SCRIPT), str(root), '--todos'],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout)
            self.assertNotIn('unresolved_reference', run.stdout)
            self.assertIn('main.tex:2 [hci_todo] [evidence] verify N', run.stdout)
            self.assertIn('2 unresolved marker(s) in 1 TeX files (evidence: 2)', run.stdout)
            data = json.loads(subprocess.run([sys.executable, str(SCRIPT), str(root), '--todos', '--json'],
                                             capture_output=True, text=True).stdout)
            self.assertEqual(data['summary'], {'evidence': 2})

    def test_todos_reports_unreadable_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'main.tex'
            root.write_text('\\begin{document}\n\\input{sections/missing}\n% HCI-TODO[evidence]: x\n\\end{document}\n')
            run = subprocess.run([sys.executable, str(SCRIPT), str(root), '--todos'],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 1, run.stdout)
            self.assertIn('[missing_tex]', run.stdout)
            self.assertIn('Incomplete', run.stdout)
            missing = subprocess.run([sys.executable, str(SCRIPT), str(Path(directory) / 'nope.tex'), '--todos'],
                                     capture_output=True, text=True)
            self.assertEqual(missing.returncode, 1, missing.stdout)

    def test_bib_percent_in_url_and_paren_entry(self):
        bib = (
            '% @article{fake,}\n'
            '@comment{ @book{ignored, title={nested}} }\n'
            '@misc{withpct, url={https://example.com/a%20b}, note={95% accuracy}}\n'
            '@article(paren, title={Parentheses ) inside {braces}})\n'
            '@article{after, title={Survives percent}}\n'
        )
        result = self.temporary(r'\bibliography{r}\cite{withpct,paren,after}', {'r.bib': bib})
        self.assertEqual(result['issues'], [])

    def test_dotted_include_and_bib_paths(self):
        result = self.temporary(
            r'\input{sections/01.intro}\bibliography{refs.2026}\cite{k1}',
            {
                'sections/01.intro.tex': r'\label{sec:intro}\ref{sec:intro}',
                'refs.2026.bib': '@article{k1, title={Ok}}',
            },
        )
        self.assertEqual(result['issues'], [])
        self.assertEqual(len(result['files']), 2)
        self.assertEqual(result['bibliographies'], ['refs.2026.bib'])

    def test_input_prefers_tex_suffix_like_tex(self):
        result = self.temporary(
            r'\input{foo}\ref{x}',
            {'foo': 'no label here', 'foo.tex': r'\label{x}'},
        )
        self.assertEqual(result['issues'], [])
        self.assertIn('foo.tex', result['files'])

    def test_bib_commented_field_line_with_unbalanced_brace(self):
        bib = (
            '@article{k1,\n'
            '  % title={old {draft,\n'
            '  title={New}, note={50% done}}\n'
            '@article{k2, title={x}}\n'
        )
        result = self.temporary(r'\bibliography{r}\cite{k1,k2}', {'r.bib': bib})
        self.assertEqual(result['issues'], [])

    def test_math_iff_not_treated_as_conditional(self):
        result = self.temporary(r'$A \iff B$ \ref{missing}')
        self.assertEqual(result['errors'], 1)
        self.assertEqual(
            [(i['severity'], i['code']) for i in result['issues']],
            [('error', 'unresolved_reference')],
        )

    def test_whitespace_labels_trailing_commas_and_extended_commands(self):
        result = self.temporary(
            r'\label{ fig:a }\bibitem{ k1 }\subref{fig:a,}\cpageref{fig:a}\Citeauthor{k1,}\footcite{k1}'
        )
        self.assertEqual(result['issues'], [])


if __name__ == '__main__':
    unittest.main()
