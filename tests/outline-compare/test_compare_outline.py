import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import compare_outline as co  # noqa: E402


def write(project: pathlib.Path, name: str, text: str) -> pathlib.Path:
    path = project / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = co.main(argv)
    return code, out.getvalue()


SYSTEM_PAPER = r"""\documentclass{acmart}
\begin{document}
\section{Introduction}
%\section{Commented Out}
\input{sections/related}
\section{Formative Study}
\section{The \textsc{Foo} System}
\section[Eval]{User Study}
\section{Discussion and Limitations}
\section{Conclusion}
\section*{Acknowledgments}
\appendix
\section{Interview Protocol}
\end{document}
"""


class CompareOutlineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_reads_inputs_skips_comments_backmatter_and_appendix(self):
        main = write(self.project, "main.tex", SYSTEM_PAPER)
        write(self.project, "sections/related.tex", r"\section{Related Work}")
        sections, warnings = co.read_outline(main)
        self.assertEqual([s["title"] for s in sections],
                         ["Introduction", "Related Work", "Formative Study", "The Foo System",
                          "User Study", "Discussion and Limitations", "Conclusion"])
        self.assertEqual("".join(s["role"] for s in sections), "OLMAFDC")
        self.assertEqual(warnings, [])

    def test_formative_system_paper_matches_chart4blind_exactly(self):
        main = write(self.project, "main.tex", SYSTEM_PAPER)
        write(self.project, "sections/related.tex", r"\section{Related Work}")
        code, out = run([str(main), "--json"])
        result = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(result["spine"], "OLMAFDC")
        self.assertEqual(result["matches"][0]["map"], "S03")
        self.assertEqual(result["matches"][0]["distance"], 0.0)
        self.assertTrue(result["matches"][0]["map_file"].startswith("research/structure-maps/S03-"))

    def test_role_inference_order(self):
        cases = {
            "Study Design": "M", "Design Implications": "D", "Related Work and Background": "L",
            "Findings": "F", "Dataset Construction": "A", "Concluding Remarks": "C", "Ruminations": "?",
            "Ideation of the Interface": "M", "Research Site: A Village": "L", "Usage Scenario": "A",
            "Descriptive Statistics": "F", "Related Research": "L",
        }
        for title, role in cases.items():
            self.assertEqual(co.infer_role(title), role, title)

    def test_sections_after_conclusion_are_treated_as_back_matter(self):
        main = write(self.project, "main.tex",
                     "\\begin{document}\\section{Introduction}\\section{Conclusion}"
                     "\\section{Implementation Details}\\section{Additional Results}\\end{document}")
        sections, warnings = co.read_outline(main)
        self.assertEqual([s["role"] for s in sections], ["O", "C"])
        self.assertTrue(any("after the conclusion" in w and "Additional Results" in w for w in warnings))

    def test_back_matter_statements_are_skipped(self):
        for title in ["Generative AI Use Disclosure", "LLM Usage Statement", "Ethics and Privacy Statement",
                      "Author Contributions", "Funding", "Data Availability", "Conflicts of Interest"]:
            self.assertTrue(co.SKIP.search(title), title)
        for title in ["Problem Statement", "AI Literacy Workshops", "Funding Allocation Study"]:
            self.assertFalse(co.SKIP.search(title), title)

    def test_escaped_characters_kept_in_titles(self):
        self.assertEqual(co.clean_title(r"Discussion \& Implications"), "Discussion & Implications")

    def test_unknown_titles_left_out_and_reported(self):
        main = write(self.project, "main.tex",
                     "\\begin{document}\\section{Introduction}\\section{Ruminations}\\section{Conclusion}\\end{document}")
        code, out = run([str(main)])
        self.assertEqual(code, 0)
        self.assertIn("Collapsed role spine: OC", out)
        self.assertIn("Unrecognized titles", out)
        self.assertIn("Ruminations", out)

    def test_roles_override_and_validation(self):
        main = write(self.project, "main.tex",
                     "\\begin{document}\\section{Introduction}\\section{Ruminations}\\section{Conclusion}\\end{document}")
        _, out = run([str(main), "--roles", "oac", "--json"])
        self.assertEqual(json.loads(out)["spine"], "OAC")
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            run([str(main), "--roles", "OA"])

    def test_include_cycle_and_missing_file_warn(self):
        main = write(self.project, "main.tex", "\\begin{document}\\section{Introduction}\\input{a}\\input{missing}\\end{document}")
        write(self.project, "a.tex", "\\section{Method}\\input{a}")
        sections, warnings = co.read_outline(main)
        self.assertEqual([s["role"] for s in sections], ["O", "M"])
        self.assertTrue(any("repeated" in w for w in warnings))
        self.assertTrue(any("not found: missing" in w for w in warnings))

    def test_include_outside_project_is_ignored(self):
        outside = pathlib.Path(self.tmp.name).parent / "outside_compare_outline.tex"
        main = write(self.project, "main.tex", "\\begin{document}\\section{Introduction}\\input{../outside_compare_outline}\\end{document}")
        sections, warnings = co.read_outline(main)
        self.assertEqual(len(sections), 1)
        self.assertTrue(any("outside project" in w for w in warnings))
        self.assertFalse(outside.exists())

    def test_alignment_describes_differences(self):
        dist, ops = co.alignment("OLAFDC", "OLMAFDC")
        self.assertEqual(dist, 1)
        self.assertEqual(ops, [("only_map", "", "M")])
        self.assertIn("method section your outline lacks", co.describe(ops[0], "S03"))

    def test_vgtc_firstsection_is_read_as_opening(self):
        vgtc = (
            "\\documentclass{vgtc}\n\\begin{document}\n"
            "\\firstsection{Introduction}\n\\maketitle\n"
            "\\section{Related Work}\n\\section{Method}\n"
            "\\section{Design Patterns}\n\\section{Discussion}\n\\section{Conclusion}\n"
            "\\end{document}\n"
        )
        main = write(self.project, "main.tex", vgtc)
        sections, warnings = co.read_outline(main)
        self.assertEqual([s["title"] for s in sections],
                         ["Introduction", "Related Work", "Method", "Design Patterns", "Discussion", "Conclusion"])
        self.assertEqual("".join(s["role"] for s in sections), "OLMADC")
        self.assertEqual(warnings, [])

    def test_journal_backmatter_and_post_bibliography_supplementary_skipped(self):
        journal = (
            "\\documentclass{sn-jnl}\n\\begin{document}\n"
            "\\section{Introduction}\n\\section{Results}\n"
            "\\section{Discussion}\n\\section{Materials and Methods}\n"
            "\\backmatter\n\\bmhead{Supplementary information}\n\\bibliography{refs}\n"
            "\\section{Conceptual basis for the evaluation dimensions}\n"
            "\\section{Study overview and estimand}\n"
            "\\end{document}\n"
        )
        main = write(self.project, "main.tex", journal)
        sections, warnings = co.read_outline(main)
        self.assertEqual([(s["role"], s["title"]) for s in sections],
                         [("O", "Introduction"), ("F", "Results"),
                          ("D", "Discussion"), ("M", "Materials and Methods")])
        self.assertEqual(warnings, [])

    def test_method_setup_headings_and_user_study_before_results(self):
        for title in ["Experimental Setup", "Study Overview and Estimand", "Evaluation Setup"]:
            self.assertEqual(co.infer_role(title), "M", title)
        self.assertEqual(co.infer_role("Studying the films with viewers"), "?")
        split_study = (
            "\\begin{document}\\section{Introduction}\\section{Related Work}"
            "\\section{SocialWeave Design}\\section{User Study}\\section{Results}"
            "\\section{Discussion}\\section{Conclusion}\\end{document}"
        )
        main = write(self.project, "split.tex", split_study)
        sections, _ = co.read_outline(main)
        self.assertEqual("".join(s["role"] for s in sections), "OLAMFDC")

    def test_project_dir_resolves_nested_main_includes(self):
        main = write(self.project, "sub/MAIN.tex",
                     "\\begin{document}\\input{sub/Writing/1-intro}\\input{../escape}\\end{document}")
        write(self.project, "sub/Writing/1-intro.tex", "\\section{Introduction}\\section{Conclusion}")
        code, out = run([str(main), "--project-dir", str(self.project), "--json"])
        result = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(result["spine"], "OC")
        self.assertTrue(any("outside project" in w for w in result["warnings"]))


if __name__ == "__main__":
    unittest.main()
