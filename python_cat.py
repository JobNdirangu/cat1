import streamlit as st
import io
import contextlib

# Page configuration
st.set_page_config(page_title="Python CAT Test", page_icon="🐍")

# Header
st.title("🐍 Python CAT Test")
st.write("Welcome! Answer the questions below by typing Python code and clicking Submit.")

# List of coding questions
questions = [
    {
        "question": "1️⃣ Create a variable called x = 10 and print it.",
        "expected_output": "10"
    },
    {
        "question": "2️⃣ Write a program that prints 'Even' if 4 is even, otherwise 'Odd'.",
        "expected_output": "Even"
    },
    {
        "question": "3️⃣ Write a loop that prints numbers from 1 to 3 each on a new line.",
        "expected_output": "1\n2\n3"
    },
    {
        "question": "4️⃣ Write a function called greet() that prints 'Hello, Python!' and call it.",
        "expected_output": "Hello, Python!"
    }
]

# Keep track of score
if "score" not in st.session_state:
    st.session_state.score = 0

# Display each question
for i, q in enumerate(questions):
    st.subheader(q["question"])
    user_code = st.text_area(f"Your Code for Question {i+1}", height=150, key=f"q{i}")

    if st.button(f"Submit Answer {i+1}", key=f"btn{i}"):
        output = io.StringIO()
        try:
            with contextlib.redirect_stdout(output):
                exec(user_code)
            result = output.getvalue().strip()
            if result == q["expected_output"]:
                st.success("✅ Correct!")
                st.session_state.score += 1
            else:
                st.error(f"❌ Incorrect. Expected:\n{q['expected_output']}\nGot:\n{result}")
        except Exception as e:
            st.error(f"⚠️ Error: {e}")

# Show total score at the end
st.write("---")
st.write(f"**Your Total Score:** {st.session_state.score}/{len(questions)}")
