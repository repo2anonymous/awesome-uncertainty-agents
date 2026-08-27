<div align="center">

<h1>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/banner-dark.svg">
  <img alt="Awesome Uncertainty for LLM Agents" src="assets/figures/banner-light.svg">
</picture>
</h1>

![Papers](assets/badges/papers.svg) ![Surveys](assets/badges/surveys.svg) ![Coverage](assets/badges/coverage.svg) [![License: MIT](assets/badges/license.svg)](LICENSE) [![Auto-generated](assets/badges/generated.svg)](scripts/build_readme.py) [![PRs Welcome](assets/badges/prs.svg)](CONTRIBUTING.md) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![Topic: Uncertainty Quantification](assets/badges/uq.svg) ![Topic: LLM Agents](assets/badges/agents.svg) ![Topic: Calibration](assets/badges/calibration.svg) ![Topic: Abstention](assets/badges/abstention.svg) ![Topic: Multi-Agent](assets/badges/multiagent.svg)

<b><a href="#start-here">Start here</a> &nbsp;·&nbsp; <a href="#taxonomy">Taxonomy</a> &nbsp;·&nbsp; <a href="#contents">The list</a> &nbsp;·&nbsp; <a href="#contributing">Contributing</a> &nbsp;·&nbsp; <a href="#citation">Cite</a></b>

</div>

> A curated list of research on uncertainty quantification, calibration, abstention,
> and reliability for large language model agents.

This repository accompanies **A Survey of Uncertainty Quantification for LLM Agents**. It organises the literature by **where** uncertainty appears in the agent pipeline, **how** it is estimated or used, and **what source** of uncertainty it addresses.

The current release contains **120 unique papers** (2022–2026), including **22 surveys**. A paper may appear in more than one category when the survey assigns multiple pipeline or method tags.

---

## Contents

| Section | Focus | Papers |
| :--- | :--- | ---: |
| **[Single-Turn Foundations](#single-turn-foundations)** | Estimators and calibration the agent inherits | 25 |
| **[Planning and Tool Use](#planning-and-tool-use)** | Action choice, tool calls, environment feedback | 33 |
| **[Retrieval and Memory](#retrieval-and-memory)** | Evidence quality, retrieval, and agent memory | 66 |
| **[Multi-Step Reasoning and Trajectories](#multi-step-reasoning-and-trajectories)** | Step-wise signals and error propagation | 26 |
| **[Multi-Agent Coordination](#multi-agent-coordination)** | Debate, consensus, and correlated errors | 23 |
| **[Agent-General Methods and Surveys](#agent-general-methods-and-surveys)** | Cross-stage and system-level work | 7 |

Also here: [Start Here](#start-here) · [Taxonomy](#taxonomy) · [Contributing](#contributing) · [Citation](#citation)

## Start Here

New to the area? A useful reading path is:

1. Begin with **Single-Turn Foundations** for calibration and estimator basics.
2. Continue to **Planning and Tool Use** and **Retrieval and Memory** for component-level failures.
3. Read **Multi-Step Reasoning and Trajectories** for propagation across long horizons.
4. Finish with **Multi-Agent Coordination** for correlated errors and confidence aggregation.

**Anatomy of an entry**

> **Paper title** `survey`<br><sub>First Author et al. · ACL 2026 · uncertainty: epistemic, tool/environment</sub>

Entries tagged `survey` are the quickest route to neighbouring literatures. The `uncertainty:` note reproduces the source annotation from the companion survey and is omitted where that annotation is unspecified; it does not mean that every paper uses the same formal definition.

## Taxonomy

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/pipeline-dark.svg">
  <img alt="Pipeline stages: single-turn, planning and tool use, retrieval and memory, reasoning and trajectory, multi-agent, plus agent-general work" src="assets/figures/pipeline-light.svg">
</picture>

| Axis | Question | Labels |
| :--- | :--- | :--- |
| **Pipeline stage** | Where does uncertainty arise? | single turn · planning/tool use · retrieval/memory · reasoning/trajectory · multi-agent · agent-general |
| **Method family** | How is it estimated or used? | token probability · sampling · verbalised confidence · probes · conformal · Bayesian/ensemble · calibration · propagation · abstention · training |
| **Uncertainty source** | What is uncertain? | aleatoric · epistemic · tool/environment · accumulated · inter-agent · unspecified |

Category counts are multi-label counts and therefore need not sum to the number of unique papers.

**Pipeline stage**

- Single-Turn Foundations: 25
- Planning and Tool Use: 33
- Retrieval and Memory: 66
- Multi-Step Reasoning and Trajectories: 26
- Multi-Agent Coordination: 23
- Agent-General Methods and Surveys: 7

**Method family**

- Token Probability: 3
- Sampling and Consistency: 31
- Verbalized Confidence: 12
- Conformal Prediction: 7
- Bayesian and Ensemble Methods: 10
- Calibration-Evaluated Methods: 59
- Recalibration: 4
- Propagation and Trajectory Methods: 23
- Abstention and Deferral: 25
- Training and Distillation: 7
- Systems, Analyses, Benchmarks, and Other Work: 29

**Uncertainty source**

- aleatoric: 12
- epistemic: 17
- tool/environment: 64
- accumulated: 31
- inter-agent: 12
- unspecified: 32

---

## Single-Turn Foundations

*Upstream estimators and calibration methods that agentic systems inherit.* — **25** papers.

### Token Probability <sub>&nbsp;2 papers</sub>

- [To Believe or Not to Believe Your LLM](https://arxiv.org/abs/2406.02543)<br><sub>Yasin Abbasi Yadkori et al. · arXiv 2024 · uncertainty: aleatoric, epistemic</sub>
- [Towards Generation-Efficient Uncertainty Estimation in Large Language Models](https://arxiv.org/abs/2605.06053)<br><sub>Mingcheng Zhu et al. · arXiv 2026</sub>

### Sampling and Consistency <sub>&nbsp;7 papers</sub>

- [Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs](https://arxiv.org/abs/2306.13063)<br><sub>Miao Xiong et al. · arXiv 2023</sub>
- [Generating with Confidence: Uncertainty Quantification for Black-box Large Language Models](https://arxiv.org/abs/2305.19187)<br><sub>Zhen Lin et al. · arXiv 2023</sub>
- [Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation](https://arxiv.org/abs/2302.09664)<br><sub>Lorenz Kuhn et al. · arXiv 2023</sub>
- [Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs](https://arxiv.org/abs/2406.15927)<br><sub>Jannik Kossen et al. · arXiv 2024</sub>
- [Empowering LLMs with Logical Reasoning: A Comprehensive Survey](https://arxiv.org/abs/2502.15652) `survey`<br><sub>Fengxiang Cheng et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Density Ridge Selective Prediction for LLM and VLM Hallucination Detection under Calibration Label Scarcity](https://arxiv.org/abs/2606.10198)<br><sub>Nina I. Shamsi · arXiv 2026</sub>
- [Unsupervised Confidence Calibration for Reasoning LLMs from a Single Generation](https://arxiv.org/abs/2604.19444)<br><sub>Thomas Zollo et al. · arXiv 2026</sub>

### Verbalized Confidence <sub>&nbsp;6 papers</sub>

- [Teaching Models to Express Their Uncertainty in Words](https://arxiv.org/abs/2205.14334)<br><sub>Stephanie Lin et al. · arXiv 2022 · uncertainty: epistemic</sub>
- [Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs](https://arxiv.org/abs/2306.13063)<br><sub>Miao Xiong et al. · arXiv 2023</sub>
- [Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback](https://doi.org/10.18653/v1/2023.emnlp-main.330)<br><sub>Katherine Tian et al. · EMNLP 2023</sub>
- [Calibrated Triage, Not Autonomy: Confidence Estimation for Medical Vision-Language Models](https://arxiv.org/abs/2606.15910)<br><sub>Reza Khanmohammadi et al. · arXiv 2026</sub>
- [Speaking in Self-Assessing Tongues: On the Verbalized Confidence of LLMs in Machine Translation](https://arxiv.org/abs/2606.17234)<br><sub>Ali Marashian et al. · arXiv 2026</sub>
- [VL-Calibration: Decoupled Confidence Calibration for Large Vision-Language Models Reasoning](https://doi.org/10.18653/v1/2026.acl-long.2074)<br><sub>Wenyi Xiao et al. · ACL 2026</sub>

### Conformal Prediction <sub>&nbsp;1 paper</sub>

- [Conformal Prediction for Natural Language Processing: A Survey](https://openalex.org/W4404609187) `survey`<br><sub>Margarida Campos et al. · TACL 2024</sub>

### Bayesian and Ensemble Methods <sub>&nbsp;1 paper</sub>

- [A Survey of Uncertainty Estimation in LLMs: Theory Meets Practice](https://arxiv.org/abs/2410.15326) `survey`<br><sub>Hsiu-Yuan Huang et al. · arXiv 2024</sub>

### Calibration-Evaluated Methods <sub>&nbsp;13 papers</sub>

- [Teaching Models to Express Their Uncertainty in Words](https://arxiv.org/abs/2205.14334)<br><sub>Stephanie Lin et al. · arXiv 2022 · uncertainty: epistemic</sub>
- [Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs](https://arxiv.org/abs/2306.13063)<br><sub>Miao Xiong et al. · arXiv 2023</sub>
- [Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback](https://doi.org/10.18653/v1/2023.emnlp-main.330)<br><sub>Katherine Tian et al. · EMNLP 2023</sub>
- [Selective “Selective Prediction”: Reducing Unnecessary Abstention in Vision-Language Reasoning](https://doi.org/10.18653/v1/2024.findings-acl.767)<br><sub>Tejas Srinivasan et al. · Findings of ACL 2024</sub>
- [Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs](https://arxiv.org/abs/2406.15927)<br><sub>Jannik Kossen et al. · arXiv 2024</sub>
- [Empowering LLMs with Logical Reasoning: A Comprehensive Survey](https://arxiv.org/abs/2502.15652) `survey`<br><sub>Fengxiang Cheng et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Uncertainty Quantification and Confidence Calibration in Large Language Models: A Survey](https://arxiv.org/abs/2503.15850) `survey`<br><sub>Xiaoou Liu et al. · arXiv 2025 · uncertainty: aleatoric, epistemic</sub>
- [Calibrated Triage, Not Autonomy: Confidence Estimation for Medical Vision-Language Models](https://arxiv.org/abs/2606.15910)<br><sub>Reza Khanmohammadi et al. · arXiv 2026</sub>
- [Density Ridge Selective Prediction for LLM and VLM Hallucination Detection under Calibration Label Scarcity](https://arxiv.org/abs/2606.10198)<br><sub>Nina I. Shamsi · arXiv 2026</sub>
- [Risk-Aware Selective Multimodal Driver Monitoring with Driver-State World Modeling](https://arxiv.org/abs/2606.26922)<br><sub>Daosheng Qiu et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Speaking in Self-Assessing Tongues: On the Verbalized Confidence of LLMs in Machine Translation](https://arxiv.org/abs/2606.17234)<br><sub>Ali Marashian et al. · arXiv 2026</sub>
- [Unsupervised Confidence Calibration for Reasoning LLMs from a Single Generation](https://arxiv.org/abs/2604.19444)<br><sub>Thomas Zollo et al. · arXiv 2026</sub>
- [VL-Calibration: Decoupled Confidence Calibration for Large Vision-Language Models Reasoning](https://doi.org/10.18653/v1/2026.acl-long.2074)<br><sub>Wenyi Xiao et al. · ACL 2026</sub>

### Recalibration <sub>&nbsp;1 paper</sub>

- [C²GSPG: Confidence-calibrated Group Sequence Policy Gradient towards Self-aware Reasoning](https://arxiv.org/abs/2509.23129)<br><sub>Haotian Liu et al. · arXiv 2025</sub>

### Abstention and Deferral <sub>&nbsp;8 papers</sub>

- [Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback](https://doi.org/10.18653/v1/2023.emnlp-main.330)<br><sub>Katherine Tian et al. · EMNLP 2023</sub>
- [Selective “Selective Prediction”: Reducing Unnecessary Abstention in Vision-Language Reasoning](https://doi.org/10.18653/v1/2024.findings-acl.767)<br><sub>Tejas Srinivasan et al. · Findings of ACL 2024</sub>
- [Uncertainty Quantification and Confidence Calibration in Large Language Models: A Survey](https://arxiv.org/abs/2503.15850) `survey`<br><sub>Xiaoou Liu et al. · arXiv 2025 · uncertainty: aleatoric, epistemic</sub>
- [Answering the Wrong Question: Reasoning Trace Inversion for Abstention in LLMs](https://doi.org/10.18653/v1/2026.acl-long.608)<br><sub>Abinitha Gourabathina et al. · ACL 2026</sub>
- [Calibrated Triage, Not Autonomy: Confidence Estimation for Medical Vision-Language Models](https://arxiv.org/abs/2606.15910)<br><sub>Reza Khanmohammadi et al. · arXiv 2026</sub>
- [Density Ridge Selective Prediction for LLM and VLM Hallucination Detection under Calibration Label Scarcity](https://arxiv.org/abs/2606.10198)<br><sub>Nina I. Shamsi · arXiv 2026</sub>
- [Risk-Aware Selective Multimodal Driver Monitoring with Driver-State World Modeling](https://arxiv.org/abs/2606.26922)<br><sub>Daosheng Qiu et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Unsupervised Confidence Calibration for Reasoning LLMs from a Single Generation](https://arxiv.org/abs/2604.19444)<br><sub>Thomas Zollo et al. · arXiv 2026</sub>

### Training and Distillation <sub>&nbsp;3 papers</sub>

- [C²GSPG: Confidence-calibrated Group Sequence Policy Gradient towards Self-aware Reasoning](https://arxiv.org/abs/2509.23129)<br><sub>Haotian Liu et al. · arXiv 2025</sub>
- [Risk-Aware Selective Multimodal Driver Monitoring with Driver-State World Modeling](https://arxiv.org/abs/2606.26922)<br><sub>Daosheng Qiu et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Unsupervised Confidence Calibration for Reasoning LLMs from a Single Generation](https://arxiv.org/abs/2604.19444)<br><sub>Thomas Zollo et al. · arXiv 2026</sub>

### Systems, Analyses, Benchmarks, and Other Work <sub>&nbsp;4 papers</sub>

- [Calibration in Deep Learning: A Survey of the State-of-the-Art](https://arxiv.org/abs/2308.01222) `survey`<br><sub>Cheng Wang · arXiv 2023</sub>
- [A Survey of Uncertainty Estimation Methods on Large Language Models](https://doi.org/10.18653/v1/2025.findings-acl.1101) `survey`<br><sub>Zhiqiu Xia et al. · Findings of ACL 2025</sub>
- [A Survey on Uncertainty Quantification of Large Language Models: Taxonomy, Open Research Challenges, and Future Directions](https://arxiv.org/abs/2412.05563) `survey`<br><sub>Ola Shorinwa et al. · arXiv 2025</sub>
- [Revisiting Uncertainty Quantification Evaluation in Language Models: Spurious Interactions with Response Length Bias Results](https://doi.org/10.18653/v1/2025.acl-short.60)<br><sub>Andrea Santilli et al. · ACL 2025</sub>

<div align="right"><sub><a href="#contents">back to top ↑</a></sub></div>

---

## Planning and Tool Use

*Uncertainty for planning, action selection, external tools, APIs, and environments.* — **33** papers.

### Sampling and Consistency <sub>&nbsp;7 papers</sub>

- [Towards Agents That Know When They Don't Know: Uncertainty as a Control Signal for Structured Reasoning](https://arxiv.org/abs/2509.02401)<br><sub>Josefa Lia Stoisser et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [UProp: Investigating the Uncertainty Propagation of LLMs in Multi-Step Agentic Decision-Making](https://arxiv.org/abs/2506.17419)<br><sub>Jinhao Duan et al. · arXiv 2025 · uncertainty: accumulated</sub>
- [CAR-bench: Evaluating the Consistency and Limit-Awareness of LLM Agents under Real-World Uncertainty](https://doi.org/10.18653/v1/2026.acl-long.1886)<br><sub>Johannes Kirmayr et al. · ACL 2026 · uncertainty: tool/environment</sub>
- [CoMet: Context and Multiplicity Decomposition for Multimodal Uncertainty Estimation](https://arxiv.org/abs/2606.32012)<br><sub>Sanghyuk Chun et al. · arXiv 2026</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Uncertainty Decomposition for Clarification Seeking in LLM Agents](https://arxiv.org/abs/2606.19559)<br><sub>Gregory Matsnev · arXiv 2026 · uncertainty: aleatoric, epistemic</sub>
- [When Planning Fails Despite Correct Execution: On Epistemic Calibration for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2605.23414)<br><sub>Zehao Wang et al. · arXiv 2026 · uncertainty: epistemic</sub>

### Verbalized Confidence <sub>&nbsp;1 paper</sub>

- [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://doi.org/10.18653/v1/2026.acl-long.520)<br><sub>Weihao Xuan et al. · ACL 2026 · uncertainty: aleatoric, tool/environment</sub>

### Conformal Prediction <sub>&nbsp;1 paper</sub>

- [Seeing and Reasoning with Confidence: Supercharging Multimodal LLMs with an Uncertainty-Aware Agentic Framework](https://arxiv.org/abs/2503.08308)<br><sub>Zhuo Zhi et al. · arXiv 2025 · uncertainty: tool/environment</sub>

### Bayesian and Ensemble Methods <sub>&nbsp;3 papers</sub>

- [The Origins of Stochasticity: Comprehensive Investigations on Uncertainty Quantification for Large Language Models](https://arxiv.org/abs/2606.22792)<br><sub>Xiang-Jun Ou et al. · arXiv 2026 · uncertainty: aleatoric, epistemic, tool/environment</sub>
- [Uncertainty-Aware Clarification in LLM Agents with Information Gain](https://arxiv.org/abs/2606.03135)<br><sub>Mengyi Deng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis](https://arxiv.org/abs/2604.05116)<br><sub>Xuyang Shen et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Calibration-Evaluated Methods <sub>&nbsp;16 papers</sub>

- [A Survey on Autonomy-Induced Security Risks in Large Model-Based Agents](https://arxiv.org/abs/2506.23844) `survey`<br><sub>Hang Su et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Don't Think Twice! Over-Reasoning Impairs Confidence Calibration](https://arxiv.org/abs/2508.15050)<br><sub>Romain Lacombe et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Seeing and Reasoning with Confidence: Supercharging Multimodal LLMs with an Uncertainty-Aware Agentic Framework](https://arxiv.org/abs/2503.08308)<br><sub>Zhuo Zhi et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Small Language Models for Agentic Systems: A Survey of Architectures, Capabilities, and Deployment Trade offs](https://arxiv.org/abs/2510.03847) `survey`<br><sub>Raghav Sharma and Manan Mehta · arXiv 2025 · uncertainty: tool/environment</sub>
- [Towards Agents That Know When They Don't Know: Uncertainty as a Control Signal for Structured Reasoning](https://arxiv.org/abs/2509.02401)<br><sub>Josefa Lia Stoisser et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [UProp: Investigating the Uncertainty Propagation of LLMs in Multi-Step Agentic Decision-Making](https://arxiv.org/abs/2506.17419)<br><sub>Jinhao Duan et al. · arXiv 2025 · uncertainty: accumulated</sub>
- [Agentic Confidence Calibration](https://arxiv.org/abs/2601.15778)<br><sub>Jiaxin Zhang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Calibration Is Not Control: Why LLM-Agent Oversight Needs Intervention](https://arxiv.org/abs/2606.21399)<br><sub>Chubin Zhang et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [DenoiseFlow: Uncertainty-Aware Denoising for Reliable LLM Agentic Workflows](https://arxiv.org/abs/2603.00532)<br><sub>Yandong Yan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://doi.org/10.18653/v1/2026.acl-long.520)<br><sub>Weihao Xuan et al. · ACL 2026 · uncertainty: aleatoric, tool/environment</sub>
- [The Five Ws of Multi-Agent Communication: Who Talks to Whom, When, What, and Why — A Survey from MARL to Emergent Language and LLMs](https://arxiv.org/abs/2602.11583) `survey`<br><sub>Jingdi Chen et al. · arXiv 2026 · uncertainty: tool/environment, inter-agent</sub>
- [The Origins of Stochasticity: Comprehensive Investigations on Uncertainty Quantification for Large Language Models](https://arxiv.org/abs/2606.22792)<br><sub>Xiang-Jun Ou et al. · arXiv 2026 · uncertainty: aleatoric, epistemic, tool/environment</sub>
- [Uncertainty Decomposition for Clarification Seeking in LLM Agents](https://arxiv.org/abs/2606.19559)<br><sub>Gregory Matsnev · arXiv 2026 · uncertainty: aleatoric, epistemic</sub>
- [VulnAgent-R2: Evidence-Calibrated Multi-Agent Auditing for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2603.13384)<br><sub>Renwei Meng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [When Planning Fails Despite Correct Execution: On Epistemic Calibration for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2605.23414)<br><sub>Zehao Wang et al. · arXiv 2026 · uncertainty: epistemic</sub>

### Propagation and Trajectory Methods <sub>&nbsp;10 papers</sub>

- [UProp: Investigating the Uncertainty Propagation of LLMs in Multi-Step Agentic Decision-Making](https://arxiv.org/abs/2506.17419)<br><sub>Jinhao Duan et al. · arXiv 2025 · uncertainty: accumulated</sub>
- [Agentic Confidence Calibration](https://arxiv.org/abs/2601.15778)<br><sub>Jiaxin Zhang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Calibration Is Not Control: Why LLM-Agent Oversight Needs Intervention](https://arxiv.org/abs/2606.21399)<br><sub>Chubin Zhang et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [DenoiseFlow: Uncertainty-Aware Denoising for Reliable LLM Agentic Workflows](https://arxiv.org/abs/2603.00532)<br><sub>Yandong Yan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Exploring Agentic Tool-Calling Decisions via Uncertainty-Aligned Reinforcement Learning](https://arxiv.org/abs/2606.06976)<br><sub>Yijin Zhou et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [ReThinker: Scientific Reasoning by Rethinking with Guided Reflection and Confidence Control](https://arxiv.org/abs/2602.04496)<br><sub>Zhentao Tang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [TableMind: An Autonomous Programmatic Agent for Tool-Augmented Table Reasoning](https://doi.org/10.1145/3773966.3777932)<br><sub>Chuang Jiang et al. · WSDM 2026 · uncertainty: aleatoric, epistemic, tool/environment, accumulated</sub>
- [Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis](https://arxiv.org/abs/2604.05116)<br><sub>Xuyang Shen et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [VulnAgent-R2: Evidence-Calibrated Multi-Agent Auditing for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2603.13384)<br><sub>Renwei Meng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>

### Abstention and Deferral <sub>&nbsp;2 papers</sub>

- [A Survey on Autonomy-Induced Security Risks in Large Model-Based Agents](https://arxiv.org/abs/2506.23844) `survey`<br><sub>Hang Su et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Towards Agents That Know When They Don't Know: Uncertainty as a Control Signal for Structured Reasoning](https://arxiv.org/abs/2509.02401)<br><sub>Josefa Lia Stoisser et al. · arXiv 2025 · uncertainty: tool/environment</sub>

### Training and Distillation <sub>&nbsp;3 papers</sub>

- [A Survey of Reasoning and Agentic Systems in Time Series with Large Language Models](https://arxiv.org/abs/2509.11575) `survey`<br><sub>Ching Chang et al. · arXiv 2025 · uncertainty: tool/environment, accumulated</sub>
- [Small Language Models for Agentic Systems: A Survey of Architectures, Capabilities, and Deployment Trade offs](https://arxiv.org/abs/2510.03847) `survey`<br><sub>Raghav Sharma and Manan Mehta · arXiv 2025 · uncertainty: tool/environment</sub>
- [The Five Ws of Multi-Agent Communication: Who Talks to Whom, When, What, and Why — A Survey from MARL to Emergent Language and LLMs](https://arxiv.org/abs/2602.11583) `survey`<br><sub>Jingdi Chen et al. · arXiv 2026 · uncertainty: tool/environment, inter-agent</sub>

### Systems, Analyses, Benchmarks, and Other Work <sub>&nbsp;10 papers</sub>

- [Towards Uncertainty-Aware Language Agent](https://doi.org/10.18653/v1/2024.findings-acl.398)<br><sub>Jiuzhou Han et al. · Findings of ACL 2024 · uncertainty: tool/environment</sub>
- [A Survey on Trustworthy LLM Agents: Threats and Countermeasures](https://arxiv.org/abs/2503.09648) `survey`<br><sub>Miao Yu et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Don't Think Twice! Over-Reasoning Impairs Confidence Calibration](https://arxiv.org/abs/2508.15050)<br><sub>Romain Lacombe et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Evaluation and Benchmarking of LLM Agents: A Survey](https://doi.org/10.1145/3711896.3736570) `survey`<br><sub>Mahmoud Mohammadi et al. · KDD 2025 · uncertainty: tool/environment</sub>
- [Taming Uncertainty via Automation: Observing, Analyzing, and Optimizing Agentic AI Systems](https://www.semanticscholar.org/paper/997ad73dbbbaeb9dfcb2e733b1923a5789d8808f)<br><sub>Dany Moshkovich and Sergey Zeltyn · ASE 2025 · uncertainty: tool/environment</sub>
- [Every Response Counts: Quantifying Uncertainty of LLM-based Multi-Agent Systems through Tensor Decomposition](https://doi.org/10.18653/v1/2026.acl-long.737)<br><sub>Tiejin Chen et al. · ACL 2026 · uncertainty: accumulated, inter-agent</sub>
- [From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents](https://arxiv.org/abs/2606.04990) `survey`<br><sub>Yiqi Wang et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [PruneRAG: Confidence-Guided Query Decomposition Trees for Efficient Retrieval-Augmented Generation](https://doi.org/10.1145/3774904.3792103)<br><sub>Shuguang Jiao et al. · The Web Conference 2026 · uncertainty: tool/environment</sub>
- [Reliable and Responsible Foundation Models: A Comprehensive Survey](https://arxiv.org/abs/2602.08145) `survey`<br><sub>Xinyu Yang et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Structured Uncertainty guided Clarification for LLM Agents](https://doi.org/10.18653/v1/2026.findings-acl.2028)<br><sub>Manan Suri et al. · Findings of ACL 2026 · uncertainty: epistemic, tool/environment</sub>

<div align="right"><sub><a href="#contents">back to top ↑</a></sub></div>

---

## Retrieval and Memory

*Reliability signals for retrieval-augmented generation and agent memory.* — **66** papers.

### Sampling and Consistency <sub>&nbsp;19 papers</sub>

- [Language Models (Mostly) Know What They Know](https://arxiv.org/abs/2207.05221)<br><sub>Saurav Kadavath et al. · arXiv 2022 · uncertainty: tool/environment</sub>
- [SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models](https://doi.org/10.18653/v1/2023.emnlp-main.557)<br><sub>Potsawee Manakul et al. · EMNLP 2023 · uncertainty: tool/environment</sub>
- [UncertaintyRAG: Span-Level Uncertainty Enhanced Long-Context Modeling for Retrieval-Augmented Generation](https://arxiv.org/abs/2410.02719)<br><sub>Zixuan Li et al. · arXiv 2024 · uncertainty: tool/environment</sub>
- [Energy Landscapes Enable Reliable Abstention in Retrieval-Augmented Large Language Models for Healthcare](https://arxiv.org/abs/2509.04482)<br><sub>Ravi Shankar et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Measuring the Impact of Lexical Training Data Coverage on Hallucination Detection in Large Language Models](https://arxiv.org/abs/2511.17946)<br><sub>Shuo Zhang et al. · arXiv 2025 · uncertainty: epistemic, tool/environment</sub>
- [Towards Agents That Know When They Don't Know: Uncertainty as a Control Signal for Structured Reasoning](https://arxiv.org/abs/2509.02401)<br><sub>Josefa Lia Stoisser et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [CAR: Query-Guided Confidence-Aware Reranking for Retrieval-Augmented Generation](https://arxiv.org/abs/2605.04495)<br><sub>Zhipeng Song et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [CoMet: Context and Multiplicity Decomposition for Multimodal Uncertainty Estimation](https://arxiv.org/abs/2606.32012)<br><sub>Sanghyuk Chun et al. · arXiv 2026</sub>
- [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://arxiv.org/abs/2603.20975)<br><sub>Bo Jiang · arXiv 2026 · uncertainty: inter-agent</sub>
- [GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates](https://arxiv.org/abs/2606.20479)<br><sub>Nastaran Darabi et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation](https://arxiv.org/abs/2605.03534)<br><sub>Jingxi Qiu et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [TIAR: Trajectory-Informed Advantage Reweighting for LLM Abstention Learning](https://arxiv.org/abs/2605.25850)<br><sub>Muyu Pan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs for Consistent Software Artifact Management](https://doi.org/10.1109/meco70748.2026.11579021)<br><sub>Mohamed Essam et al. · MECO 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [TrustTrade: Human-Inspired Selective Consensus Reduces Decision Uncertainty in LLM Trading Agents](https://arxiv.org/abs/2603.22567)<br><sub>Minghan Li et al. · arXiv 2026 · uncertainty: epistemic, tool/environment, inter-agent</sub>
- [UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)<br><sub>Temitayo Olamilekan Ogunsusi et al. · arXiv 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [Uncertainty Decomposition for Clarification Seeking in LLM Agents](https://arxiv.org/abs/2606.19559)<br><sub>Gregory Matsnev · arXiv 2026 · uncertainty: aleatoric, epistemic</sub>
- [Uncertainty Quantification for Multimodal Retrieval Augmented Generation](https://doi.org/10.1145/3805713.3820431)<br><sub>Simon Binz et al. · ICTIR 2026 · uncertainty: tool/environment, accumulated</sub>
- [When Planning Fails Despite Correct Execution: On Epistemic Calibration for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2605.23414)<br><sub>Zehao Wang et al. · arXiv 2026 · uncertainty: epistemic</sub>

### Verbalized Confidence <sub>&nbsp;3 papers</sub>

- [Agent-BRACE: Decoupling Beliefs from Actions in Long-Horizon Tasks via Verbalized State Uncertainty](https://arxiv.org/abs/2605.11436)<br><sub>Joykirat Singh et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Influential Training Data Retrieval for Explaining Verbalized Confidence of LLMs](https://arxiv.org/abs/2601.10645)<br><sub>Yuxi Xia et al. · ECIR 2026 · uncertainty: tool/environment</sub>
- [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://doi.org/10.18653/v1/2026.acl-long.520)<br><sub>Weihao Xuan et al. · ACL 2026 · uncertainty: aleatoric, tool/environment</sub>

### Conformal Prediction <sub>&nbsp;6 papers</sub>

- [CONFLARE: CONFormal LArge language model REtrieval](https://arxiv.org/abs/2404.04287)<br><sub>Pouria Rouzrokh et al. · arXiv 2024 · uncertainty: tool/environment, accumulated</sub>
- [Conformal Prediction Sets for Next-Token Prediction in Large Language Models: Balancing Coverage Guarantees with Set Efficiency](https://arxiv.org/abs/2512.22682)<br><sub>Yoshith Roy Kotla and Varshith Roy Kotla · arXiv 2025</sub>
- [Seeing and Reasoning with Confidence: Supercharging Multimodal LLMs with an Uncertainty-Aware Agentic Framework](https://arxiv.org/abs/2503.08308)<br><sub>Zhuo Zhi et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates](https://arxiv.org/abs/2606.20479)<br><sub>Nastaran Darabi et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Principled context engineering for RAG: Statistical guarantees via conformal prediction](https://arxiv.org/abs/2511.17908)<br><sub>Debashish Chakraborty et al. · ECIR 2026 · uncertainty: tool/environment</sub>
- [URAG: A Benchmark for Uncertainty Quantification in Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2603.19281)<br><sub>Vinh Nguyen et al. · arXiv 2026 · uncertainty: tool/environment</sub>

### Bayesian and Ensemble Methods <sub>&nbsp;5 papers</sub>

- [Agent-BRACE: Decoupling Beliefs from Actions in Long-Horizon Tasks via Verbalized State Uncertainty](https://arxiv.org/abs/2605.11436)<br><sub>Joykirat Singh et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Bayesian Uncertainty Propagation for Agentic RAG Pipelines: A Proof-of-Concept Study on Multi-Hop Question Answering](https://arxiv.org/abs/2607.00972)<br><sub>Louis Donaldson et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://arxiv.org/abs/2603.20975)<br><sub>Bo Jiang · arXiv 2026 · uncertainty: inter-agent</sub>
- [Uncertainty-Aware Clarification in LLM Agents with Information Gain](https://arxiv.org/abs/2606.03135)<br><sub>Mengyi Deng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis](https://arxiv.org/abs/2604.05116)<br><sub>Xuyang Shen et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Calibration-Evaluated Methods <sub>&nbsp;32 papers</sub>

- [Language Models (Mostly) Know What They Know](https://arxiv.org/abs/2207.05221)<br><sub>Saurav Kadavath et al. · arXiv 2022 · uncertainty: tool/environment</sub>
- [CONFLARE: CONFormal LArge language model REtrieval](https://arxiv.org/abs/2404.04287)<br><sub>Pouria Rouzrokh et al. · arXiv 2024 · uncertainty: tool/environment, accumulated</sub>
- [UncertaintyRAG: Span-Level Uncertainty Enhanced Long-Context Modeling for Retrieval-Augmented Generation](https://arxiv.org/abs/2410.02719)<br><sub>Zixuan Li et al. · arXiv 2024 · uncertainty: tool/environment</sub>
- [A Survey on Autonomy-Induced Security Risks in Large Model-Based Agents](https://arxiv.org/abs/2506.23844) `survey`<br><sub>Hang Su et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Conformal Prediction Sets for Next-Token Prediction in Large Language Models: Balancing Coverage Guarantees with Set Efficiency](https://arxiv.org/abs/2512.22682)<br><sub>Yoshith Roy Kotla and Varshith Roy Kotla · arXiv 2025</sub>
- [Energy Landscapes Enable Reliable Abstention in Retrieval-Augmented Large Language Models for Healthcare](https://arxiv.org/abs/2509.04482)<br><sub>Ravi Shankar et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Seeing and Reasoning with Confidence: Supercharging Multimodal LLMs with an Uncertainty-Aware Agentic Framework](https://arxiv.org/abs/2503.08308)<br><sub>Zhuo Zhi et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Small Language Models for Agentic Systems: A Survey of Architectures, Capabilities, and Deployment Trade offs](https://arxiv.org/abs/2510.03847) `survey`<br><sub>Raghav Sharma and Manan Mehta · arXiv 2025 · uncertainty: tool/environment</sub>
- [Towards Agents That Know When They Don't Know: Uncertainty as a Control Signal for Structured Reasoning](https://arxiv.org/abs/2509.02401)<br><sub>Josefa Lia Stoisser et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Why Uncertainty Estimation Methods Fall Short in RAG: An Axiomatic Analysis](https://doi.org/10.18653/v1/2025.findings-acl.852)<br><sub>Heydar Soudani et al. · Findings of ACL 2025 · uncertainty: tool/environment</sub>
- [Agent-BRACE: Decoupling Beliefs from Actions in Long-Horizon Tasks via Verbalized State Uncertainty](https://arxiv.org/abs/2605.11436)<br><sub>Joykirat Singh et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [BalanceRAG: Joint Risk Calibration for Cascaded Retrieval-Augmented Generation](https://arxiv.org/abs/2605.20084)<br><sub>Zijun Jia et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Bayesian Uncertainty Propagation for Agentic RAG Pipelines: A Proof-of-Concept Study on Multi-Hop Question Answering](https://arxiv.org/abs/2607.00972)<br><sub>Louis Donaldson et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [CAR: Query-Guided Confidence-Aware Reranking for Retrieval-Augmented Generation](https://arxiv.org/abs/2605.04495)<br><sub>Zhipeng Song et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [DenoiseFlow: Uncertainty-Aware Denoising for Reliable LLM Agentic Workflows](https://arxiv.org/abs/2603.00532)<br><sub>Yandong Yan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://arxiv.org/abs/2603.20975)<br><sub>Bo Jiang · arXiv 2026 · uncertainty: inter-agent</sub>
- [Don't Go Breaking My LLM: The Impact of Pruning Attention Layers on Explanation Faithfulness and Confidence Calibration](https://arxiv.org/abs/2606.24970)<br><sub>Pietro Tropeano et al. · arXiv 2026</sub>
- [ERA: Evidence-based Reliability Alignment for Honest Retrieval-Augmented Generation](https://arxiv.org/abs/2604.20854)<br><sub>Sunguk Shin et al. · arXiv 2026 · uncertainty: aleatoric, epistemic, tool/environment</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Leveraging Data to Say No: Memory Augmented Plug-and-Play Selective Prediction](https://arxiv.org/abs/2601.22570)<br><sub>Aditya Sarkar et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [NOVA: NOise-aware Verbal Confidence CAlibration for Robust Large Language Models in RAG Systems](https://arxiv.org/abs/2601.11004)<br><sub>Jiayu Liu et al. · arXiv 2026 · uncertainty: epistemic, tool/environment</sub>
- [Principled context engineering for RAG: Statistical guarantees via conformal prediction](https://arxiv.org/abs/2511.17908)<br><sub>Debashish Chakraborty et al. · ECIR 2026 · uncertainty: tool/environment</sub>
- [Sequential Consensus for Multi-Agent LLM Debates: A Wald-SPRT compute governor with calibration-based failure detection](https://arxiv.org/abs/2605.19193)<br><sub>Andrea Morandi · arXiv 2026 · uncertainty: accumulated, inter-agent</sub>
- [SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation](https://arxiv.org/abs/2605.03534)<br><sub>Jingxi Qiu et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://doi.org/10.18653/v1/2026.acl-long.520)<br><sub>Weihao Xuan et al. · ACL 2026 · uncertainty: aleatoric, tool/environment</sub>
- [Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs for Consistent Software Artifact Management](https://doi.org/10.1109/meco70748.2026.11579021)<br><sub>Mohamed Essam et al. · MECO 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [TrustTrade: Human-Inspired Selective Consensus Reduces Decision Uncertainty in LLM Trading Agents](https://arxiv.org/abs/2603.22567)<br><sub>Minghan Li et al. · arXiv 2026 · uncertainty: epistemic, tool/environment, inter-agent</sub>
- [UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)<br><sub>Temitayo Olamilekan Ogunsusi et al. · arXiv 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [Uncertainty Decomposition for Clarification Seeking in LLM Agents](https://arxiv.org/abs/2606.19559)<br><sub>Gregory Matsnev · arXiv 2026 · uncertainty: aleatoric, epistemic</sub>
- [Uncertainty Quantification for Multimodal Retrieval Augmented Generation](https://doi.org/10.1145/3805713.3820431)<br><sub>Simon Binz et al. · ICTIR 2026 · uncertainty: tool/environment, accumulated</sub>
- [VulnAgent-R2: Evidence-Calibrated Multi-Agent Auditing for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2603.13384)<br><sub>Renwei Meng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [When Planning Fails Despite Correct Execution: On Epistemic Calibration for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2605.23414)<br><sub>Zehao Wang et al. · arXiv 2026 · uncertainty: epistemic</sub>

### Recalibration <sub>&nbsp;3 papers</sub>

- [MMBoundary: Advancing MLLM Knowledge Boundary Awareness through Reasoning Step Confidence Calibration](https://doi.org/10.18653/v1/2025.acl-long.802)<br><sub>Zhitao He et al. · ACL 2025 · uncertainty: aleatoric, accumulated</sub>
- [Calibrate-Then-Act: Cost-Aware Exploration in LLM Agents](https://arxiv.org/abs/2602.16699)<br><sub>Wenxuan Ding et al. · arXiv 2026 · uncertainty: aleatoric, tool/environment</sub>
- [When to Trust: A Causality-Aware Calibration Framework for Accurate Knowledge Graph Retrieval-Augmented Generation](https://doi.org/10.1145/3774904.3792358)<br><sub>Jing Ren et al. · The Web Conference 2026 · uncertainty: tool/environment</sub>

### Propagation and Trajectory Methods <sub>&nbsp;15 papers</sub>

- [LLM-Based Agentic Negotiation for 6G: Addressing Uncertainty Neglect and Tail-Event Risk](https://arxiv.org/abs/2511.19175)<br><sub>Hatim Chergui et al. · arXiv 2025 · uncertainty: epistemic, accumulated</sub>
- [Agent-BRACE: Decoupling Beliefs from Actions in Long-Horizon Tasks via Verbalized State Uncertainty](https://arxiv.org/abs/2605.11436)<br><sub>Joykirat Singh et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Bayesian Uncertainty Propagation for Agentic RAG Pipelines: A Proof-of-Concept Study on Multi-Hop Question Answering](https://arxiv.org/abs/2607.00972)<br><sub>Louis Donaldson et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [DenoiseFlow: Uncertainty-Aware Denoising for Reliable LLM Agentic Workflows](https://arxiv.org/abs/2603.00532)<br><sub>Yandong Yan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates](https://arxiv.org/abs/2606.20479)<br><sub>Nastaran Darabi et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Managing Uncertainty in LLM-based Multi-Agent System Operation](https://arxiv.org/abs/2602.23005)<br><sub>Man Zhang et al. · arXiv 2026 · uncertainty: accumulated, inter-agent</sub>
- [ReThinker: Scientific Reasoning by Rethinking with Guided Reflection and Confidence Control](https://arxiv.org/abs/2602.04496)<br><sub>Zhentao Tang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Sequential Consensus for Multi-Agent LLM Debates: A Wald-SPRT compute governor with calibration-based failure detection](https://arxiv.org/abs/2605.19193)<br><sub>Andrea Morandi · arXiv 2026 · uncertainty: accumulated, inter-agent</sub>
- [TableMind: An Autonomous Programmatic Agent for Tool-Augmented Table Reasoning](https://doi.org/10.1145/3773966.3777932)<br><sub>Chuang Jiang et al. · WSDM 2026 · uncertainty: aleatoric, epistemic, tool/environment, accumulated</sub>
- [TIAR: Trajectory-Informed Advantage Reweighting for LLM Abstention Learning](https://arxiv.org/abs/2605.25850)<br><sub>Muyu Pan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs for Consistent Software Artifact Management](https://doi.org/10.1109/meco70748.2026.11579021)<br><sub>Mohamed Essam et al. · MECO 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)<br><sub>Temitayo Olamilekan Ogunsusi et al. · arXiv 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis](https://arxiv.org/abs/2604.05116)<br><sub>Xuyang Shen et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [VulnAgent-R2: Evidence-Calibrated Multi-Agent Auditing for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2603.13384)<br><sub>Renwei Meng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>

### Abstention and Deferral <sub>&nbsp;14 papers</sub>

- [A Survey on Autonomy-Induced Security Risks in Large Model-Based Agents](https://arxiv.org/abs/2506.23844) `survey`<br><sub>Hang Su et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Energy Landscapes Enable Reliable Abstention in Retrieval-Augmented Large Language Models for Healthcare](https://arxiv.org/abs/2509.04482)<br><sub>Ravi Shankar et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Know Your Limits: A Survey of Abstention in Large Language Models](https://openalex.org/W4411934268) `survey`<br><sub>Bingbing Wen et al. · TACL 2025</sub>
- [Search Wisely: Mitigating Sub-optimal Agentic Searches By Reducing Uncertainty](https://doi.org/10.18653/v1/2025.emnlp-main.998)<br><sub>Peilin Wu et al. · EMNLP 2025 · uncertainty: tool/environment, accumulated</sub>
- [Towards Agents That Know When They Don't Know: Uncertainty as a Control Signal for Structured Reasoning](https://arxiv.org/abs/2509.02401)<br><sub>Josefa Lia Stoisser et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Ask or Assume? Uncertainty-Aware Clarification-Seeking in Coding Agents](https://arxiv.org/abs/2603.26233)<br><sub>Nicholas Edwards and Sebastian Schuster · arXiv 2026</sub>
- [BalanceRAG: Joint Risk Calibration for Cascaded Retrieval-Augmented Generation](https://arxiv.org/abs/2605.20084)<br><sub>Zijun Jia et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Bayesian Uncertainty Propagation for Agentic RAG Pipelines: A Proof-of-Concept Study on Multi-Hop Question Answering](https://arxiv.org/abs/2607.00972)<br><sub>Louis Donaldson et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Calibrate-Then-Act: Cost-Aware Exploration in LLM Agents](https://arxiv.org/abs/2602.16699)<br><sub>Wenxuan Ding et al. · arXiv 2026 · uncertainty: aleatoric, tool/environment</sub>
- [ERA: Evidence-based Reliability Alignment for Honest Retrieval-Augmented Generation](https://arxiv.org/abs/2604.20854)<br><sub>Sunguk Shin et al. · arXiv 2026 · uncertainty: aleatoric, epistemic, tool/environment</sub>
- [Leveraging Data to Say No: Memory Augmented Plug-and-Play Selective Prediction](https://arxiv.org/abs/2601.22570)<br><sub>Aditya Sarkar et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation](https://arxiv.org/abs/2605.03534)<br><sub>Jingxi Qiu et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [The Yes-Man Syndrome: Benchmarking Abstention in Embodied Robotic Agents](https://arxiv.org/abs/2605.20544)<br><sub>Doguhan Yeke et al. · arXiv 2026 · uncertainty: aleatoric, tool/environment</sub>
- [TIAR: Trajectory-Informed Advantage Reweighting for LLM Abstention Learning](https://arxiv.org/abs/2605.25850)<br><sub>Muyu Pan et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Training and Distillation <sub>&nbsp;2 papers</sub>

- [Small Language Models for Agentic Systems: A Survey of Architectures, Capabilities, and Deployment Trade offs](https://arxiv.org/abs/2510.03847) `survey`<br><sub>Raghav Sharma and Manan Mehta · arXiv 2025 · uncertainty: tool/environment</sub>
- [NOVA: NOise-aware Verbal Confidence CAlibration for Robust Large Language Models in RAG Systems](https://arxiv.org/abs/2601.11004)<br><sub>Jiayu Liu et al. · arXiv 2026 · uncertainty: epistemic, tool/environment</sub>

### Systems, Analyses, Benchmarks, and Other Work <sub>&nbsp;16 papers</sub>

- [A Survey on Context-Aware Multi-Agent Systems: Techniques, Challenges and Future Directions](https://arxiv.org/abs/2402.01968) `survey`<br><sub>Hung Du et al. · arXiv 2024 · uncertainty: tool/environment</sub>
- [A Survey on Trustworthy LLM Agents: Threats and Countermeasures](https://arxiv.org/abs/2503.09648) `survey`<br><sub>Miao Yu et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Evaluation and Benchmarking of LLM Agents: A Survey](https://doi.org/10.1145/3711896.3736570) `survey`<br><sub>Mahmoud Mohammadi et al. · KDD 2025 · uncertainty: tool/environment</sub>
- [How Many Human Survey Respondents is a Large Language Model Worth? An Uncertainty Quantification Perspective](https://arxiv.org/abs/2502.17773) `survey`<br><sub>Chengpiao Huang et al. · arXiv 2025</sub>
- [MIRAGE-Bench: LLM Agent is Hallucinating and Where to Find Them](https://arxiv.org/abs/2507.21017)<br><sub>Weichen Zhang et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Position: Uncertainty Quantification Needs Reassessment for Large-language Model Agents](https://arxiv.org/abs/2505.22655)<br><sub>Michael Kirchhof et al. · arXiv 2025 · uncertainty: aleatoric, epistemic</sub>
- [Survey of LLM Agent Communication with MCP: A Software Design Pattern Centric Review](https://arxiv.org/abs/2506.05364) `survey`<br><sub>Anjana Sarkar and Soumyendu Sarkar · arXiv 2025</sub>
- [Taming Uncertainty via Automation: Observing, Analyzing, and Optimizing Agentic AI Systems](https://www.semanticscholar.org/paper/997ad73dbbbaeb9dfcb2e733b1923a5789d8808f)<br><sub>Dany Moshkovich and Sergey Zeltyn · ASE 2025 · uncertainty: tool/environment</sub>
- [Why Uncertainty Estimation Methods Fall Short in RAG: An Axiomatic Analysis](https://doi.org/10.18653/v1/2025.findings-acl.852)<br><sub>Heydar Soudani et al. · Findings of ACL 2025 · uncertainty: tool/environment</sub>
- [Don't Go Breaking My LLM: The Impact of Pruning Attention Layers on Explanation Faithfulness and Confidence Calibration](https://arxiv.org/abs/2606.24970)<br><sub>Pietro Tropeano et al. · arXiv 2026</sub>
- [EquiMem: Calibrating Shared Memory in Multi-Agent Debate via Game-Theoretic Equilibrium](https://arxiv.org/abs/2605.09278)<br><sub>Yuqiao Meng et al. · arXiv 2026 · uncertainty: tool/environment, inter-agent</sub>
- [Faithfulness-Aware Uncertainty Quantification for Fact-Checking the Output of Retrieval-Augmented Generation](https://doi.org/10.18653/v1/2026.findings-acl.338)<br><sub>Ekaterina Fadeeva et al. · Findings of ACL 2026 · uncertainty: tool/environment</sub>
- [From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents](https://arxiv.org/abs/2606.04990) `survey`<br><sub>Yiqi Wang et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [PruneRAG: Confidence-Guided Query Decomposition Trees for Efficient Retrieval-Augmented Generation](https://doi.org/10.1145/3774904.3792103)<br><sub>Shuguang Jiao et al. · The Web Conference 2026 · uncertainty: tool/environment</sub>
- [QuCo-RAG: Quantifying Uncertainty from the Pre-training Corpus for Dynamic Retrieval-Augmented Generation](https://doi.org/10.18653/v1/2026.findings-acl.812)<br><sub>Dehai Min et al. · Findings of ACL 2026 · uncertainty: epistemic, tool/environment</sub>
- [Structured Uncertainty guided Clarification for LLM Agents](https://doi.org/10.18653/v1/2026.findings-acl.2028)<br><sub>Manan Suri et al. · Findings of ACL 2026 · uncertainty: epistemic, tool/environment</sub>

<div align="right"><sub><a href="#contents">back to top ↑</a></sub></div>

---

## Multi-Step Reasoning and Trajectories

*Step-wise uncertainty, propagation, and whole-trajectory reliability.* — **26** papers.

### Token Probability <sub>&nbsp;1 paper</sub>

- [Self-Evaluating LLMs for Multi-Step Tasks: Stepwise Confidence Estimation for Failure Detection](https://arxiv.org/abs/2511.07364)<br><sub>Vaibhav Mavi et al. · arXiv 2025 · uncertainty: accumulated</sub>

### Sampling and Consistency <sub>&nbsp;6 papers</sub>

- [Calibrating Reasoning in Language Models with Internal Consistency](https://doi.org/10.52202/079017-3647)<br><sub>Zhihui Xie et al. · NeurIPS 2024</sub>
- [UProp: Investigating the Uncertainty Propagation of LLMs in Multi-Step Agentic Decision-Making](https://arxiv.org/abs/2506.17419)<br><sub>Jinhao Duan et al. · arXiv 2025 · uncertainty: accumulated</sub>
- [CAR-bench: Evaluating the Consistency and Limit-Awareness of LLM Agents under Real-World Uncertainty](https://doi.org/10.18653/v1/2026.acl-long.1886)<br><sub>Johannes Kirmayr et al. · ACL 2026 · uncertainty: tool/environment</sub>
- [GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates](https://arxiv.org/abs/2606.20479)<br><sub>Nastaran Darabi et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [TIAR: Trajectory-Informed Advantage Reweighting for LLM Abstention Learning](https://arxiv.org/abs/2605.25850)<br><sub>Muyu Pan et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Verbalized Confidence <sub>&nbsp;3 papers</sub>

- [Calibrating Reasoning in Language Models with Internal Consistency](https://doi.org/10.52202/079017-3647)<br><sub>Zhihui Xie et al. · NeurIPS 2024</sub>
- [Verbalized Confidence Triggers Self-Verification: Emergent Behavior Without Explicit Reasoning Supervision](https://arxiv.org/abs/2506.03723)<br><sub>Chaeyun Jang et al. · arXiv 2025</sub>
- [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://doi.org/10.18653/v1/2026.acl-long.520)<br><sub>Weihao Xuan et al. · ACL 2026 · uncertainty: aleatoric, tool/environment</sub>

### Conformal Prediction <sub>&nbsp;2 papers</sub>

- [Seeing and Reasoning with Confidence: Supercharging Multimodal LLMs with an Uncertainty-Aware Agentic Framework](https://arxiv.org/abs/2503.08308)<br><sub>Zhuo Zhi et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates](https://arxiv.org/abs/2606.20479)<br><sub>Nastaran Darabi et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Bayesian and Ensemble Methods <sub>&nbsp;1 paper</sub>

- [Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis](https://arxiv.org/abs/2604.05116)<br><sub>Xuyang Shen et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Calibration-Evaluated Methods <sub>&nbsp;11 papers</sub>

- [Calibrating Reasoning in Language Models with Internal Consistency](https://doi.org/10.52202/079017-3647)<br><sub>Zhihui Xie et al. · NeurIPS 2024</sub>
- [Seeing and Reasoning with Confidence: Supercharging Multimodal LLMs with an Uncertainty-Aware Agentic Framework](https://arxiv.org/abs/2503.08308)<br><sub>Zhuo Zhi et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [UProp: Investigating the Uncertainty Propagation of LLMs in Multi-Step Agentic Decision-Making](https://arxiv.org/abs/2506.17419)<br><sub>Jinhao Duan et al. · arXiv 2025 · uncertainty: accumulated</sub>
- [Verbalized Confidence Triggers Self-Verification: Emergent Behavior Without Explicit Reasoning Supervision](https://arxiv.org/abs/2506.03723)<br><sub>Chaeyun Jang et al. · arXiv 2025</sub>
- [Agentic Confidence Calibration](https://arxiv.org/abs/2601.15778)<br><sub>Jiaxin Zhang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Calibration Is Not Control: Why LLM-Agent Oversight Needs Intervention](https://arxiv.org/abs/2606.21399)<br><sub>Chubin Zhang et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [DenoiseFlow: Uncertainty-Aware Denoising for Reliable LLM Agentic Workflows](https://arxiv.org/abs/2603.00532)<br><sub>Yandong Yan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [ReDAct: Uncertainty-Aware Deferral for LLM Agents](https://arxiv.org/abs/2604.07036)<br><sub>Dzianis Piatrashyn et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Selaur: Self evolving LLM agent via uncertainty-aware rewards](https://arxiv.org/abs/2602.21158)<br><sub>Dengjia Zhang et al. · KDD 2026 · uncertainty: accumulated</sub>
- [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://doi.org/10.18653/v1/2026.acl-long.520)<br><sub>Weihao Xuan et al. · ACL 2026 · uncertainty: aleatoric, tool/environment</sub>

### Recalibration <sub>&nbsp;1 paper</sub>

- [MMBoundary: Advancing MLLM Knowledge Boundary Awareness through Reasoning Step Confidence Calibration](https://doi.org/10.18653/v1/2025.acl-long.802)<br><sub>Zhitao He et al. · ACL 2025 · uncertainty: aleatoric, accumulated</sub>

### Propagation and Trajectory Methods <sub>&nbsp;15 papers</sub>

- [SAUP: Situation Awareness Uncertainty Propagation on LLM Agent](https://arxiv.org/abs/2412.01033)<br><sub>Qiwei Zhao et al. · arXiv 2024 · uncertainty: tool/environment, accumulated</sub>
- [Auditing Meta-Cognitive Hallucinations in Reasoning Large Language Models](https://arxiv.org/abs/2505.13143)<br><sub>Haolang Lu et al. · arXiv 2025 · uncertainty: tool/environment, accumulated</sub>
- [UProp: Investigating the Uncertainty Propagation of LLMs in Multi-Step Agentic Decision-Making](https://arxiv.org/abs/2506.17419)<br><sub>Jinhao Duan et al. · arXiv 2025 · uncertainty: accumulated</sub>
- [Agentic Confidence Calibration](https://arxiv.org/abs/2601.15778)<br><sub>Jiaxin Zhang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Calibration Is Not Control: Why LLM-Agent Oversight Needs Intervention](https://arxiv.org/abs/2606.21399)<br><sub>Chubin Zhang et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [DenoiseFlow: Uncertainty-Aware Denoising for Reliable LLM Agentic Workflows](https://arxiv.org/abs/2603.00532)<br><sub>Yandong Yan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Exploring Agentic Tool-Calling Decisions via Uncertainty-Aligned Reinforcement Learning](https://arxiv.org/abs/2606.06976)<br><sub>Yijin Zhou et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates](https://arxiv.org/abs/2606.20479)<br><sub>Nastaran Darabi et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [ReDAct: Uncertainty-Aware Deferral for LLM Agents](https://arxiv.org/abs/2604.07036)<br><sub>Dzianis Piatrashyn et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [ReThinker: Scientific Reasoning by Rethinking with Guided Reflection and Confidence Control](https://arxiv.org/abs/2602.04496)<br><sub>Zhentao Tang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Selaur: Self evolving LLM agent via uncertainty-aware rewards](https://arxiv.org/abs/2602.21158)<br><sub>Dengjia Zhang et al. · KDD 2026 · uncertainty: accumulated</sub>
- [TableMind: An Autonomous Programmatic Agent for Tool-Augmented Table Reasoning](https://doi.org/10.1145/3773966.3777932)<br><sub>Chuang Jiang et al. · WSDM 2026 · uncertainty: aleatoric, epistemic, tool/environment, accumulated</sub>
- [TIAR: Trajectory-Informed Advantage Reweighting for LLM Abstention Learning](https://arxiv.org/abs/2605.25850)<br><sub>Muyu Pan et al. · arXiv 2026 · uncertainty: accumulated</sub>
- [Uncertainty-Guided Latent Diagnostic Trajectory Learning for Sequential Clinical Diagnosis](https://arxiv.org/abs/2604.05116)<br><sub>Xuyang Shen et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Abstention and Deferral <sub>&nbsp;3 papers</sub>

- [Search Wisely: Mitigating Sub-optimal Agentic Searches By Reducing Uncertainty](https://doi.org/10.18653/v1/2025.emnlp-main.998)<br><sub>Peilin Wu et al. · EMNLP 2025 · uncertainty: tool/environment, accumulated</sub>
- [ReDAct: Uncertainty-Aware Deferral for LLM Agents](https://arxiv.org/abs/2604.07036)<br><sub>Dzianis Piatrashyn et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [TIAR: Trajectory-Informed Advantage Reweighting for LLM Abstention Learning](https://arxiv.org/abs/2605.25850)<br><sub>Muyu Pan et al. · arXiv 2026 · uncertainty: accumulated</sub>

### Systems, Analyses, Benchmarks, and Other Work <sub>&nbsp;3 papers</sub>

- [Every Response Counts: Quantifying Uncertainty of LLM-based Multi-Agent Systems through Tensor Decomposition](https://doi.org/10.18653/v1/2026.acl-long.737)<br><sub>Tiejin Chen et al. · ACL 2026 · uncertainty: accumulated, inter-agent</sub>
- [PruneRAG: Confidence-Guided Query Decomposition Trees for Efficient Retrieval-Augmented Generation](https://doi.org/10.1145/3774904.3792103)<br><sub>Shuguang Jiao et al. · The Web Conference 2026 · uncertainty: tool/environment</sub>
- [Structured Uncertainty guided Clarification for LLM Agents](https://doi.org/10.18653/v1/2026.findings-acl.2028)<br><sub>Manan Suri et al. · Findings of ACL 2026 · uncertainty: epistemic, tool/environment</sub>

<div align="right"><sub><a href="#contents">back to top ↑</a></sub></div>

---

## Multi-Agent Coordination

*Uncertainty created, communicated, or aggregated across interacting agents.* — **23** papers.

### Sampling and Consistency <sub>&nbsp;8 papers</sub>

- [Counterfactual Graph for Multi-Agent LLM Calibration](https://arxiv.org/abs/2605.30653)<br><sub>Jiatan Huang et al. · arXiv 2026 · uncertainty: inter-agent</sub>
- [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://arxiv.org/abs/2603.20975)<br><sub>Bo Jiang · arXiv 2026 · uncertainty: inter-agent</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA](https://arxiv.org/abs/2603.24481)<br><sub>John Ray B. Martinez · arXiv 2026 · uncertainty: inter-agent</sub>
- [Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs for Consistent Software Artifact Management](https://doi.org/10.1109/meco70748.2026.11579021)<br><sub>Mohamed Essam et al. · MECO 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [TrustTrade: Human-Inspired Selective Consensus Reduces Decision Uncertainty in LLM Trading Agents](https://arxiv.org/abs/2603.22567)<br><sub>Minghan Li et al. · arXiv 2026 · uncertainty: epistemic, tool/environment, inter-agent</sub>
- [UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)<br><sub>Temitayo Olamilekan Ogunsusi et al. · arXiv 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [When Planning Fails Despite Correct Execution: On Epistemic Calibration for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2605.23414)<br><sub>Zehao Wang et al. · arXiv 2026 · uncertainty: epistemic</sub>

### Verbalized Confidence <sub>&nbsp;1 paper</sub>

- [Confidence-Calibrated Small-Large Language Model Collaboration for Cost-Efficient Reasoning](https://www.semanticscholar.org/paper/046858ffec7540e60840e9fa234bd61612ae6cf6)<br><sub>Chuang Zhang et al. · EACL 2026 · uncertainty: inter-agent</sub>

### Bayesian and Ensemble Methods <sub>&nbsp;3 papers</sub>

- [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://arxiv.org/abs/2603.20975)<br><sub>Bo Jiang · arXiv 2026 · uncertainty: inter-agent</sub>
- [Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA](https://arxiv.org/abs/2603.24481)<br><sub>John Ray B. Martinez · arXiv 2026 · uncertainty: inter-agent</sub>
- [The Origins of Stochasticity: Comprehensive Investigations on Uncertainty Quantification for Large Language Models](https://arxiv.org/abs/2606.22792)<br><sub>Xiang-Jun Ou et al. · arXiv 2026 · uncertainty: aleatoric, epistemic, tool/environment</sub>

### Calibration-Evaluated Methods <sub>&nbsp;13 papers</sub>

- [Confidence-Calibrated Small-Large Language Model Collaboration for Cost-Efficient Reasoning](https://www.semanticscholar.org/paper/046858ffec7540e60840e9fa234bd61612ae6cf6)<br><sub>Chuang Zhang et al. · EACL 2026 · uncertainty: inter-agent</sub>
- [Counterfactual Graph for Multi-Agent LLM Calibration](https://arxiv.org/abs/2605.30653)<br><sub>Jiatan Huang et al. · arXiv 2026 · uncertainty: inter-agent</sub>
- [DiscoUQ: Structured Disagreement Analysis for Uncertainty Quantification in LLM Agent Ensembles](https://arxiv.org/abs/2603.20975)<br><sub>Bo Jiang · arXiv 2026 · uncertainty: inter-agent</sub>
- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA](https://arxiv.org/abs/2603.24481)<br><sub>John Ray B. Martinez · arXiv 2026 · uncertainty: inter-agent</sub>
- [Sequential Consensus for Multi-Agent LLM Debates: A Wald-SPRT compute governor with calibration-based failure detection](https://arxiv.org/abs/2605.19193)<br><sub>Andrea Morandi · arXiv 2026 · uncertainty: accumulated, inter-agent</sub>
- [The Five Ws of Multi-Agent Communication: Who Talks to Whom, When, What, and Why — A Survey from MARL to Emergent Language and LLMs](https://arxiv.org/abs/2602.11583) `survey`<br><sub>Jingdi Chen et al. · arXiv 2026 · uncertainty: tool/environment, inter-agent</sub>
- [The Origins of Stochasticity: Comprehensive Investigations on Uncertainty Quantification for Large Language Models](https://arxiv.org/abs/2606.22792)<br><sub>Xiang-Jun Ou et al. · arXiv 2026 · uncertainty: aleatoric, epistemic, tool/environment</sub>
- [Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs for Consistent Software Artifact Management](https://doi.org/10.1109/meco70748.2026.11579021)<br><sub>Mohamed Essam et al. · MECO 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [TrustTrade: Human-Inspired Selective Consensus Reduces Decision Uncertainty in LLM Trading Agents](https://arxiv.org/abs/2603.22567)<br><sub>Minghan Li et al. · arXiv 2026 · uncertainty: epistemic, tool/environment, inter-agent</sub>
- [UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)<br><sub>Temitayo Olamilekan Ogunsusi et al. · arXiv 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [VulnAgent-R2: Evidence-Calibrated Multi-Agent Auditing for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2603.13384)<br><sub>Renwei Meng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [When Planning Fails Despite Correct Execution: On Epistemic Calibration for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2605.23414)<br><sub>Zehao Wang et al. · arXiv 2026 · uncertainty: epistemic</sub>

### Propagation and Trajectory Methods <sub>&nbsp;8 papers</sub>

- [Helicase: Uncertainty-Guided Supply Chain Knowledge Graph Construction with Autonomous Multi-Agent LLMs](https://arxiv.org/abs/2605.26835)<br><sub>Yunbo Long et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Managing Uncertainty in LLM-based Multi-Agent System Operation](https://arxiv.org/abs/2602.23005)<br><sub>Man Zhang et al. · arXiv 2026 · uncertainty: accumulated, inter-agent</sub>
- [ReThinker: Scientific Reasoning by Rethinking with Guided Reflection and Confidence Control](https://arxiv.org/abs/2602.04496)<br><sub>Zhentao Tang et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>
- [Sequential Consensus for Multi-Agent LLM Debates: A Wald-SPRT compute governor with calibration-based failure detection](https://arxiv.org/abs/2605.19193)<br><sub>Andrea Morandi · arXiv 2026 · uncertainty: accumulated, inter-agent</sub>
- [TableMind: An Autonomous Programmatic Agent for Tool-Augmented Table Reasoning](https://doi.org/10.1145/3773966.3777932)<br><sub>Chuang Jiang et al. · WSDM 2026 · uncertainty: aleatoric, epistemic, tool/environment, accumulated</sub>
- [Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs for Consistent Software Artifact Management](https://doi.org/10.1109/meco70748.2026.11579021)<br><sub>Mohamed Essam et al. · MECO 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)<br><sub>Temitayo Olamilekan Ogunsusi et al. · arXiv 2026 · uncertainty: tool/environment, accumulated, inter-agent</sub>
- [VulnAgent-R2: Evidence-Calibrated Multi-Agent Auditing for Repository-Level Vulnerability Detection](https://arxiv.org/abs/2603.13384)<br><sub>Renwei Meng et al. · arXiv 2026 · uncertainty: tool/environment, accumulated</sub>

### Abstention and Deferral <sub>&nbsp;3 papers</sub>

- [Ask or Assume? Uncertainty-Aware Clarification-Seeking in Coding Agents](https://arxiv.org/abs/2603.26233)<br><sub>Nicholas Edwards and Sebastian Schuster · arXiv 2026</sub>
- [Confidence-Calibrated Small-Large Language Model Collaboration for Cost-Efficient Reasoning](https://www.semanticscholar.org/paper/046858ffec7540e60840e9fa234bd61612ae6cf6)<br><sub>Chuang Zhang et al. · EACL 2026 · uncertainty: inter-agent</sub>
- [Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA](https://arxiv.org/abs/2603.24481)<br><sub>John Ray B. Martinez · arXiv 2026 · uncertainty: inter-agent</sub>

### Training and Distillation <sub>&nbsp;1 paper</sub>

- [The Five Ws of Multi-Agent Communication: Who Talks to Whom, When, What, and Why — A Survey from MARL to Emergent Language and LLMs](https://arxiv.org/abs/2602.11583) `survey`<br><sub>Jingdi Chen et al. · arXiv 2026 · uncertainty: tool/environment, inter-agent</sub>

### Systems, Analyses, Benchmarks, and Other Work <sub>&nbsp;6 papers</sub>

- [A Survey on Context-Aware Multi-Agent Systems: Techniques, Challenges and Future Directions](https://arxiv.org/abs/2402.01968) `survey`<br><sub>Hung Du et al. · arXiv 2024 · uncertainty: tool/environment</sub>
- [A Survey on Trustworthy LLM Agents: Threats and Countermeasures](https://arxiv.org/abs/2503.09648) `survey`<br><sub>Miao Yu et al. · arXiv 2025 · uncertainty: tool/environment</sub>
- [Survey of LLM Agent Communication with MCP: A Software Design Pattern Centric Review](https://arxiv.org/abs/2506.05364) `survey`<br><sub>Anjana Sarkar and Soumyendu Sarkar · arXiv 2025</sub>
- [EquiMem: Calibrating Shared Memory in Multi-Agent Debate via Game-Theoretic Equilibrium](https://arxiv.org/abs/2605.09278)<br><sub>Yuqiao Meng et al. · arXiv 2026 · uncertainty: tool/environment, inter-agent</sub>
- [Every Response Counts: Quantifying Uncertainty of LLM-based Multi-Agent Systems through Tensor Decomposition](https://doi.org/10.18653/v1/2026.acl-long.737)<br><sub>Tiejin Chen et al. · ACL 2026 · uncertainty: accumulated, inter-agent</sub>
- [From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents](https://arxiv.org/abs/2606.04990) `survey`<br><sub>Yiqi Wang et al. · arXiv 2026 · uncertainty: tool/environment</sub>

<div align="right"><sub><a href="#contents">back to top ↑</a></sub></div>

---

## Agent-General Methods and Surveys

*Work spanning several stages or treating the agentic system as a whole.* — **7** papers.

### Bayesian and Ensemble Methods <sub>&nbsp;2 papers</sub>

- [A Survey on Uncertainty Quantification Methods for Deep Learning](https://doi.org/10.1145/3786319) `survey`<br><sub>Wenchong He et al. · ACM Computing Surveys 2026 · uncertainty: epistemic</sub>
- [Measuring the Unmeasurable: Markov Chain Reliability for LLM Agents](https://arxiv.org/abs/2604.24579)<br><sub>Phat T. Tran-Truong and Xuan-Bach Le · arXiv 2026</sub>

### Calibration-Evaluated Methods <sub>&nbsp;1 paper</sub>

- [A Survey on Uncertainty Quantification Methods for Deep Learning](https://doi.org/10.1145/3786319) `survey`<br><sub>Wenchong He et al. · ACM Computing Surveys 2026 · uncertainty: epistemic</sub>

### Systems, Analyses, Benchmarks, and Other Work <sub>&nbsp;5 papers</sub>

- [A Survey of Scientific Large Language Models: From Data Foundations to Agent Frontiers](https://arxiv.org/abs/2508.21148) `survey`<br><sub>Ming Hu et al. · arXiv 2025</sub>
- [The Emerged Security and Privacy of LLM Agent: A Survey with Case Studies](https://openalex.org/W4401201613) `survey`<br><sub>Feng He et al. · ACM Computing Surveys 2025 · uncertainty: tool/environment</sub>
- [Uncertainty-Aware, Risk-Adaptive Access Control for Agentic Systems using an LLM-Judged TBAC Model](https://arxiv.org/abs/2510.11414)<br><sub>Charles Fleming et al. · arXiv 2025 · uncertainty: aleatoric, epistemic, tool/environment</sub>
- [Can LLM Agents Be CFOs? Benchmarking Long-Horizon Resource Allocation in an Uncertain Enterprise Environment](https://arxiv.org/abs/2603.23638)<br><sub>Yi Han et al. · arXiv 2026 · uncertainty: tool/environment</sub>
- [Uncertainty Quantification in LLM Agents: Foundations, Emerging Challenges, and Opportunities](https://doi.org/10.18653/v1/2026.acl-long.738)<br><sub>Changdae Oh et al. · ACL 2026</sub>

<div align="right"><sub><a href="#contents">back to top ↑</a></sub></div>

---

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. New entries should be directly relevant to uncertainty in LLM agents and include a stable paper link.

The list is generated from [`data/papers.csv`](data/papers.csv). Edit the dataset and run `python scripts/build_readme.py`; do not hand-edit the generated paper sections, badges, or figures.

## Citation

If this repository helps your work, please cite the companion survey. The final publication metadata will be added when available; see [CITATION.cff](CITATION.cff).

## License

The repository is released under the [MIT License](LICENSE). Paper copyrights remain with their authors and publishers.
