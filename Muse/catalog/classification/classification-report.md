# Atlas Skills — revisão semântica do catálogo Muse

- Total processado: **3.500 skills**
- Fonte: conteúdo dos arquivos SKILL.md, nome, descrição e caminho.
- Método: pontuação heurística por termos e contexto textual; não é revisão humana nem validação de segurança/licença.
- Estado: content_scanned_heuristic_requires_human_review.

## Distribuição final

- Orquestração: **489**
- Engenharia: **1073**
- Automação: **126**
- Segurança: **140**
- Dados: **143**
- Conteúdo: **499**
- Crescimento: **268**
- Fundação: **762**

## Revisão da categoria Fundação
- Fundação após varredura: **762**
- Skills redistribuídas para outra categoria: **1863**
- Classificações com baixa confiança: **253**

## Movimentações entre categorias

- Automação → Conteúdo: **2**
- Automação → Crescimento: **1**
- Automação → Engenharia: **19**
- Automação → Fundação: **4**
- Automação → Orquestração: **4**
- Automação → Segurança: **4**
- Conteúdo → Crescimento: **6**
- Conteúdo → Dados: **4**
- Conteúdo → Engenharia: **35**
- Conteúdo → Fundação: **24**
- Conteúdo → Orquestração: **12**
- Conteúdo → Segurança: **3**
- Crescimento → Automação: **1**
- Crescimento → Conteúdo: **11**
- Crescimento → Engenharia: **3**
- Crescimento → Fundação: **2**
- Crescimento → Orquestração: **9**
- Crescimento → Segurança: **1**
- Dados → Automação: **1**
- Dados → Conteúdo: **4**
- Dados → Crescimento: **11**
- Dados → Engenharia: **31**
- Dados → Fundação: **24**
- Dados → Orquestração: **5**
- Dados → Segurança: **1**
- Engenharia → Automação: **2**
- Engenharia → Conteúdo: **26**
- Engenharia → Crescimento: **2**
- Engenharia → Dados: **4**
- Engenharia → Fundação: **52**
- Engenharia → Orquestração: **18**
- Engenharia → Segurança: **9**
- Fundação → Automação: **88**
- Fundação → Conteúdo: **333**
- Fundação → Crescimento: **198**
- Fundação → Dados: **102**
- Fundação → Engenharia: **750**
- Fundação → Orquestração: **313**
- Fundação → Segurança: **79**
- Orquestração → Automação: **1**
- Orquestração → Conteúdo: **6**
- Orquestração → Crescimento: **1**
- Orquestração → Engenharia: **24**
- Orquestração → Fundação: **6**
- Orquestração → Segurança: **1**
- Segurança → Dados: **1**
- Segurança → Engenharia: **8**
- Segurança → Fundação: **9**
- Segurança → Orquestração: **3**

## Arquivos
- skills-classified.csv — inventário com categoria, categoria secundária, pontuação e termos encontrados.
- skills-classified.json — inventário estruturado completo.
- duplicates-review.json — lista de duplicatas preservada.

## Limitações
- A classificação é automatizada e baseada em correspondência textual; nomes ambíguos podem gerar erros.
- Classificações de baixa confiança e categorias Segurança/Orquestração devem passar por revisão humana antes de ativação.
- Nenhuma skill foi executada nem promovida para o conjunto ativo.

## Licenças lidas diretamente dos arquivos de origem

- Skills com licença declarada: **584**
- Skills sem licença declarada: **2916**
- Apache 2.0: **1**
- Apache-2.0: **24**
- CC-BY-4.0: **6**
- CC-BY-4.0 (attribution required — Serge Shima, github.com/smixs/creative-director-skill): **1**
- Complete terms in LICENSE.txt: **34**
- GPL-3.0: **1**
- ISC: **3**
- MIT: **478**
- MIT-0: **20**
- MIT; see LICENSE.md and NOTICE.md: **1**
- MPL-2.0: **2**
- PolyForm-Noncommercial-1.0.0: **1**
- Proprietary. LICENSE.txt has complete terms: **10**
- See LICENSE file in repository root: **1**
- UseOnly: **1**


## M2.1 — Inspeção estática de código (26/12/2026)

- Escopo: **629 skills** de Orquestração e Segurança.
- Arquivos de código/configuração reconhecidos e inspecionados: **141**.
- Pastas de skills ausentes: **0**.
- Achados contextuais: **9** — 2 HIGH e 7 MEDIUM.
- As 7 operações de remoção foram revisadas no contexto; parecem limitadas a diretórios temporários, sandbox ou pacote explicitamente controlado.
- Os 2 achados HIGH são riscos operacionais em skill-comply: execução de agente com ferramenta Bash sem isolamento de SO demonstrado e comandos npm/pip com argumentos de cenário.
- Uma checagem AST adicional analisou **727 arquivos Python** do submódulo completo e encontrou 2 erros de sintaxe em skills da categoria Engenharia, fora do escopo M2.1: ui-design-system (linha 64) e brenda-database (linha 559).
- Nenhum código foi executado, nenhuma dependência instalada e nenhuma skill ativada.
- Relatórios detalhados: classificação/m2.1/m2.1-code-audit-report.md, m2.1-manual-review.md, code-findings.csv, code-findings.json, skills-code-inventory.csv e python-syntax-review.json.
- A inspeção é estática e não constitui certificação de segurança.


## M2.2 — full 3,500-skill code audit (2026-12-26)

The complete catalog was statically inventoried against pinned upstream commit 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce.

- 3,500 skill records covered; zero missing skill folders.
- 1,019 unique code/config files scanned across 272 skills.
- 3,228 skill folders contained no recognized code/config files.
- Two Python syntax defects confirmed and captured in patches/upstream/m2.2-syntax-fixes.patch.
- 18 contextual static indicators remain: 2 HIGH and 16 MEDIUM; no CRITICAL findings remain after placeholder/test-fixture false positives were removed.
- Six unit tests for the Atlas static-audit analyzer pass.
- Patch applicability validated with git apply --check.
- No third-party skill, script, installer, or dependency was executed or installed.

See:
- m2.2/m2.2-audit-report.md
- m2.2/m2.2-manual-review.md
- m2.2/m2.2-audit.json
- m2.2/m2.2-findings.csv
- m2.2/m2.2-syntax-errors.csv
- m2.2/m2.2-skills-inventory.csv
- scripts/m2_2_full_catalog_audit.py
- scripts/m2_2_apply_contextual_review.py
- tests/test_m2_2_static_audit.py

**Disposition:** catalog coverage and static review are complete for this milestone. The two syntax patches are prepared but not applied to the third-party submodule. The two HIGH-risk findings require upstream remediation or isolation before those helpers are used with untrusted input. This is not a runtime security certification.


M2.1 carry-forward: two additional HIGH operational concerns remain open in skill-comply (Bash without demonstrated OS-level sandboxing; npm/pip setup commands with scenario-controlled arguments). These are separate from the 18 M2.2 line-level indicators and are documented in m2.1/m2.1-manual-review.md.


## M2.3 — controlled remediation

A full controlled copy of the 3,500-skill catalog was created at Muse/catalog/atlas-skills-remediated/, preserving the pinned upstream submodule. M2.1/M2.2 HIGH execution risks were mitigated with fail-closed behavior, argv-based shell-free launching, Bash removal, restricted setup commands, and a digest-pinned Docker execution gate. Two syntax defects and one pre-existing reward-preset reference defect were corrected. The typescript-expert shell-based diagnostic helper was also rewritten. Verification: 727 Python files, zero syntax errors; zero catalog-wide Python AST matches for exec/eval, os.system/os.popen, and subprocess shell=True; 13 Atlas unit tests and 21 skill-comply tests passed. No skill workload was executed, no dependencies were installed, and no Docker image was built or run. See docs/m2.3-remediation.md and Muse/catalog/classification/m2.3/.

M2.3 also screened 9,265 text files in the controlled copy for high-confidence credential filenames, private-key blocks, and common provider token formats; zero indicators were found. This is a bounded pattern scan, not exhaustive secret detection. Evidence is in m2.3/m2.3-secret-artifact-review.json.
