import streamlit as st

st.set_page_config(page_title="Stack Frame Visualizer", layout="wide")

st.title("📚 Stack Frame Visualizer: Types of Recursion")
st.markdown(
    """
    **PRACTICE** — In this assignment, you will build a Stack Frame Visualizer using Python. 
    Run five recursion patterns and observe how function calls move down, return back, or branch into multiple calls. 
    Compare **linear recursion**, **tail recursion**, **head recursion**, **increasing-decreasing recursion**, 
    and **tree recursion** through simple printed outputs and call stack states.
    """
)

# Sidebar controls
st.sidebar.header("Configuration")
recursion_type = st.sidebar.selectbox(
    "Select Recursion Pattern",
    [
        "1. Linear Recursion (Factorial)",
        "2. Tail Recursion (Countdown)",
        "3. Head Recursion (Countup)",
        "4. Increasing-Decreasing Recursion",
        "5. Tree Recursion (Fibonacci)",
    ],
)

max_n = 5 if "Tree" in recursion_type else 8
n_val = st.sidebar.slider("Input Value (n)", min_value=1, max_value=max_n, value=3)

# Execution trace recorder
events = []  # List of dicts: {'stack': list, 'output': list, 'action': str}
call_stack = []
printed_output = []


def record_step(action_desc):
    events.append(
        {
            "stack": list(call_stack),
            "output": list(printed_output),
            "action": action_desc,
        }
    )


# 1. Linear Recursion
def linear_rec(n):
    call_stack.append(f"linear({n})")
    record_step(f"PUSH linear({n})")
    if n == 0:
        printed_output.append("Base case reached (n=0) -> returning 1")
        record_step("Base case hit")
        call_stack.pop()
        record_step(f"POP linear({n}) -> returns 1")
        return 1
    res = n * linear_rec(n - 1)
    printed_output.append(f"linear({n}) computed {n} * {res // n} = {res}")
    record_step(f"Work after recursive call in linear({n})")
    call_stack.pop()
    record_step(f"POP linear({n}) -> returns {res}")
    return res


# 2. Tail Recursion
def tail_rec(n):
    call_stack.append(f"tail({n})")
    record_step(f"PUSH tail({n})")
    if n == 0:
        printed_output.append("Base case reached (n=0)")
        record_step("Base case hit")
        call_stack.pop()
        record_step(f"POP tail({n})")
        return
    printed_output.append(f"Printing before call: {n}")
    record_step(f"Work before recursive call in tail({n})")
    tail_rec(n - 1)
    call_stack.pop()
    record_step(f"POP tail({n}) (no work left)")


# 3. Head Recursion
def head_rec(n):
    call_stack.append(f"head({n})")
    record_step(f"PUSH head({n})")
    if n == 0:
        printed_output.append("Base case reached (n=0)")
        record_step("Base case hit")
        call_stack.pop()
        record_step(f"POP head({n})")
        return
    head_rec(n - 1)
    printed_output.append(f"Printing after call: {n}")
    record_step(f"Work after recursive call in head({n})")
    call_stack.pop()
    record_step(f"POP head({n})")


# 4. Increasing-Decreasing Recursion
def inc_dec_rec(n):
    call_stack.append(f"inc_dec({n})")
    record_step(f"PUSH inc_dec({n})")
    if n == 0:
        printed_output.append("--- Base Case (0) ---")
        record_step("Base case hit")
        call_stack.pop()
        record_step(f"POP inc_dec({n})")
        return
    printed_output.append(f"Going down (Decreasing): {n}")
    record_step(f"Pre-call print in inc_dec({n})")
    inc_dec_rec(n - 1)
    printed_output.append(f"Coming back (Increasing): {n}")
    record_step(f"Post-call print in inc_dec({n})")
    call_stack.pop()
    record_step(f"POP inc_dec({n})")


# 5. Tree Recursion
def tree_rec(n):
    call_stack.append(f"fib({n})")
    record_step(f"PUSH fib({n})")
    if n <= 1:
        printed_output.append(f"fib({n}) base case -> returns {n}")
        record_step(f"Base case hit for fib({n})")
        call_stack.pop()
        record_step(f"POP fib({n}) -> returns {n}")
        return n
    left = tree_rec(n - 1)
    right = tree_rec(n - 2)
    total = left + right
    printed_output.append(f"fib({n}) = fib({n-1})[{left}] + fib({n-2})[{right}] = {total}")
    record_step(f"Combined branches in fib({n})")
    call_stack.pop()
    record_step(f"POP fib({n}) -> returns {total}")
    return total


# Execute selected function
if "Linear" in recursion_type:
    linear_rec(n_val)
    code_snippet = """def linear_rec(n):
    if n == 0:
        return 1
    res = n * linear_rec(n - 1)
    print(f"Computed: {res}")
    return res"""
elif "Tail" in recursion_type:
    tail_rec(n_val)
    code_snippet = """def tail_rec(n):
    if n == 0:
        return
    print(n)          # Action BEFORE recursive call
    tail_rec(n - 1)   # Last operation in function"""
elif "Head" in recursion_type:
    head_rec(n_val)
    code_snippet = """def head_rec(n):
    if n == 0:
        return
    head_rec(n - 1)   # First operation in function
    print(n)          # Action AFTER recursive call"""
elif "Increasing-Decreasing" in recursion_type:
    inc_dec_rec(n_val)
    code_snippet = """def inc_dec_rec(n):
    if n == 0:
        return
    print(f"Down: {n}")
    inc_dec_rec(n - 1)
    print(f"Up: {n}")"""
else:
    tree_rec(n_val)
    code_snippet = """def tree_rec(n):
    if n <= 1:
        return n
    return tree_rec(n - 1) + tree_rec(n - 2)"""

# Step controller
step = st.slider(
    "Step through execution", min_value=0, max_value=len(events) - 1, value=len(events) - 1
)
current_event = events[step]

st.info(f"**Step {step + 1} of {len(events)}:** {current_event['action']}")

# Layout columns
col1, col2, col3 = st.columns([1.2, 1, 1.2])

with col1:
    st.subheader("🐍 Python Code")
    st.code(code_snippet, language="python")

with col2:
    st.subheader("🥞 Active Call Stack")
    if current_event["stack"]:
        for frame in reversed(current_event["stack"]):
            st.error(f"📦 {frame}")
    else:
        st.success("Stack is empty (Execution complete)")

with col3:
    st.subheader("🖨️ Printed Output")
    if current_event["output"]:
        st.code("\n".join(current_event["output"]), language="text")
    else:
        st.caption("No output printed yet.")
