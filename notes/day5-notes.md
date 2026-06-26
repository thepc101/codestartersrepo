# 📓 Lecture Notes: Day 5 - Local Models, Quantization & Open Source

## 1. The Open-Source AI Revolution
While proprietary APIs (OpenAI, Gemini) dominate commercial applications, the openweights/open-source AI ecosystem has experienced explosive growth. Anyone can download these models, examine their neural weights, train them, and run them locally for free.

### Key Benefits:
*   **Privacy:** No data leaves your machine. Perfect for handling medical, financial, or personal records.
*   **No Cost:** Zero cost per token. Great for high-volume research loops.
*   **Customization:** Can be fine-tuned to master specific tasks or write custom corporate code styles.

---

## 2. Model Size and Hardware Requirements
Model parameter sizes are measured in billions (denoted as "B"). For example, **Llama 3 8B** has 8 billion parameters, while **Mistral 7B** has 7 billion parameters.

To load a model, your computer needs enough RAM (or GPU VRAM) to fit all parameters into memory:
*   **7B / 8B Models:** Require ~8GB to 16GB of VRAM/RAM. Accessible on modern consumer laptops (M-series Macs, Windows with NVIDIA cards).
*   **70B Models:** Require ~48GB to 64GB of VRAM/RAM. Requires professional workstation GPUs or hosted API platforms.

---

## 3. Quantization: Shrinking the Models

Normally, model weights are saved as 16-bit floating point numbers (FP16). An 8B parameter model in FP16 takes up:
$$\text{Size} = 8,000,000,000 \times 2 \text{ bytes} \approx 16 \text{ GB}$$

**Quantization** is a technique that reduces the precision of weights (e.g. converting 16-bit floats to 4-bit or 8-bit integers). 
*   **4-bit Quantization (INT4):** Shrinks the model size by 75%. An 8B model now fits in under 5GB of memory.
*   **Trade-off:** The model experiences a tiny loss in logical accuracy, but can now run on standard laptops at high inference speeds (tokens per second).

---

## 4. Running Open Source APIs: Featherless & Ollama

*   **Ollama:** A CLI tool that packages open-source models, downloads them, and runs them locally on your machine. It sets up a local HTTP API server at `http://localhost:11434` matching OpenAI's API schema.
*   **Featherless AI:** A cloud hosting platform that runs hundreds of open-source models (including fine-tunes like Nous Hermes 3) on high-performance GPUs. Instead of downloading files, you query their cloud endpoints using standard OpenAI API wrappers.
