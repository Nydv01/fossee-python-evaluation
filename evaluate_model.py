# FOSSEE Python Screening Task 3: Proof-of-Concept Script
# Project: AI-Powered Socratic Tutor for Python Competence Analysis
#
# This script loads a 7-billion parameter instruction-tuned Code Llama model
# to analyze student-written Python code. Its primary function is not to find
# bugs, but to identify conceptual misunderstandings and generate a guiding,
# Socratic question to help the student learn.

import torch
from transformers import pipeline
import textwrap

# --- Configuration ---
# The MODEL_ID points to the local folder where the model was downloaded.
# This prevents re-downloading and allows for offline use.
MODEL_ID = "./CodeLlama-7b-Instruct-hf"
STUDENT_CODE_FILE = "test_cases/inefficient_max_finder.py"

# --- The Meta-Prompt ---
# This is the core of the project's logic. A well-engineered prompt
# can guide a powerful but general model to perform a very specific,
# nuanced task. This prompt establishes a persona, sets strict constraints,
# and defines the desired output format.
META_PROMPT = """
You are "CodeTutor," an expert Python programming assistant designed to help students learn by guiding them, not by giving them answers.
Your primary goal is to foster deep understanding and critical thinking.

A student has submitted the following Python code for review.
Your task is to analyze it and provide feedback based on the following strict rules:

1.  **DO NOT provide the correct code or a direct solution.** This is forbidden.
2.  **DO NOT point out the exact line of the error.** Instead, refer to the underlying concept.
3.  **Analyze the code for correctness, efficiency, and conceptual understanding.** The code might work perfectly but be conceptually flawed or inefficient. This is a key learning opportunity.
4.  **Your output must be a single, Socratic question.** The question should be designed to make the student rethink their approach and discover the flaw on their own.
5.  **Frame the question to be encouraging and supportive.**

Here is the student's code:
---
{student_code}
---

Based on the rules, provide one Socratic question as feedback:
"""

def load_student_code(filepath: str) -> str:
    """Safely loads the student's code from a specified file."""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: The file {filepath} was not found.")
        return None

def main():
    """Main function to orchestrate the loading, analysis, and output."""
    print("--- FOSSEE Python Competence Analysis Model Evaluation ---")

    # Load the student's code from the test case file
    student_code = load_student_code(STUDENT_CODE_FILE)
    if not student_code:
        return

    print(f"Loaded student code from: {STUDENT_CODE_FILE}\n")
    print("--- Student Code ---")
    print(student_code)
    print("--------------------")

    # Initialize the Hugging Face pipeline for text generation.
    # This is a high-level abstraction that handles tokenization, model inference,
    # and decoding.
    print("\nInitializing model pipeline...")
    try:
        generator = pipeline(
            'text-generation',
            model=MODEL_ID,
            torch_dtype=torch.float16,  # Use float16 for memory efficiency on GPUs/MPS
            device_map='auto'          # Automatically uses GPU/MPS if available, else CPU
        )
    except Exception as e:
        print(f"Error initializing the model pipeline: {e}")
        print("Please ensure the model has been downloaded correctly to the specified folder.")
        return

    # Format the final prompt by injecting the student's code into our template
    prompt = META_PROMPT.format(student_code=student_code)

    print("Generating pedagogical feedback...")

    # Generate the output from the model.
    # We use specific parameters to control the output's quality and randomness.
    sequences = generator(
        prompt,
        do_sample=True,      # Enables creative, non-deterministic responses
        top_k=10,            # Considers only the top 10 most likely next words
        num_return_sequences=1,
        eos_token_id=generator.tokenizer.eos_token_id,
        max_new_tokens=100,  # Limits the length of the generated question
    )

    # Clean and display the result
    print("\n--- Model-Generated Socratic Question ---")
    # The model's output often includes the original prompt, so we must parse
    # the actual generated text.
    raw_output = sequences[0]['generated_text']
    # We find the end of our prompt template to isolate the model's unique response.
    try:
        answer_start = raw_output.rindex("Based on the rules, provide one Socratic question as feedback:")
        clean_answer = raw_output[answer_start:].split(":", 1)[-1].strip()
    except ValueError:
        # Fallback if the model doesn't repeat the prompt exactly
        clean_answer = raw_output

    # Use textwrap for a nicely formatted, readable output in the terminal
    wrapped_answer = textwrap.fill(clean_answer, width=80)
    print(wrapped_answer)
    print("------------------------------------------\n")


if __name__ == "__main__":
    main()