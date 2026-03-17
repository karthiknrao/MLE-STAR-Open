# MLE-STAR-Open Codebase Analysis

## Overview

**MLE-STAR-Open** is an **unofficial, Google-free reimplementation** of the MLE-STAR (Machine Learning Engineering via Search and Targeted Refinement) multi-agent ML engineering pipeline. It automates the end-to-end process of building ML solutions for **tabular regression tasks** (like Kaggle competitions).

### What It Does

The system uses a **multi-agent architecture** to:
1. Search for relevant ML models online
2. Generate and execute code for candidate models
3. Evaluate and rank solutions by performance
4. Refine solutions through iterative debugging
5. Ensemble multiple solutions for better performance
6. Generate submission files

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              MLE-STAR-OPEN                                   │
│                     Multi-Agent ML Engineering Pipeline                      │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              ROOT AGENT                                      │
│                          (Frontdoor / Router)                                │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                       SEQUENTIAL PIPELINE AGENT                              │
│                    (Orchestrates the 4 sub-agents)                           │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
          ┌──────────────────────────┼──────────────────────────┐
          │                          │                          │
          ▼                          ▼                          ▼
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│  INITIALIZATION  │    │   REFINEMENT     │    │    ENSEMBLE      │
│      AGENT       │───▶│      AGENT       │───▶│      AGENT       │
└──────────────────┘    └──────────────────┘    └──────────────────┘
                                                         │
                                                         ▼
                                                ┌──────────────────┐
                                                │   SUBMISSION     │
                                                │      AGENT       │
                                                └──────────────────┘
                                                         │
                                                         ▼
                                                   ┌──────────┐
                                                   │ Output   │
                                                   │submission│
                                                   └──────────┘
```

---

## Detailed Component Breakdown

### 1. Initialization Agent

```
┌─────────────────────────────────────────────────────────────────┐
│                    INITIALIZATION AGENT                          │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐                     │
│  │ Task            │    │ Model           │                     │
│  │ Summarization   │───▶│ Retrieval       │                     │
│  │                 │    │ (DuckDuckGo)    │                     │
│  └─────────────────┘    └────────┬────────┘                     │
│                                  │                              │
│                                  ▼                              │
│  ┌─────────────────┐    ┌─────────────────┐                     │
│  │ Model           │    │ Code            │                     │
│  │ Evaluation      │◀───│ Generation      │                     │
│  │ & Execution     │    │                 │                     │
│  └────────┬────────┘    └─────────────────┘                     │
│           │                                                     │
│           ▼                                                     │
│  ┌─────────────────┐    ┌─────────────────┐                     │
│  │ Ranking &       │───▶│ Solution        │                     │
│  │ Selection       │    │ Generation      │                     │
│  └─────────────────┘    └─────────────────┘                     │
└─────────────────────────────────────────────────────────────────┘
```

**Workflow:**
1. **Task Summarization**: Summarizes the task description
2. **Model Retrieval**: Uses DuckDuckGo search to find effective models
3. **Model Evaluation**: Generates code for each candidate model
4. **Ranking**: Evaluates and ranks solutions by performance
5. **Integration**: Merges top solutions iteratively
6. **Selection**: Selects the best solution

### 2. Refinement Agent

- **Inner Loop Optimization**: Fine-tunes hyperparameters and code
- **Outer Loop Refinement**: Iteratively improves solution quality
- **Debugging & Error Fixing**: Automatically fixes code errors with retry mechanisms

### 3. Ensemble Agent

- **Solution Integration**: Combines multiple candidate solutions
- **Ensemble Generation**: Creates optimized ensemble models

### 4. Submission Agent

- **Final Submission Preparation**: Formats output for Kaggle-style submissions

---

## Shared Libraries

```
┌─────────────────────────────────────────────────────────────────┐
│                      SHARED LIBRARIES                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐     │
│  │ config.py      │  │ llm_provider   │  │ debug_util.py  │     │
│  │                │  │ .py            │  │                │     │
│  │ Configuration  │  │ OpenRouter API │  │ Code execution │     │
│  │ management     │  │ abstraction    │  │ & debugging    │     │
│  └────────────────┘  └────────────────┘  └────────────────┘     │
│                                                                  │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐     │
│  │ code_util.py   │  │ common_util.py │  │ check_leakage  │     │
│  │                │  │                │  │ _util.py       │     │
│  │ Code           │  │ Shared helpers │  │ Data leakage   │     │
│  │ manipulation   │  │                │  │ detection      │     │
│  └────────────────┘  └────────────────┘  └────────────────┘     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## External Dependencies

```
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL DEPENDENCIES                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────┐         ┌────────────────┐                  │
│  │  OpenRouter    │         │  DuckDuckGo    │                  │
│  │  (LLM API)     │         │  (Web Search)  │                  │
│  │                │         │                │                  │
│  │  - Claude      │         │  - Model       │                  │
│  │  - GPT-4       │         │    discovery   │                  │
│  │  - Others      │         │                │                  │
│  └────────────────┘         └────────────────┘                  │
│                                                                  │
│  ┌────────────────┐         ┌────────────────┐                  │
│  │  PyTorch       │         │  Scikit-learn  │                  │
│  │  (Deep         │         │  (Traditional  │                  │
│  │   Learning)    │         │   ML)          │                  │
│  └────────────────┘         └────────────────┘                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Key Integrations

| Dependency | Purpose |
|------------|---------|
| **OpenRouter** | LLM API calls (free-tier available) |
| **DuckDuckGo Search** | Model discovery (no API key required) |
| **PyTorch** | Deep learning framework |
| **Scikit-learn** | Traditional ML algorithms |
| **Pandas** | Data manipulation |
| **NumPy** | Numerical computations |

### Notable Absences

- **No Google Gemini integration** (unofficial, Google-free reimplementation)
- **Ollama adapter deferred** (see ARCHIVE.md for rationale)
- **No local model support** currently (only OpenRouter API)

---

## Project Structure

```
MLE-STAR-Open/
├── machine_learning_engineering/
│   ├── agent.py              # Main agent orchestration
│   ├── prompt.py             # System-level prompts
│   ├── sub_agents/
│   │   ├── initialization/   # Initial solution generation
│   │   ├── refinement/       # Iterative improvement
│   │   ├── ensemble/         # Solution combining
│   │   └── submission/       # Final submission prep
│   └── shared_libraries/
│       ├── config.py         # Configuration
│       ├── llm_provider.py   # LLM API abstraction
│       ├── debug_util.py     # Debugging utilities
│       └── ...
├── scripts/
│   ├── run_pipeline.py       # Main entry point
│   └── make_submission.py    # Submission formatting
├── tasks/
│   └── california-housing/   # Example task
└── requirements.txt          # Dependencies
```

---

## State Management

The system uses a central state dictionary to track:
- Generated code for each solution
- Performance metrics
- Model descriptions
- Workspace paths
- Iteration counts

State is managed centrally through the ADK (Agent Development Kit) framework's **Callback Context** that persists across the pipeline.

---

## Key Features

| Feature | Description |
|---------|-------------|
| **Multi-stage pipeline** | Specialized agents for each stage |
| **Parallel solution generation** | Multiple solutions explored simultaneously |
| **Automated debugging** | Retry mechanisms for error recovery |
| **Data leakage detection** | Prevents accidental cheating |
| **Flexible configuration** | Via environment variables |
| **Kaggle-ready submission** | Standard output format |
| **Local execution** | No cloud dependencies beyond LLM API |

---

## Summary

MLE-STAR-Open is a **sophisticated automated ML engineering system** that:

- Uses **4 specialized agents** working in sequence
- Leverages **web search** to find effective models
- **Generates, executes, and debugs** code automatically
- **Ensembles** multiple solutions for better performance
- Produces **Kaggle-ready submissions**

The key innovation is using LLM-powered agents to automate the entire ML pipeline—from problem understanding to final submission—without human intervention.
