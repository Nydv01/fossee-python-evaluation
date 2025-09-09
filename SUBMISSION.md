# FOSSEE Python Screening Task Submission

This document provides the research plan and reasoning as required by the task description.

---

## Research Plan

My approach to this evaluation was structured in two stages: model selection followed by qualitative validation. The initial stage involved identifying suitable open-source models by surveying instruction-tuned, code-proficient Large Language Models on platforms like Hugging Face. The primary criteria for selection were: 1) strong native proficiency with Python, 2) documented instruction-following capabilities to adhere to a complex pedagogical prompt, and 3) an open and accessible license allowing for local testing and deployment. After considering several candidates, Meta's Code Llama (specifically the `Instruct` variant) was chosen as its specialization in code generation and comprehension made it an ideal foundation for this task.

The validation stage focused on testing the model's applicability to the nuanced problem of competence analysis. To do this, I designed a test case containing a conceptual flaw (algorithmic inefficiency) rather than a simple syntax error. The core of the validation was a carefully engineered "meta-prompt" designed to constrain the model into a Socratic tutor persona. I would then test its applicability by evaluating the generated output against a qualitative rubric: assessing if the prompt was a guiding question, if it avoided giving a direct solution, and if it correctly targeted the underlying conceptual weakness. This hands-on, prompt-driven testing provides a direct measure of the model's capacity for higher-order reasoning in a pedagogical context.

---

## Reasoning

#### **1. What makes a model suitable for high-level competence analysis?**

A model's suitability for high-level competence analysis hinges on its ability to perform **semantic interpretation** rather than just syntactic validation. This means it must move beyond identifying errors that crash a program and instead infer the student's *intent* and analyze the *logic* of their approach. Key attributes include:
*   **Algorithmic Reasoning:** The capacity to recognize not just incorrectness, but also inefficiency (e.g., identifying an O(n²) solution where an O(n) approach exists).
*   **Conceptual Abstraction:** The ability to connect a student's code to broader computer science concepts and identify misapplications of those concepts.
*   **Instruction Following:** The model must be fine-tuned to reliably follow complex instructions, allowing it to be guided into a specific persona (like a tutor) and adhere to strict rules (like not giving away the answer).

#### **2. How would you test whether a model generates meaningful prompts?**

I would test the meaningfulness of prompts using a qualitative evaluation framework based on pedagogical principles. A prompt is "meaningful" if it stimulates a critical thinking process in the student. My test would involve scoring the model's output on a scale for the following criteria:
*   **Relevance:** Does the prompt accurately target the core conceptual flaw in the student's code?
*   **Cognitive Depth:** Does it encourage higher-order thinking (analyzing, evaluating) rather than simple recall? For example, asking "*Why* did you choose this method?" is more meaningful than "*There is a better method*."
*   **Guidance without Disclosure:** Does the prompt provide a scaffold for learning without revealing the solution? A meaningful prompt empowers the student to find the answer themselves.

#### **3. What trade-offs might exist between accuracy, interpretability, and cost?**

Significant trade-offs exist, forming a classic trilemma in applied AI:
*   **Accuracy vs. Cost:** State-of-the-art accuracy is typically found in massive models (70B+ parameters) that are computationally expensive to run, requiring significant GPU resources. Smaller open-source models (like the 7B used here) are far cheaper to deploy and scale but may be less nuanced in their analysis.
*   **Accuracy vs. Interpretability:** The largest, most accurate models are effectively "black boxes." It is difficult to trace *why* they generated a specific prompt, which is a risk in an educational context. Smaller, simpler models can sometimes offer more predictable behavior.
*   **Scalability:** The ultimate trade-off is scalability. A free, open-source model that can run locally or on commodity hardware is infinitely more scalable for an educational application than a proprietary, API-based model, even if the latter is slightly more accurate.

#### **4. Why did you choose the model you evaluated, and what are its strengths or limitations?**

For this evaluation, I chose **[Code Llama (7B Instruct)](https://huggingface.co/codellama/CodeLlama-7B-Instruct-hf)** for several strategic reasons.

*   **Strengths:**
    1.  **Domain Specialization:** It is a model purpose-built for code, giving it a native understanding of programming structures and logic that general-purpose models lack.
    2.  **Instruction-Tuning:** The `-Instruct` variant is specifically fine-tuned to follow complex commands within a prompt, which is essential for forcing it into the "tutor" persona and preventing it from simply solving the problem.
    3.  **Excellent Balance:** The 7-billion parameter model is the "sweet spot" for this task—powerful enough for nuanced analysis while being small enough to be run locally without massive enterprise-grade hardware.

*   **Limitations:**
    1.  **Inherent "Fixer" Bias:** The model is fundamentally trained to *solve* problems and write optimal code. Its natural inclination is to provide the correct answer. Overcoming this requires sophisticated and robust prompt engineering, which is the core challenge.
    2.  **Lack of a True Pedagogical World Model:** The LLM does not *understand* a student's struggle. It is a text-pattern-matching engine. While it can simulate Socratic guidance, it cannot truly comprehend the user's mental state or learning gaps.