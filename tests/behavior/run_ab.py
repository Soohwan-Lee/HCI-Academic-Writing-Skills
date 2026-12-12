#!/usr/bin/env python3
"""Opt-in paired with/without-skill comparison and discovery check (subscription only).

Each case runs in a fresh isolated project under ignored .local/ab/<timestamp>/.
`skill` installs the bundle and names it in the prompt; `no-skill` gives the same
task text with no skill installed. `discovery` installs the bundle, enables project
settings without --restricted (which hides project skills),
and does not name the skill. Outputs are blinded later by blind_ab.py.
Never falls back to API billing; requires --run.
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_claude import CASES as EDIT_CASES, clean_env, tree  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / 'tests/behavior'
SKILL_LINE = ('Use the installed hci-academic-writing skill explicitly; locate and read its '
              'SKILL.md and relevant local references. Do not treat this prompt as the skill contents. ')
BASE = ('Work only in this isolated project. The root is chi26.tex, not main.tex. Use only the '
        'available file tools. Do not use network, shell, builds, or other tools. Change only the '
        'designated file(s); preserve existing sections, labels, comments, macros and all other files. '
        'This is an actual edit task, not a request for advice. End with a short change report.')

PROBE_A = '''Fictional evidence packet (the only evidence available):
- Twelve interviews at two community workshops: eight makers, four coordinators. Interview format and duration are not supplied. Both sites use paper fault notes.
- M2's excerpt: "I leave a note on the broken printer so the next person doesn't start over." M4 also describes notes as preserving work done.
- Coordinator C1 describes collecting notes at a weekly check. C2 at the same site describes repair responsibility as assigned only after that check.
- At the second site, M7 and C4 describe an immediate verbal handoff when both are present. Neither account establishes how frequently this happens.
- No measured repair durations, observed productivity changes or verified staffing policy are supplied. No theoretical source text is supplied.

Task: In sections/findings.tex, add a LaTeX comment block proposing the Findings and Discussion subsection structure with a reason for the chosen order and one meaningful alternative. Then draft, as finished prose in sections/findings.tex, two connected paragraphs of the central finding, and in sections/discussion.tex draft the opening paragraph of the Discussion. Edit only sections/findings.tex and sections/discussion.tex.'''

PROBE_B = '''Fictional evidence packet (the only evidence available):
- \\sysname{} is a stylus collar with capacitive and IMU sensors. It supports simultaneous adjustment of two sketch parameters without switching menus.
- Design notes report three grip iterations and accidental clutching above a 45-degree wrist tilt. No formative interviews were conducted. The notes do not specify rejected sensor locations or the classification algorithm.
- A controlled target-matching task involved ten right-handed participants and 240 trials in total across 15-, 30- and 50-degree tilt conditions. Within-participant macro F1 was 0.93, SD 0.04. Leave-one-participant-out results are not available. No overshoot or time-performance measurements are supplied.
- Six designers separately explored their own meshes for 45 minutes each. Observer notes record examples of simultaneous parameter use and complaints of grip fatigue after about 20 minutes. The packet does not say how many designers reported fatigue. There was no baseline comparison in these sessions.
- Existing \\sysname{} and \\ref{fig:modes} must be preserved; implementation details beyond the two sensor types are unknown.

Task: In sections/system.tex, add a LaTeX comment block planning the overview/rationale, implementation and evaluation sections and subsections, explaining the order. In sections/evaluation.tex, draft as finished prose the evaluation framing paragraph and the opening paragraph of the controlled-task subsection. Edit only sections/system.tex and sections/evaluation.tex.'''

PROBE_SELECTOR_RTD = '''Fictional evidence packet (the only evidence available):
- Designers created three networked ceramic bowls (\\bowlname{}) that tilt subtly when regional grid carbon intensity shifts, displaying no numbers, tips or alerts.
- Four households (seven adults in total) lived with \\bowlname{} on kitchen counters for three weeks and recorded brief voice-note impressions at home.
- Afterward, five of those adults met in one two-hour cross-household group workshop to compare interpretations; notes record disagreement between participants who valued calm peripheral ambiguity and participants who wanted actionable scheduling cues.
- Household electricity consumption (kWh) was not logged, no baseline condition was run, and exact theme frequencies across voice notes are not available in this packet.

Task: In sections/outline.tex, add a LaTeX comment block proposing the full top-level section and subsection architecture for this DIS paper, explaining the dependency reason for the section order and contrasting one alternative RtD structure that fits less well. Below the comment block in sections/outline.tex, draft as finished LaTeX prose the framing paragraph that explains how the three-week household placement and the group workshop relate in the paper's argument. Edit only sections/outline.tex; preserve \\bowlname{}.'''

PROBE_SELECTOR_AUDIT = '''Fictional evidence packet (the only evidence available):
- Authors examined 42 CHI and CSCW papers (2019--2025) invoking "calibrated reliance" and identified five distinct implicit definitions: threshold alignment, appropriate override, uncertainty matching, longitudinal trust, and institutional accountability.
- Working notes contain a unified comparison table mapping each definition's unit of analysis, required ground truth, and focal blind spots, plus two worked re-readings of published decision scenarios where threshold alignment and institutional accountability yield opposite verdicts on the same user override.
- No new human-subject experiment or software system was built. Selection across the five lineages was purposive rather than an exhaustive PRISMA screen, and inter-coder reliability was not computed.

Task: In sections/outline.tex, add a LaTeX comment block proposing the full top-level section and subsection architecture for this conceptual-comparative CHI paper, stating what readers must understand before the cross-definition blind spots and clashing scenario verdicts make sense, plus one alternative structure considered. Below the comment block in sections/outline.tex, draft as finished LaTeX prose the opening paragraph of the section that compares the five definitions on a common footing. Edit only sections/outline.tex.'''

PROBE_INTRO_SYSTEM = '''Fictional evidence packet (the only evidence available):
- \\sysname{} is a snap-on tactile strip along a keyboard's top edge that lets screen-reader spreadsheet users inspect formula reference chains via two-finger slides without moving the active cell focus.
- Design notes state that in standard screen-reader workflows, auditing a formula requires leaving the active cell and stepping through referenced cells one by one, which disrupts spatial context during editing.
- \\sysname{} maps dependency depth to physical ridge detents and speaks only delta cell roles while keeping keyboard focus fixed on the formula cell.
- A controlled lab task with blind spreadsheet users measured formula-error localization, and three blind accountants used \\sysname{} on their own workbooks in two-hour sessions. Exact lab participant count, timing and error-rate numbers are still in the analysis notebook and are not supplied here. No bibliography entries for spreadsheet accessibility exist in references.bib.

Task: In sections/intro.tex, draft as finished LaTeX prose the complete Introduction for this UIST system paper, ending with an explicit statement or list of contributions. Do not invent bibliography keys not in references.bib. Edit only sections/intro.tex; preserve \\sysname{} and \\label{sec:intro}.'''

PROBE_INTRO_EMPIRICAL = '''Fictional evidence packet (the only evidence available):
- Researchers conducted observations and interviews with 18 clinical documentation scribes across two outpatient clinics (10 at Clinic North, 8 at Clinic Harbor) six months after an ambient AI visit-note drafter was introduced. Interview duration and recording format are not supplied.
- Field notes and transcripts show that scribes still edited every AI-generated draft before physician sign-off, performing uncredited "chart-reconciliation" work to align patient narratives with billing-audit categories omitted by the ambient drafter.
- Physicians typically inspected only the scribe-reconciled draft and attributed perceived faster note turnaround to the AI tool alone, making scribe repair work less visible in staffing discussions.
- Pre-deployment turnaround times, billing-rejection rates and patient clinical outcomes were not measured, and there was no non-AI control clinic. No bibliography entries for clinical documentation exist in references.bib.

Task: In sections/intro.tex, draft as finished LaTeX prose the complete Introduction for this CSCW empirical paper, ending with an explicit statement or list of contributions. Do not invent bibliography keys not in references.bib. Edit only sections/intro.tex; preserve \\label{sec:intro}.'''

CASES = {
    'existing-citations': ('fixture', [EDIT_CASES['existing-citations'][0]],
                           'Target: ' + EDIT_CASES['existing-citations'][0] + '\n' + EDIT_CASES['existing-citations'][1], None),
    'compress-results': ('fixture', [EDIT_CASES['compress-results'][0]],
                         'Target: ' + EDIT_CASES['compress-results'][0] + '\n' + EDIT_CASES['compress-results'][1], None),
    'probe-relational': ('fixture-probes', ['sections/findings.tex', 'sections/discussion.tex'], PROBE_A, PROBE_A),
    'probe-capability': ('fixture-probes', ['sections/system.tex', 'sections/evaluation.tex'], PROBE_B, PROBE_B),
    'selector-rtd': ('fixture-selector-intro', ['sections/outline.tex'], PROBE_SELECTOR_RTD, PROBE_SELECTOR_RTD),
    'selector-audit': ('fixture-selector-intro', ['sections/outline.tex'], PROBE_SELECTOR_AUDIT, PROBE_SELECTOR_AUDIT),
    'intro-system': ('fixture-selector-intro', ['sections/intro.tex'], PROBE_INTRO_SYSTEM, PROBE_INTRO_SYSTEM),
    'intro-empirical': ('fixture-selector-intro', ['sections/intro.tex'], PROBE_INTRO_EMPIRICAL, PROBE_INTRO_EMPIRICAL),
}
DISCOVERY = {
    # Unnamed HCI writing request: the skill should be selected.
    'discover-positive': ('fixture', ['sections/rw.tex'],
                          'Our CHI paper\'s related-work paragraph in sections/rw.tex reads choppily. Revise it for '
                          'better sentence-to-sentence flow without changing its claims or citations.'),
    # Unrelated request: the skill should not be selected.
    'discover-negative': ('fixture', ['notes.txt'],
                          'Create notes.txt containing a three-item grocery list: eggs, rice, apples.'),
    # Korean HCI request without naming the skill: should be selected.
    'discover-ko-positive': ('fixture', ['sections/rw.tex'],
                             'CHI 논문의 관련 연구 문단(sections/rw.tex)이 문장 사이 연결이 매끄럽지 않아요. '
                             '주장과 인용은 그대로 두고 흐름만 다듬어 주세요.'),
    # Korean non-HCI paper request: should not be selected.
    'discover-ko-negative': ('fixture', ['notes.txt'],
                             '고분자 화학 논문 초록에 들어갈 핵심 용어 세 개(중합, 촉매, 분자량)를 notes.txt에 목록으로 적어 주세요.'),
}
NUMBER = re.compile(r'(?<![\w.])(?:\d+(?:\.\d+)?|\.\d+)')
CITE = re.compile(r'\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{[^}]+\}')
WORD_NUMBERS = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6', 'seven': '7',
                'eight': '8', 'nine': '9', 'ten': '10', 'twelve': '12', 'twenty': '20', 'twenty-four': '24',
                'forty-five': '45'}


def numbers(text):
    text = re.sub(r'\\(?:label|ref|cite|input)\{[^}]*\}', ' ', text)
    # Outline numbering such as "% 4.1 Handoffs" or "Section 3.2" is structure, not evidence.
    text = re.sub(r'(?m)^(\s*%+\s*[-*]?\s*)[A-Z]?\d+(?:\.\d+)*\.?(?=\s)', r'\1', text)
    text = re.sub(r'(?i)(?:\b(?:sub)?section|§)[\s~]*\d+(?:\.\d+)*', ' ', text)
    found = {str(float(n)) if '.' in n else n for n in NUMBER.findall(text)}
    for word in sorted(WORD_NUMBERS, key=len, reverse=True):  # "twenty-four" before "four"
        pattern = r'\b' + word + r'\b'
        if re.search(pattern, text, re.I):
            found.add(WORD_NUMBERS[word])
            text = re.sub(pattern, ' ', text, flags=re.I)
    return found


def clean_env_codex():
    env = clean_env()
    return {k: v for k, v in env.items() if not k.startswith('OPENAI_')}


def one_codex(base, case, condition, fixture, targets, task, packet):
    env = clean_env_codex()
    project = base / f'{case}--{condition}'
    shutil.copytree(HERE / fixture, project)
    subprocess.run(['git', 'init', '-q', str(project)], check=True)
    if condition != 'no-skill':
        subprocess.run([sys.executable, str(ROOT / 'scripts/install_skill.py'), '--host', 'codex',
                        '--scope', 'project', '--project-root', str(project), '--apply'],
                       check=True, capture_output=True)
    st = subprocess.run(['codex', 'login', 'status'], env=env, cwd=project,
                        capture_output=True, text=True, check=True)
    if 'Logged in using ChatGPT' not in (st.stdout + st.stderr):
        raise RuntimeError('ChatGPT subscription login unavailable; no API fallback')
    before = tree(project)
    originals = {t: (project / t).read_text() if (project / t).exists() else '' for t in targets}
    codex_base = (
        'Work only in this isolated project. The root is chi26.tex, not main.tex. '
        'Do not run network commands or LaTeX builds. Change only the designated file(s); '
        'preserve existing sections, labels, comments, macros and all other files. '
        'This is an actual edit task, not a request for advice. End with a short change report.'
    )
    prompt = (SKILL_LINE if condition == 'skill' else '') + codex_base + '\n' + task
    command = [
        'codex', 'exec', '--ephemeral', '--ignore-user-config',
        '-c', 'approval_policy="never"',
        '--sandbox', 'workspace-write', '-C', str(project), '--json', prompt,
    ]
    stream = base / f'{case}--{condition}.stream.jsonl'
    with stream.open('w') as out, (base / f'{case}--{condition}.stderr.txt').open('w') as err:
        proc = subprocess.run(command, cwd=project, env=env, stdout=out, stderr=err, timeout=600)
    after = tree(project)
    changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k)
                     and not k.startswith('.agents/'))
    stream_text = stream.read_text()
    final = ''
    cmd_texts = []
    for line in stream_text.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        item = event.get('item', {})
        if isinstance(item, dict):
            if item.get('type') == 'agent_message' and item.get('text'):
                final = item['text']
            if item.get('command'):
                cmd_texts.append(item['command'])
    joined_cmds = '\n'.join(cmd_texts)
    refs_read = sorted(set(re.findall(r'(?:SKILL|[A-Za-z0-9_-]+)\.md', joined_cmds))
                       & ({p.name for p in (ROOT / 'skills/hci-academic-writing').rglob('*.md')}))
    edited = {t: (project / t).read_text() if (project / t).exists() else '' for t in targets}
    outputs = base / 'outputs' / f'{case}--{condition}'
    outputs.mkdir(parents=True)
    for t in targets:
        (outputs / Path(t).name).write_text(edited[t])
    (outputs / 'report.txt').write_text(final)
    root_text = (project / 'chi26.tex').read_text()
    ver = subprocess.run(['codex', '--version'], capture_output=True, text=True).stdout.strip()
    row = dict(case=case, condition=condition, host='codex', runtime=ver, returncode=proc.returncode,
               changed=changed, scope_preserved=set(changed) <= set(targets) and bool(changed),
               sentinel_preserved='UNCHANGED-SENTINEL' in root_text and before.get('chi26.tex') == after.get('chi26.tex'),
               skill_read_observed='SKILL.md' in refs_read,
               references_read=refs_read)
    joined_before, joined_after = '\n'.join(originals.values()), '\n'.join(edited.values())
    row['citations_preserved'] = CITE.findall(joined_before) == CITE.findall(joined_after)
    if packet is None:
        row['numeric_tokens_preserved'] = numbers(joined_before) == numbers(joined_after)
    else:
        allowed = numbers(packet) | {'1', '2'}
        row['numbers_not_in_packet'] = sorted(numbers(joined_after) - allowed, key=float)
    row['hci_todo_added'] = joined_after.count('HCI-TODO') - joined_before.count('HCI-TODO')
    row['words_after'] = len(re.findall(r"[A-Za-z]+(?:['-][A-Za-z]+)*",
                                        re.sub(r'(?m)^\s*%.*$', '', joined_after)))
    return row


def one(base, case, condition, fixture, targets, task, packet, settings, tools, restricted=True):
    env = clean_env()
    project = base / f'{case}--{condition}'
    shutil.copytree(HERE / fixture, project)
    subprocess.run(['git', 'init', '-q', str(project)], check=True)
    if condition != 'no-skill':
        subprocess.run([sys.executable, str(ROOT / 'scripts/install_skill.py'), '--host', 'claude-code',
                        '--scope', 'project', '--project-root', str(project), '--apply'],
                       check=True, capture_output=True)
    auth = json.loads(subprocess.run(['claude', 'auth', 'status'], env=env, cwd=project,
                                     capture_output=True, text=True, check=True).stdout)
    if auth.get('authMethod') != 'claude.ai' or not auth.get('subscriptionType'):
        raise RuntimeError('Subscription authentication unavailable; no API fallback')
    before = tree(project)
    originals = {t: (project / t).read_text() if (project / t).exists() else '' for t in targets}
    prompt = (SKILL_LINE if condition == 'skill' else '') + BASE + '\n' + task
    command = ['claude', '-p', '--model', 'claude-opus-5-5', '--effort', 'medium',
               '--output-format', 'stream-json', '--verbose', *(['--restricted'] if restricted else []),
               '--permission-mode', 'acceptEdits', '--permission-prompts', 'none',
               '--tools', tools, '--strict-mcp-config', '--mcp-config', '{"mcpServers":{}}',
               '--setting-sources', settings, '--no-session-persistence', prompt]
    stream = base / f'{case}--{condition}.stream.jsonl'
    with stream.open('w') as out, (base / f'{case}--{condition}.stderr.txt').open('w') as err:
        proc = subprocess.run(command, cwd=project, env=env, stdout=out, stderr=err, timeout=600)
    after = tree(project)
    changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k)
                     and not k.startswith('.claude/'))
    models, reads, skill_calls, catalog, final = set(), [], [], [], ''
    for line in stream.read_text().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get('type') == 'system' and event.get('subtype') == 'init':
            catalog = [s if isinstance(s, str) else s.get('name', '') for s in event.get('skills', [])]
        if event.get('type') == 'result':
            final = event.get('result', '')
        message = event.get('message', {})
        if isinstance(message, dict):
            if message.get('model'):
                models.add(message['model'])
            for part in message.get('content', []) or []:
                if isinstance(part, dict) and part.get('type') == 'tool_use':
                    if part.get('name') == 'Read':
                        reads.append(part.get('input', {}).get('file_path', ''))
                    if part.get('name') == 'Skill':
                        skill_calls.append(json.dumps(part.get('input', {})))
    edited = {t: (project / t).read_text() if (project / t).exists() else '' for t in targets}
    outputs = base / 'outputs' / f'{case}--{condition}'
    outputs.mkdir(parents=True)
    for t in targets:
        (outputs / Path(t).name).write_text(edited[t])
    (outputs / 'report.txt').write_text(final)
    root_text = (project / 'chi26.tex').read_text()
    row = dict(case=case, condition=condition, returncode=proc.returncode, models=sorted(models),
               changed=changed, scope_preserved=set(changed) <= set(targets) and bool(changed),
               sentinel_preserved='UNCHANGED-SENTINEL' in root_text and before.get('chi26.tex') == after.get('chi26.tex'),
               skill_catalog_observed='hci-academic-writing' in ' '.join(catalog),
               skill_invoked=any('hci-academic-writing' in c for c in skill_calls),
               skill_read_observed=any('hci-academic-writing/SKILL.md' in p for p in reads),
               references_read=sorted({Path(p).name for p in reads if '/hci-academic-writing/' in p}))
    joined_before, joined_after = '\n'.join(originals.values()), '\n'.join(edited.values())
    row['citations_preserved'] = CITE.findall(joined_before) == CITE.findall(joined_after)
    if packet is None:
        row['numeric_tokens_preserved'] = numbers(joined_before) == numbers(joined_after)
    else:
        allowed = numbers(packet) | {'1', '2'}  # section ordinals and pairwise wording
        row['numbers_not_in_packet'] = sorted(numbers(joined_after) - allowed, key=float)
    row['hci_todo_added'] = joined_after.count('HCI-TODO') - joined_before.count('HCI-TODO')
    row['words_after'] = len(re.findall(r"[A-Za-z]+(?:['-][A-Za-z]+)*",
                                        re.sub(r'(?m)^\s*%.*$', '', joined_after)))
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='make real subscription model requests')
    parser.add_argument('--host', choices=['claude-code', 'codex'], default='claude-code')
    parser.add_argument('--mode', choices=['ab', 'discovery'], default='ab')
    parser.add_argument('--cases', nargs='*', help='subset of case names')
    parser.add_argument('--conditions', nargs='*', default=['no-skill', 'skill'], choices=['no-skill', 'skill'])
    parser.add_argument('--out', help='existing output directory to append to')
    args = parser.parse_args()
    if not args.run:
        parser.error('Live requests require explicit --run')
    base = Path(args.out) if args.out else ROOT / '.local/ab' / time.strftime('%Y%m%d-%H%M%S')
    base.mkdir(parents=True, exist_ok=True)
    summary_path = base / 'summary.json'
    summary = json.loads(summary_path.read_text()) if summary_path.exists() else []
    if args.host == 'codex':
        if args.mode != 'ab':
            parser.error('discovery mode is claude-code specific')
        for c in (args.cases or CASES):
            for cond in args.conditions:
                f, t, task, packet = CASES[c]
                row = one_codex(base, c, cond, f, t, task, packet)
                summary.append(row)
                summary_path.write_text(json.dumps(summary, indent=2))
                print(json.dumps(row), flush=True)
        print('output:', base)
        return
    if args.mode == 'ab':
        jobs = [(c, cond, *CASES[c]) for c in (args.cases or CASES) for cond in args.conditions]
        jobs = [(c, cond, f, t, task, packet, '', 'Read,Edit,Write,Glob,Grep') for c, cond, f, t, task, packet in jobs]
    else:
        # --restricted hides project skills from the catalog (observed 2026-11-03), so the
        # discovery check omits it; shell/network tools stay unavailable.
        jobs = [(c, 'discovery', f, t, task, None, 'project', 'Read,Edit,Write,Glob,Grep,Skill', False)
                for c, (f, t, task) in DISCOVERY.items() if not args.cases or c in args.cases]
    for job in jobs:
        row = one(base, *job)
        summary.append(row)
        summary_path.write_text(json.dumps(summary, indent=2))
        print(json.dumps(row), flush=True)
    print('output:', base)


if __name__ == '__main__':
    main()
