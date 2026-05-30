# Automatic Code Refactoring using AI

This repository contains our final-year capstone project: an AI-driven optimization engine designed to automatically analyze, refactor, and test source code based on specific performance goals. 

Inspired by the methodology of the **"LLM Compiler"** research paper, this tool targets code optimization from a developer-centric perspective, allowing users to choose exactly how they want their code improved.

---

## 🚀 Key Features

Our solution allows users to input a piece of source code and select a primary optimization target:

* **Time Complexity:** Refactors inefficient logic, loops, and algorithms to speed up execution time.
* **Space Complexity:** Optimizes data structures and memory management to reduce the overall memory footprint.
* **Readability:** Cleans up messy syntax, improves naming conventions, and structures code according to industry best practices without altering functionality.

---

## 🛠️ How It Works

1.  **Code Analysis:** The system parses the input code and identifies specific blocks or segments that can be optimized.
2.  **Suggestion & Refactoring:** Based on the user's chosen goal (Time, Space, or Readability), the engine generates refactored code alternatives.
3.  **Automated Testing:** The engine runs a verification loop on the refactored segments to ensure that the code remains stable and the original logic is not broken.

---

## 💻 Tech Stack

* **Language:** Python
* **Core Concepts:** Large Language Models (LLMs), Prompt Engineering, Code Parsing, and Abstract Syntax Trees (AST).

---

## 👥 Team Members

This project was built as a collaborative effort by a team of three members. 
* [**Md Atif Meraj**](https://github.com/atifmeraj7931-ops)
* [**Jayadhar Ummadisingu**](https://github.com/U-Jayadhar)
* [**PVSS Aryeshu**](https://github.com/Aryesh2004)
