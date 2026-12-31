# Stack Frame Visualizer: Types of Recursion

**PRACTICE** — In this assignment, you will build a Stack Frame Visualizer using Python and Streamlit. Run five recursion patterns and observe how function calls move down, return back, or branch into multiple calls.

## Learning Objectives
Compare the call stack behavior and printed outputs of:
1. **Linear Recursion** (Factorial)
2. **Tail Recursion** (Countdown)
3. **Head Recursion** (Countup)
4. **Increasing-Decreasing Recursion** (Symmetric countdown/countup)
5. **Tree Recursion** (Fibonacci)

## Setup & Installation

1. **Clone or download this folder.**
2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## Practice Tasks
- Run each recursion type with `n = 4` and step through the execution slider.
- Observe the difference between when `print()` runs in **Tail** vs. **Head** recursion.
- Notice how **Tree Recursion** pushes and pops multiple branches on the stack for the same input value.
