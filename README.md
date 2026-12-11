
<!-- ===================================================== -->
<!--                    PROFILE HEADER                     -->
<!-- ===================================================== -->

<h1 align="center">Suman Khatri</h1>

<h3 align="center">
  AI/ML Engineer · Computer Vision Researcher
</h3>

<p align="center">
  <strong>Continual Learning · Multimodal AI · AI Systems Engineering</strong>
</p>

<p align="center">
  <a href="https://github.com/suman862">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/>
  </a>
  <a href="mailto:suman21khatri@gmail.com">
    <img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
  </a>
  <img src="https://img.shields.io/badge/Nepal-2563EB?style=for-the-badge" alt="Location: Nepal"/>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=suman862&label=PROFILE%20VIEWS&color=0e75b6&style=for-the-badge" alt="Profile Views"/>
</p>

---

<!-- ===================================================== -->
<!--                      ABOUT ME                         -->
<!-- ===================================================== -->

## About Me

I'm an AI/ML Engineer and Applied AI Researcher pursuing an **MSc in Applied Artificial Intelligence (Master by Research)** at **Madan Bhandari University of Science and Technology (MBUST), Nepal**.

My work combines computer vision research with practical AI engineering. I am particularly interested in building intelligent systems, investigating continual learning, and developing efficient multimodal inference architectures.

- **Research:** Continual learning, computer vision, and visual memory.
- **Engineering:** Multimodal inference, model serving, and AI infrastructure.
- **Academic background:** Physics → Applied Artificial Intelligence.
- **Current focus:** Continual panoptic segmentation and multimodal AI systems.
- **Location:** Nepal.

---

<!-- ===================================================== -->
<!--                  TECHNOLOGY STACK                     -->
<!-- ===================================================== -->

## Technology Stack

### Programming & Development

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,bash,linux,git,github" alt="Python, Bash, Linux, Git and GitHub"/>
</p>

### Deep Learning & Computer Vision

<p align="center">
  <img src="https://skillicons.dev/icons?i=pytorch" alt="PyTorch"/>
  <br/><br/>
  <img src="https://img.shields.io/badge/Torchvision-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="Torchvision"/>
  <img src="https://img.shields.io/badge/Detectron2-252525?style=flat-square" alt="Detectron2"/>
  <img src="https://img.shields.io/badge/Mask2Former-252525?style=flat-square" alt="Mask2Former"/>
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face"/>
</p>

### AI Inference & Infrastructure

<p align="center">
  <img src="https://skillicons.dev/icons?i=fastapi,docker,kubernetes" alt="FastAPI, Docker and Kubernetes"/>
  <br/><br/>
  <img src="https://img.shields.io/badge/vLLM-FF6F00?style=flat-square" alt="vLLM"/>
  <img src="https://img.shields.io/badge/NVIDIA_Triton-76B900?style=flat-square" alt="NVIDIA Triton"/>
  <img src="https://img.shields.io/badge/REST_APIs-005571?style=flat-square" alt="REST APIs"/>
</p>

---

<!-- ===================================================== -->
<!--              FEATURED ENGINEERING PROJECT             -->
<!-- ===================================================== -->

## Featured Engineering Project

### FutureMachine AI Platform

<a href="https://github.com/suman862/FutureMachine-AI-Platform">
  <img src="https://img.shields.io/badge/Explore_Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="Explore FutureMachine Repository"/>
</a>

A multimodal AI inference platform integrating language, vision, and audio models through a unified application architecture.

**System components**

| Component | Technology |
|:---|:---|
| Inference gateway | FastAPI |
| Language inference | Qwen2.5-1.5B |
| Language model serving | vLLM |
| Vision-language inference | SmolVLM-500M |
| Image classification | ResNet50 |
| Model serving | NVIDIA Triton |
| Audio transcription | Whisper Tiny |
| Audio optimization | CPU INT8 |
| Containerization | Docker |
| Orchestration | Kubernetes manifests and learning |

### System Architecture

```mermaid
flowchart TD
    A["User / Client"] --> B["FastAPI Gateway"]

    B --> C["Language Service"]
    B --> D["Vision Service"]
    B --> E["Audio Service"]

    C --> F["Qwen2.5-1.5B"]
    F --> G["vLLM"]

    D --> H["SmolVLM-500M"]
    D --> I["ResNet50"]
    I --> J["NVIDIA Triton"]

    E --> K["Whisper Tiny"]
    K --> L["CPU INT8"]

    G --> M["Inference Response"]
    H --> M
    J --> M
    L --> M
```

<sub>Architecture overview of the platform's model and service components.</sub>

---

<!-- ===================================================== -->
<!--                    RESEARCH                           -->
<!-- ===================================================== -->

## Research

### Continual Panoptic Segmentation with Visual Memory Bank

<sub>MSc Thesis · MBUST · Ongoing Research</sub>

**Research problem**

Continual segmentation models must learn new semantic classes while retaining previously acquired knowledge. Learning new classes can degrade performance on previously learned classes, creating a stability–plasticity challenge known as catastrophic forgetting.

**Research objective**

Investigate visual memory mechanisms for improving knowledge retention in incremental panoptic segmentation.

**Research topics**

- Continual and incremental learning
- Catastrophic forgetting
- Stability–plasticity trade-off
- Visual memory and feature retrieval
- Visual prompt tuning
- Panoptic segmentation
- Dense prediction

### Research Implementation

Current research explores visual memory mechanisms and prompt-based approaches within a continual panoptic segmentation framework.

**Conceptual research workflow**

```mermaid
flowchart TD
    A["Input Image"] --> B["Visual Feature Extraction"]
    B --> C["Visual Memory"]
    C --> D["Memory Retrieval"]
    D --> E["Segmentation Decoder"]
    E --> F["Panoptic Prediction"]

    G["Incremental Learning Stage"] --> C
```

<sub>Conceptual illustration of the research direction, not a complete specification of the final implementation.</sub>

### Research Repository

<a href="https://github.com/suman862/eclipse">
  <img src="https://img.shields.io/badge/ECLIPSE_Research_Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="ECLIPSE Research Repository"/>
</a>

### Research Visualizations

Add genuine experiment images when available:

- `assets/panoptic-results.png` — input, ground truth, and predicted segmentation.
- `assets/visual-memory-architecture.png` — actual visual memory architecture.

<!--
Enable this section after adding the actual image files.

<p align="center">
  <img src="./assets/panoptic-results.png"
       width="100%"
       alt="Panoptic segmentation qualitative results"/>
</p>

<p align="center">
  <img src="./assets/visual-memory-architecture.png"
       width="100%"
       alt="Visual memory architecture"/>
</p>
-->

---

<!-- ===================================================== -->
<!--                  RESEARCH INTERESTS                   -->
<!-- ===================================================== -->

## Research Interests

<p align="center">
  <img src="https://img.shields.io/badge/Computer_Vision-2563EB?style=flat-square" alt="Computer Vision"/>
  <img src="https://img.shields.io/badge/Continual_Learning-7C3AED?style=flat-square" alt="Continual Learning"/>
  <img src="https://img.shields.io/badge/Multimodal_AI-0891B2?style=flat-square" alt="Multimodal AI"/>
  <img src="https://img.shields.io/badge/Vision--Language_Models-DB2777?style=flat-square" alt="Vision-Language Models"/>
  <img src="https://img.shields.io/badge/Diffusion_Models-059669?style=flat-square" alt="Diffusion Models"/>
  <img src="https://img.shields.io/badge/Flow_Matching-D97706?style=flat-square" alt="Flow Matching"/>
  <img src="https://img.shields.io/badge/World_Models-475569?style=flat-square" alt="World Models"/>
</p>

---

<!-- ===================================================== -->
<!--                  GITHUB STATISTICS                    -->
<!-- ===================================================== -->

## GitHub Statistics

<p align="center">
  <img
    src="https://github-readme-stats.vercel.app/api?username=suman862&show_icons=true&include_all_commits=true&rank_icon=github&theme=transparent"
    height="180"
    alt="GitHub statistics including commits, pull requests and contributions"
  />
  <img
    src="https://github-readme-stats.vercel.app/api/top-langs/?username=suman862&layout=compact&theme=transparent"
    height="180"
    alt="Most used programming languages"
  />
</p>

### Contribution Activity

<p align="center">
  <img
    src="https://github-readme-activity-graph.vercel.app/graph?username=suman862&theme=github-compact&hide_border=true"
    width="100%"
    alt="GitHub contribution activity graph"
  />
</p>

### Contribution Streak

<p align="center">
  <img
    src="https://streak-stats.demolab.com?user=suman862&theme=transparent&hide_border=true"
    width="80%"
    alt="GitHub contribution streak"
  />
</p>

---

<!-- ===================================================== -->
<!--                     EDUCATION                         -->
<!-- ===================================================== -->

## Education

### MSc Applied Artificial Intelligence (Master by Research)

**Madan Bhandari University of Science and Technology (MBUST), Nepal**

2025 – Present · Expected 2027

- Coursework completed.
- Master's thesis in progress.
- Research focus: Continual Panoptic Segmentation with Visual Memory Bank.

### BSc Physics

**Amrit Science Campus, Nepal**

---

<!-- ===================================================== -->
<!--                       CONNECT                         -->
<!-- ===================================================== -->

## Connect

<p align="center">
  <a href="https://github.com/suman862">
    <img src="https://img.shields.io/badge/GitHub-suman862-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/>
  </a>
  <a href="mailto:suman21khatri@gmail.com">
    <img src="https://img.shields.io/badge/Email-suman21khatri%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
  </a>
</p>

<p align="center">
  <strong>Building intelligent systems. Advancing applied AI research.</strong>
</p>
