# GitHub Standardization Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 规范化项目的 GitHub 相关文件，包括双语 README、Apache 2.0 许可证、CONTRIBUTING.md 以及 pyproject.toml 作者信息。

**Architecture:** 纯文档类改动，无需编写测试代码。按文件逐一替换/新建，最后验证所有文件内容正确。

**Tech Stack:** Markdown、Apache License 2.0、shields.io（徽章）、TOML（pyproject.toml）

**个人信息：**
- 姓名：Chance Dean（法律名称用于版权）/ PerryLink（GitHub 用户名）
- 邮箱：novelnexusai@outlook.com
- 许可证年份：2026

---

### Task 1: 重写 README.md

**Files:**
- Modify: `README.md`

**Step 1: 完整替换 README.md 内容**

用以下内容完整替换 `README.md`（英文在前，中文在后，双语结构）：

```markdown
# Contract Entity Extractor

[![Python](https://img.shields.io/badge/python-%3E%3D3.9-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-black-black)](https://github.com/psf/black)

A CLI tool that automatically extracts key entity information from Chinese PDF contracts using regex-based pattern matching.

---

## Features

- Extract core fields: Party A, Party B, contract amount, signing date, penalty clause
- Beautiful terminal table display powered by Rich
- Batch processing for multiple PDF files
- Export results to CSV or JSON
- Fast regex-based extraction, optimized for Chinese legal documents

## Quick Start

**Install via pip:**

```bash
pip install contract-entity-extractor
```

**Or install for development with Poetry:**

```bash
git clone https://github.com/PerryLink/contract-entity-extractor.git
cd contract-entity-extractor
poetry install
```

## Usage

**Single file extraction:**

```bash
contract-extract contract.pdf
```

**Batch extraction:**

```bash
contract-extract contract1.pdf contract2.pdf contract3.pdf
```

**Export to CSV:**

```bash
contract-extract *.pdf --output results.csv --format csv
```

**Export to JSON:**

```bash
contract-extract *.pdf --output results.json --format json
```

**Sample output:**

```
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━┓
┃ 文件名         ┃ 甲方           ┃ 乙方           ┃ 金额   ┃ 签订日期   ┃ 违约金 ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━┩
│ contract.pdf   │ 北京科技公司   │ 上海贸易公司   │ 500万  │ 2024-01-01 │ 20%    │
└────────────────┴────────────────┴────────────────┴────────┴────────────┴────────┘
```

## Project Structure

```
contract-entity-extractor/
├── src/
│   └── contract_entity_extractor/
│       ├── cli.py          # CLI entry point (Typer)
│       ├── core.py         # Extraction logic
│       ├── models.py       # Data models
│       ├── patterns.py     # Regex patterns
│       └── utils.py        # Utilities
├── tests/
│   ├── test_core.py
│   └── test_patterns.py
├── pyproject.toml
└── README.md
```

## Tech Stack

| Library | Purpose |
|---------|---------|
| [pdfplumber](https://github.com/jsvine/pdfplumber) | PDF text extraction |
| [Rich](https://github.com/Textualize/rich) | Terminal formatting |
| [Typer](https://typer.tiangolo.com/) | CLI framework |
| [Poetry](https://python-poetry.org/) | Dependency management |

## Development

**Run tests:**

```bash
poetry run pytest --cov
```

**Code quality checks:**

```bash
poetry run ruff check .
poetry run black --check .
```

## License

Copyright 2026 Chance Dean <novelnexusai@outlook.com>

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for details.

---

# 合同实体提取器

一个使用正则表达式从中文 PDF 合同中自动提取关键实体信息的 CLI 工具。

---

## 功能特性

- 自动提取甲方、乙方、合同金额、签订日期、违约金等核心字段
- 基于 Rich 的美观终端表格展示
- 支持批量处理多个 PDF 文件
- 支持导出为 CSV 或 JSON 格式
- 基于正则表达式快速提取，专为中文法律文书优化

## 快速开始

**通过 pip 安装：**

```bash
pip install contract-entity-extractor
```

**或使用 Poetry 开发安装：**

```bash
git clone https://github.com/PerryLink/contract-entity-extractor.git
cd contract-entity-extractor
poetry install
```

## 使用方法

**单文件提取：**

```bash
contract-extract contract.pdf
```

**批量提取：**

```bash
contract-extract contract1.pdf contract2.pdf contract3.pdf
```

**导出为 CSV：**

```bash
contract-extract *.pdf --output results.csv --format csv
```

**导出为 JSON：**

```bash
contract-extract *.pdf --output results.json --format json
```

## 项目结构

```
contract-entity-extractor/
├── src/
│   └── contract_entity_extractor/
│       ├── cli.py          # CLI 入口（Typer）
│       ├── core.py         # 提取逻辑
│       ├── models.py       # 数据模型
│       ├── patterns.py     # 正则表达式模式
│       └── utils.py        # 工具函数
├── tests/
│   ├── test_core.py
│   └── test_patterns.py
├── pyproject.toml
└── README.md
```

## 技术栈

| 库 | 用途 |
|----|------|
| [pdfplumber](https://github.com/jsvine/pdfplumber) | PDF 文本提取 |
| [Rich](https://github.com/Textualize/rich) | 终端美化 |
| [Typer](https://typer.tiangolo.com/) | CLI 框架 |
| [Poetry](https://python-poetry.org/) | 依赖管理 |

## 许可证

Copyright 2026 Chance Dean <novelnexusai@outlook.com>

本项目基于 Apache License 2.0 许可证开源，详见 [LICENSE](LICENSE) 文件。
```

**Step 2: 验证文件已正确写入**

检查文件顶部是否包含项目名称和三个徽章，以及是否有中英文两个 Features 章节。

---

### Task 2: 替换 LICENSE 文件

**Files:**
- Modify: `LICENSE`

**Step 1: 完整替换 LICENSE 文件内容**

用 Apache License 2.0 全文替换现有 MIT License 内容：

```
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship made available under
      the License, as indicated by a copyright notice that is included in
      or attached to the work (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean, as submitted to the Licensor for inclusion
      in the Work by the copyright owner or by an individual or Legal Entity
      authorized to submit on behalf of the copyright owner.

      "Contributor" shall mean Licensor and any Legal Entity on behalf of
      whom a Contribution has been received by the Licensor and included
      within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by the combination of their
      Contribution(s) with the Work to which such Contribution(s)
      was submitted. If You institute patent litigation against any
      entity (including a cross-claim or counterclaim in a lawsuit)
      alleging that the Work or any such Contribution(s) constitutes
      direct or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or Derivative
          Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, You must include a readable copy of the
          attribution notices contained within such NOTICE file, in
          at least one of the following places: within a NOTICE text
          file distributed as part of the Derivative Works; within
          the Source form or documentation, if provided along with the
          Derivative Works; or, within a display generated by the
          Derivative Works, if and wherever such third-party notices
          normally appear. The contents of the NOTICE file are for
          informational purposes only and do not modify the License.
          You may add Your own attribution notices within Derivative
          Works that You distribute, alongside or in addition to the
          NOTICE text from the Work, provided that such additional
          attribution notices cannot be construed as modifying the License.

      You may add Your own license statement for Your modifications and
      may provide additional grant of rights to use, copy, modify, merge,
      publish, distribute, sublicense, and/or sell copies of the Work,
      as an addendum to this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or reproducing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or exemplary damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or all other
      commercial damages or losses), even if such Contributor has been
      advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may offer only
      those obligations that you can act on Your own behalf and on Your sole
      responsibility, not on behalf of any other Contributor, and only if
      You agree to indemnify, defend, and hold each Contributor harmless
      for any liability incurred by, or claims asserted against, such
      Contributor by reason of your accepting any such warranty or
      additional liability.

   END OF TERMS AND CONDITIONS

   Copyright 2026 Chance Dean <novelnexusai@outlook.com>

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

**Step 2: 验证文件内容**

确认文件包含 `Copyright 2026 Chance Dean <novelnexusai@outlook.com>` 和 `Apache License Version 2.0`。

---

### Task 3: 新建 CONTRIBUTING.md

**Files:**
- Create: `CONTRIBUTING.md`

**Step 1: 创建 CONTRIBUTING.md 文件**

```markdown
# Contributing to Contract Entity Extractor

## Project Status

This is a personal project maintained solely by [PerryLink](https://github.com/PerryLink). External contributions are welcome but not actively solicited. The project is maintained in the author's spare time.

---

## Reporting Issues

If you encounter a bug or have a feature suggestion:

1. Check the [existing issues](https://github.com/PerryLink/contract-entity-extractor/issues) first to avoid duplicates.
2. Open a new issue with:
   - A clear, descriptive title
   - Steps to reproduce the problem (for bugs)
   - Expected vs actual behavior
   - Your Python version and OS
   - Relevant PDF samples (anonymized) if applicable

---

## Development Setup

**Prerequisites:** Python >= 3.9, [Poetry](https://python-poetry.org/)

```bash
# 1. Clone the repository
git clone https://github.com/PerryLink/contract-entity-extractor.git
cd contract-entity-extractor

# 2. Install dependencies (including dev tools)
poetry install

# 3. Verify setup by running the test suite
poetry run pytest --cov
```

---

## Code Style

This project follows [PEP 8](https://peps.python.org/pep-0008/) enforced via Black and Ruff.

- **Formatter:** Black (line length: 100)
- **Linter:** Ruff (line length: 100)

Before submitting, run:

```bash
poetry run black .
poetry run ruff check . --fix
```

---

## Submitting a Pull Request

1. Fork the repository and create a feature branch from `main`:
   ```bash
   git checkout -b feat/your-feature-name
   ```
2. Make your changes following the code style guidelines above.
3. Add or update tests in `tests/` to cover your changes.
4. Ensure all tests pass:
   ```bash
   poetry run pytest --cov
   ```
5. Open a Pull Request against `main` with:
   - A clear description of the changes
   - Reference to any related issue (e.g., `Fixes #42`)

---

## Contact

For questions not suitable for a public issue, reach out via email: novelnexusai@outlook.com
```

**Step 2: 验证文件已创建**

确认文件存在且包含个人联系方式和 GitHub 用户名 PerryLink。

---

### Task 4: 更新 pyproject.toml

**Files:**
- Modify: `pyproject.toml`

**Step 1: 更新 authors 和 license 字段**

将以下两行：
```toml
authors = ["Your Name <your.email@example.com>"]
license = "MIT"
```

替换为：
```toml
authors = ["PerryLink <novelnexusai@outlook.com>"]
license = "Apache-2.0"
```

**Step 2: 验证修改**

确认 `pyproject.toml` 中 authors 和 license 字段已正确更新，其余内容保持不变。

---

## 验证清单

完成所有任务后，逐项确认：

- [ ] `README.md` 顶部有三个 shields.io 徽章
- [ ] `README.md` 英文部分在前，`# 合同实体提取器` 中文标题在后
- [ ] `LICENSE` 包含 `Copyright 2026 Chance Dean <novelnexusai@outlook.com>` 和 Apache 2.0 全文
- [ ] `CONTRIBUTING.md` 存在，包含 PerryLink、novelnexusai@outlook.com
- [ ] `pyproject.toml` 中 authors = PerryLink，license = Apache-2.0
