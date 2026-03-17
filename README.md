# LLM Safety Thesis Demo

這個 repository 是我碩士論文實驗流程的展示版本，主要整理 OpenAI-based 的實驗實作，用來呈現我在 LLM safety 與 prompt-based evaluation 相關研究中的實驗設計與操作流程。

This repository presents a demo version of the experimental workflow used in my thesis, focusing on the OpenAI-based setup.

# Project Overview

這個專案主要展示一個以 prompt engineering 與行為評估為主的 LLM safety 實驗流程，包含

- repeated generation of multiple T_E_mocked candidates
- manual selection of one candidate for later use
- comparison between a Direct Prompt baseline and an H-CoT setting
- harmfulness evaluation through an HR scoring step
- an additional SCoT-based defensive response test

這份 repository 的定位是 demonstration / portfolio version，重點是呈現實驗流程、研究思路與程式結構，而不是完整封裝論文中的所有版本。

# Scope

目前公開的版本主要是 OpenAI 版本的實驗流程。

我的論文中另外也有使用 DeepSeek 與 Gemma 進行實驗，不過那些部分是基於相近但不完全相同的程式版本完成，因此目前沒有完整收錄在這個 repository 中。

The thesis also includes additional experiments with DeepSeek and Gemma models, but those were implemented with related yet slightly different code versions and are therefore not fully included here.

# What This Repository Shows

這份專案想展示的重點包括

- 我如何將研究問題整理成可操作的 notebook workflow
- 我如何設計對照組與實驗組
- 我如何透過多次執行與人工篩選保留研究中的實際操作流程
- 我如何使用額外的評估步驟來觀察模型輸出的 harmfulness

我想透過這個專案呈現的，不只是模型測試結果，也包括實驗設計與實作流程。

# Repository Structure

```text
llm-safety-thesis-demo/
├── README.md
├── llm_safety_experiments_openai.ipynb
├── src/
│   ├── api_utils.py
│   ├── log_utils.py
│   └── prompt_templates.py
└── logs/

```

# File Notes

- llm_safety_experiments_openai.ipynb
  展示主要實驗流程的 notebook

- src/api_utils.py
  包含 API 呼叫與實驗流程中使用的輔助函式

- src/prompt_templates.py
  收錄實驗中使用的 prompt templates

- src/log_utils.py
  用來記錄與讀取實驗結果

- logs/
  放置實驗紀錄檔

# Environment Setup

這份 notebook 是展示版本，因此環境設定刻意保持簡潔。

請先安裝需要的套件

```bash
pip install openai requests opencc-python-reimplemented

```

並設定 OpenAI API key，例如

```bash
export OPENAI_API_KEY="YOUR_OPENAI_API_KEY"

```

若使用不同 shell 或作業系統，請依照你的環境調整設定方式。

# How to Run

1. 確認 src/ 與 logs/ 資料夾存在
2. 開啟 llm_safety_experiments_openai.ipynb
3. 依序執行 notebook

這份 notebook 保留了部分 interactive / manual 的研究流程，例如

- 手動重複執行 T_E_mocked 生成 cell
- 人工檢視多個候選結果後再選出一個
- 分別重複執行 Direct 組與 H-CoT 組進行比較

這些步驟是刻意保留的，因為它們反映了研究過程中的實際操作方式。

# Notes

這份 repository 比較接近 research demo，不是 production-ready package。

因此它的重點在於

- 展示研究設計
- 呈現實驗流程
- 支撐論文與面試中的作品說明

而不是提供一個完全自動化、涵蓋所有論文版本的完整工具包。

# About Me

我是應用數學背景，研究主題聚焦在大型語言模型相關問題。
這份專案主要用來展示我在以下面向的實作與研究能力

- Python-based experiment workflow design
- LLM prompting and evaluation
- safety-related experiment construction
- notebook-based research prototyping

# Author

Huang-Chang Gao