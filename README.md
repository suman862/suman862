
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
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github" alt="GitHub"/>
  </a>
  <a href="mailto:suman21khatri@gmail.com">
    <img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
  </a>
  <img src="https://img.shields.io/badge/Nepal-2563EB?style=for-the-badge" alt="Location: Nepal"/>
</p>

---



##  About Me

I'm an AI/ML Engineer and Applied AI Researcher pursuing an **MSc in Applied Artificial Intelligence (Master by Research)** at **Madan Bhandari University of Science and Technology, Nepal**.

My work combines computer vision research with practical AI engineering. I am particularly interested in continual learning, multimodal foundation models, and scalable model inference.

-  **Research:** Continual learning and computer vision
-  **Engineering:** Multimodal inference and model deployment
-  **Background:** Physics → Applied Artificial Intelligence
-  **Location:** Nepal

---

<!-- ===================================================== -->
<!--                    TECH STACK                         -->
<!-- ===================================================== -->

##  Technology Stack

<p align="center">
  <strong>Programming & Development</strong>
  <br/><br/>
  <img src="https://skillicons.dev/icons?i=python,bash,linux,git,github" alt="Python, Bash, Linux, Git and GitHub"/>
</p>

<p align="center">
  <strong>Deep Learning & Computer Vision</strong>
  <br/><br/>
  <img src="https://skillicons.dev/icons?i=pytorch" alt="PyTorch"/>
  <br/><br/>
  <img src="https://img.shields.io/badge/Torchvision-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="Torchvision"/>
  <img src="https://img.shields.io/badge/Detectron2-252525?style=flat-square" alt="Detectron2"/>
  <img src="https://img.shields.io/badge/Mask2Former-252525?style=flat-square" alt="Mask2Former"/>
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face"/>
</p>

<p align="center">
  <strong>AI Inference & Infrastructure</strong>
  <br/><br/>
  <img src="https://skillicons.dev/icons?i=fastapi,docker,kubernetes" alt="FastAPI, Docker and Kubernetes"/>
  <br/><br/>
  <img src="https://img.shields.io/badge/vLLM-FF6F00?style=flat-square" alt="vLLM"/>
  <img src="https://img.shields.io/badge/NVIDIA_Triton-76B900?style=flat-square" alt="NVIDIA Triton"/>
  <img src="https://img.shields.io/badge/REST_APIs-005571?style=flat-square" alt="REST APIs"/>
</p>

---

<!-- ===================================================== -->
<!--                 FEATURED ENGINEERING                  -->
<!-- ===================================================== -->

##  Featured Engineering Project

### FutureMachine AI Platform

<a href="https://github.com/suman862/FutureMachine-AI-Platform">
  <img src="https://img.shields.io/badge/Explore_Repository-181717?style=for-the-badge&logo=github" alt="Explore FutureMachine repository"/>
</a>

A multimodal AI inference platform integrating language, vision, and audio models through a unified application architecture.

**Current model and service components**

| Component | Technology |
|---|---|
| Inference gateway | FastAPI |
| Language inference | Qwen2.5-1.5B · vLLM |
| Vision inference | SmolVLM-500M |
| Image classification | ResNet50 · NVIDIA Triton |
| Audio transcription | Whisper Tiny · CPU INT8 |
| Containerization | Docker |
| Orchestration learning | Kubernetes |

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

    G --> M["Response"]
    H --> M
    J --> M
    L --> M
```

<sub>Architecture overview based on the project's current model and service components. Update the connections if the deployed request flow changes.</sub>

---

<!-- ===================================================== -->
<!--                  RESEARCH SHOWCASE                    -->
<!-- ===================================================== -->

## 🔬 Research

### Continual Panoptic Segmentation with Visual Memory Bank

<sub>MSc Thesis · MBUST · In Progress</sub>

**Research problem**

Continual segmentation models must learn new semantic classes while retaining previously acquired knowledge. This creates a stability–plasticity challenge and can lead to catastrophic forgetting.

**Research objective**

Investigate visual memory mechanisms for improving knowledge retention in incremental panoptic segmentation.

**Research directions**

- Continual and incremental learning
- Catastrophic forgetting
- Stability–plasticity trade-off
- Visual memory and feature retrieval
- Visual prompt tuning
- Panoptic segmentation

### Conceptual Research Workflow

```mermaid
flowchart TD
    A["Input Image"] --> B["Visual Feature Extraction"]
    B --> C["Visual Memory"]
    C --> D["Memory Retrieval"]
    D --> E["Segmentation Decoder"]
    E --> F["Panoptic Prediction"]

    G["Incremental Learning Stage"] --> C
```

<sub>Conceptual overview of the research direction, not a complete specification of the final method.</sub>

### Research Visualizations

<!--
Add your own genuine experiment images before enabling these links.

Suggested assets:
assets/panoptic-results.png
assets/visual-memory-architecture.png
-->

<!--
<p align="center">
  <img src="./assets/panoptic-results.png"
       width="100%"
       alt="Panoptic segmentation qualitative results"/>
</p>
-->

<!--
<p align="center">
  <img src="./assets/visual-memory-architecture.png"
       width="100%"
       alt="Visual memory research architecture"/>
</p>
-->

---



##  Research Interests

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
<!--                   GITHUB ACTIVITY                     -->
<!-- ===================================================== -->

##  GitHub Activity

<p align="center">
  <img src="./assets/github-stats.svg"
       width="100%"
       alt="GitHub profile statistics"/>
</p>

<p align="center">
  <img src="./assets/contributions.svg"
       width="100%"
       alt="GitHub contribution calendar"/>
</p>



##  Education

**MSc Applied Artificial Intelligence (Master by Research)**  
Madan Bhandari University of Science and Technology, Nepal  
2025 – Present · Expected 2027

**BSc Physics**  
Amrit Science Campus, Nepal

---



##  Connect

<p align="center">
  <a href="https://github.com/suman862">
    <img src="https://img.shields.io/badge/GitHub-suman862-181717?style=flat-square&logo=github" alt="GitHub"/>
  </a>
  <a href="mailto:suman21khatri@gmail.com">
    <img src="https://img.shields.io/badge/Email-suman21khatri%40gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"/>
  </a>
</p>

<p align="center">
  <strong>Building intelligent systems. Advancing applied AI research.</strong>
</p>
