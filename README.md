# Simple Python Compiler

A educational 6-phase compiler implementation written in Python. This project demonstrates the fundamental stages of translating a high-level imperative language into assembly-like code.

## 🚀 Overview

This compiler follows the classic compilation pipeline, transforming source code through multiple layers of abstraction:
1. **Lexical Analysis** -> Tokens
2. **Syntax Analysis** -> Abstract Syntax Tree (AST)
3. **Semantic Analysis** -> Type/Declaration Checking
4. **Intermediate Representation** -> 3-Address Code (TAC)
5. **Optimization** -> Optimized TAC
6. **Code Generation** -> Assembly Code

## 🛠 Supported Features

The compiler supports a simple imperative language with the following features:
- **Variables & Assignments**: `x = 10;`
- **Arithmetic Operations**: `+`, `-`, `*`, `/`
- **Control Flow**:
    - `if` statements with conditions (`==`, `<`, `>`)
    - `while` loops for iteration
- **Blocks**: Scoped blocks using `{ ... }`

## 📂 Project Structure

- `main.py`: The entry point that orchestrates the entire compilation process.
- `lexer.py`: Lexical Analyzer (Scanner) that converts source text into a stream of tokens.
- `parser.py`: Syntax Analyzer that builds the Abstract Syntax Tree (AST).
- `semantic.py`: Semantic Analyzer that ensures variables are used correctly.
- `ir_generator.py`: Intermediate Representation Generator (generates 3-Address Code).
- `optimizer.py`: A simple optimizer for the intermediate code.
- `codegen.py`: Final Code Generator that produces assembly-like instructions.
- `evaluator.py`: Utility for evaluating or interpreting code (if applicable).

## 🚦 Getting Started

### Prerequisites
- Python 3.x

### Running the Compiler
To run the full compilation pipeline on the example provided in `main.py`:

```bash
python main.py
```

## 📝 Example Source Code
The compiler currently processes code like this:
```javascript
x = 10;
y = 0;
while (x > 0) {
    y = y + x;
    x = x - 1;
}
if (y == 55) {
    z = 100;
}
```

## 📜 License
This project is for educational purposes.
