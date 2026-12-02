import streamlit as st
import random
import time

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Learnify AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- STYLE ----------------
st.markdown("""
<style>
header, footer {visibility: hidden;}
.block-container {padding-top: 1rem;}
h1,h2,h3,p,label {color:white;}
.stButton>button {
    background:#00c6ff;
    color:black;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- BACKGROUND ----------------
def set_bg(url):
    st.markdown(f"""
    <style>
    .stApp {{
        background: url("{url}") no-repeat center center fixed;
        background-size: cover;
    }}
    .stApp::before {{
        content:"";
        position:fixed;
        inset:0;
        background:rgba(0,0,0,0.7);
        z-index:-1;
    }}
    </style>
    """, unsafe_allow_html=True)

# ---------------- SESSION ----------------
def init():
    defaults = {
        "app_started": False,
        "page": "welcome",
        "role": None,
        "quiz_score": 0,
        "notes": [],
        "assignments": [],
        "weekly_scores": [],
        "chat": [],
        "students": [],
        "attendance": {},
        "marks": {},
        "quiz_status": {},
        "assignment_status": {}
    }
    for k,v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
init()

# ---------------- SPLASH ----------------
if not st.session_state.app_started:
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(270deg,#ff6ec4,#7873f5,#42e695,#ff6ec4);
        background-size: 800% 800%;
        animation: gradientMove 8s ease infinite;
    }
    @keyframes gradientMove {
        0% {background-position:0% 50%;}
        50% {background-position:100% 50%;}
        100% {background-position:0% 50%;}
    }
    .center {
        text-align:center;
        margin-top:200px;
        color:white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='center'>
        <h1>🚀 Learnify AI</h1>
        <p>Smart Learning Starts Here...</p>
    </div>
    """, unsafe_allow_html=True)

    time.sleep(2)
    st.session_state.app_started = True
    st.session_state.page = "role"
    st.rerun()

# ---------------- ROLE ----------------
elif st.session_state.page == "role":
    set_bg("https://images.unsplash.com/photo-1498050108023-c5249f4df085")

    st.markdown("<h1 style='text-align:center'>👤 Who are you?</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("👩‍🎓 Student"):
            st.session_state.role = "student"
            st.session_state.page = "login_student"
            st.rerun()

    with col2:
        if st.button("👩‍🏫 Teacher"):
            st.session_state.role = "teacher"
            st.session_state.page = "login_teacher"
            st.rerun()

# ---------------- LOGIN STUDENT ----------------
elif st.session_state.page == "login_student":
    set_bg("https://images.unsplash.com/photo-1516321318423-f06f85e504b3")

    st.markdown("<h1 style='text-align:center'>🎓 Student Login</h1>", unsafe_allow_html=True)

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user and pwd:
            st.session_state.page = "dashboard"
            st.success(f"Welcome {user} 🎉")
            st.rerun()
        else:
            st.error("Enter details")

# ---------------- LOGIN TEACHER ----------------
elif st.session_state.page == "login_teacher":
    set_bg("https://images.unsplash.com/photo-1497633762265-9d179a990aa6")

    st.markdown("<h1 style='text-align:center'>👩‍🏫 Teacher Login</h1>", unsafe_allow_html=True)

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user and pwd:
            st.session_state.page = "dashboard"
            st.success(f"Welcome {user} 🎓")
            st.rerun()
        else:
            st.error("Enter details")
            # ---------------- DASHBOARD ----------------
elif st.session_state.page == "dashboard":
    if st.button("📂 Show Menu"):
        st.sidebar.markdown("### 👈 Use this sidebar")
    if st.button("🚪 Logout"):
        st.session_state.page = "role"
        st.session_state.role = None
        st.rerun()

    # safety check
    if st.session_state.role is None:
        st.error("Please login first")
        st.session_state.page = "role"
        st.rerun()

    # -------- STUDENT --------
    if st.session_state.role == "student":
        set_bg("https://images.unsplash.com/photo-1501504905252-473c47e087f8")
        st.sidebar.title("👩‍🎓 Student Panel")
        st.sidebar.markdown("### 🔓 Sidebar Active")

        menu = st.sidebar.radio(
            "Menu",
            ["🤖 AI Tutor","📝 Notes","🎯 Quiz","📤 Submit","📅 Weekly Test","🚪 Logout"]
        )

        st.title("👩‍🎓 Student Dashboard")

        # AI Tutor
        if menu == "🤖 AI Tutor":
            st.subheader("🤖 AI Tutor")
            user_input = st.text_input("Ask something")

            if st.button("Send"):
                if user_input:
                    st.session_state.chat.append({"role":"user","content":user_input})

                    reply = f"""
📘 Answer for: {user_input}

1. Definition:
This is a demo definition.

2. Explanation:
This is a sample explanation to show AI behavior.

3. Example:
Example related to "{user_input}"

4. Summary:
This is a dummy AI response for project demo.
"""
                    st.session_state.chat.append({"role":"assistant","content":reply})

            for msg in st.session_state.chat:
                if msg["role"] == "user":
                    st.markdown(f"🧑 {msg['content']}")
                else:
                    st.markdown(f"🤖 {msg['content']}")

        # NOTES
        elif menu == "📝 Notes":
            t = st.text_input("Enter topic")

            if st.button("Generate Notes"):
                if t:
                    notes = f"📘 Notes on {t}\n\n- Point 1\n- Point 2\n- Example included"
                    st.write(notes)
                    st.session_state.notes.append(notes)

        # QUIZ
        elif menu == "🎯 Quiz":

            st.subheader("🎯 Quiz Test")

            subject = st.selectbox("Choose Subject", ["Maths","Science","Social","English","Japanese"])

            # Question bank
            question_bank = {
                "Maths": [
                    {"q":"Roots of x² - 7x + 10 = 0","o":["2,5","3,4"],"a":"2,5"},
                    {"q":"tan 45° = ?","o":["1","0"],"a":"1"},
                    {"q":"Distance (1,2),(4,6)?","o":["5","6"],"a":"5"},
                    {"q":"Slope (2,3),(6,7)?","o":["1","2"],"a":"1"},
                    {"q":"Area radius 14?","o":["616","308"],"a":"616"}
                ],

                "Science": [
                    {"q":"Unit of resistance?","o":["Ohm","Volt"],"a":"Ohm"},
                    {"q":"pH of acid?","o":["<7",">7"],"a":"<7"},
                    {"q":"Formula of ethane?","o":["C2H6","CH4"],"a":"C2H6"},
                    {"q":"Lens for hypermetropia?","o":["Convex","Concave"],"a":"Convex"},
                    {"q":"Speed of light?","o":["3×10^8 m/s","3×10^6 m/s"],"a":"3×10^8 m/s"}
                ],

                "Social": [
                    {"q":"Father of Constitution?","o":["B.R. Ambedkar","Gandhi"],"a":"B.R. Ambedkar"},
                    {"q":"Republic year?","o":["1950","1947"],"a":"1950"},
                    {"q":"Quit India?","o":["1942","1930"],"a":"1942"},
                    {"q":"Industry sector?","o":["Secondary","Primary"],"a":"Secondary"},
                    {"q":"Currency issued by?","o":["RBI","Govt"],"a":"RBI"}
                ],

                "English": [
                    {"q":"She is reading = ?","o":["Present Continuous","Past"],"a":"Present Continuous"},
                    {"q":"Synonym happy","o":["Joyful","Sad"],"a":"Joyful"},
                    {"q":"Antonym strong","o":["Weak","Powerful"],"a":"Weak"},
                    {"q":"Passive of Ram eats mango","o":["Mango is eaten by Ram","Wrong"],"a":"Mango is eaten by Ram"},
                    {"q":"Brave as lion","o":["Simile","Metaphor"],"a":"Simile"}
                ],

                "Japanese": [
                    {"q":"Konnichiwa","o":["Hello","Bye"],"a":"Hello"},
                    {"q":"Arigatou","o":["Thank you","Sorry"],"a":"Thank you"},
                    {"q":"Sensei","o":["Teacher","Friend"],"a":"Teacher"},
                    {"q":"Watashi wa","o":["I am","You are"],"a":"I am"},
                    {"q":"Oyasumi","o":["Good night","Morning"],"a":"Good night"}
                ]
            }

            # Initialize quiz state
            if "quiz_started" not in st.session_state:
                st.session_state.quiz_started = False
                st.session_state.answers = {}
                st.session_state.current_set = []

            if st.button("Start Test"):
                st.session_state.quiz_started = True
                st.session_state.answers = {}   # reset answers
                st.session_state.current_set = question_bank[subject]

            # Quiz running
            if st.session_state.quiz_started:
                st.write(f"📘 Subject: {subject}")

                for i, q in enumerate(st.session_state.current_set):
                    ans = st.radio(
                        q["q"],
                        q["o"],
                        key=f"{subject}_{i}",   # unique key per subject
                        index=None              # 🔥 NO pre-selected option
                    )

                    # store answer (not append)
                    if ans is not None:
                        st.session_state.answers[i] = ans
                if st.button("Submit Test"):
                    score = 0

                    for i, q in enumerate(st.session_state.current_set):
                        if i in st.session_state.answers:
                            if st.session_state.answers[i] == q["a"]:
                                score += 1

                    st.success(f"🎉 Your Score: {score} / 5")

                    if score == 5:
                        st.balloons()

                    st.session_state.quiz_status["student"] = "Completed"
                    st.session_state.quiz_started = False
        # SUBMIT
        elif menu == "📤 Submit":

            st.subheader("📚 Monthly Assignment Submission")

            # Inputs
            student_name = st.text_input("👤 Student Name")
            title = st.text_input("📌 Assignment Title")
            desc = st.text_area("📝 Description")
            file = st.file_uploader("📎 Upload File", type=["pdf","docx","txt"])

            # Initialize submission lock
            if "submitted" not in st.session_state:
                st.session_state.submitted = False

            if not st.session_state.submitted:
                if st.button("Submit Work"):

                    if student_name and title and desc and file:

                        submission = {
                            "name": student_name,
                            "title": title,
                            "desc": desc,
                            "file_name": file.name,
                            "time": time.strftime("%d-%m-%Y %H:%M"),
                            "marks": None
                        }

                        st.session_state.assignments.append(submission)
                        st.session_state.assignment_status["student"] = "Completed"
                        st.session_state.submitted = True

                        st.success("🎉 Assignment Submitted Successfully!")

                    else:
                        st.error("⚠️ Fill all fields & upload file")

            else:
                st.info("✅ You have already submitted this assignment")

        # WEEKLY
        elif menu == "📅 Weekly Test":

            st.subheader("📅 Weekly Test")

            # Weekly question set
            weekly_qs = [
                {"q":"Solve: x² - 5x + 6 = 0","o":["2,3","1,6"],"a":"2,3"},
                {"q":"Unit of current?","o":["Ampere","Volt"],"a":"Ampere"},
                {"q":"India became republic in?","o":["1950","1947"],"a":"1950"},
                {"q":"Synonym of 'fast'?","o":["Quick","Slow"],"a":"Quick"},
                {"q":"'Arigatou' means?","o":["Thank you","Hello"],"a":"Thank you"}
            ]

            # Initialize
            if "weekly_started" not in st.session_state:
                st.session_state.weekly_started = False
                st.session_state.weekly_answers = {}
                st.session_state.weekly_submitted = False

            # Start test
            if not st.session_state.weekly_started:
                if st.button("Start Weekly Test"):
                    st.session_state.weekly_started = True
                    st.session_state.weekly_answers = {}
                    st.session_state.weekly_submitted = False

            # Show questions
            if st.session_state.weekly_started and not st.session_state.weekly_submitted:

                for i, q in enumerate(weekly_qs):
                    ans = st.radio(
                        q["q"],
                        q["o"],
                        key=f"weekly_{i}",
                        index=None   # no pre-selection
                    )

                    if ans is not None:
                        st.session_state.weekly_answers[i] = ans

                if st.button("Submit Weekly Test"):

                    score = 0
                    for i, q in enumerate(weekly_qs):
                        if i in st.session_state.weekly_answers:
                            if st.session_state.weekly_answers[i] == q["a"]:
                                score += 1

                    st.success(f"🎉 Weekly Score: {score} / 5")

                    # Save score
                    st.session_state.weekly_scores.append(score)

                    st.session_state.weekly_submitted = True
                    st.session_state.weekly_started = False

            # Show history
            if len(st.session_state.weekly_scores) > 0:
                st.subheader("📊 Weekly Performance")
                st.write(st.session_state.weekly_scores)

    # -------- TEACHER --------
    elif st.session_state.role == "teacher":
        set_bg("https://images.unsplash.com/photo-1497633762265-9d179a990aa6")
        st.sidebar.title("👩‍🏫 Teacher Panel")
        st.sidebar.markdown("### 🔓 Sidebar Active")

        menu = st.sidebar.radio(
            "Menu",
            ["📊 Dashboard","📝 Notes","📥 Submissions","📅 Weekly Report","🚪 Logout"]
        )

        st.title("👩‍🏫 Teacher Dashboard")

        if menu == "📊 Dashboard":
            st.metric("Quiz Score", st.session_state.quiz_score)
            st.metric("Notes", len(st.session_state.notes))
            st.metric("Assignments", len(st.session_state.assignments))

        elif menu == "📝 Notes":
            for n in st.session_state.notes:
                st.write(n)

        elif menu == "📥 Submissions":

            st.subheader("📥 Student Submissions")

            if len(st.session_state.assignments) > 0:

                for i, s in enumerate(st.session_state.assignments):

                    st.markdown(f"""
        👤 Name: {s['name']}  
        📌 Title: {s['title']}  
        📝 Description: {s['desc']}  
        📎 File: {s['file_name']}  
        📅 Submitted: {s['time']}  
        """)

                    # Marks input
                    marks = st.number_input(f"Give Marks to {s['name']}", 0, 100, key=f"marks_{i}")

                    if st.button(f"Submit Marks for {s['name']}", key=f"btn_{i}"):
                        st.session_state.assignments[i]["marks"] = marks
                        st.success("✅ Marks Added")

                    # Show marks if already given
                    if s["marks"] is not None:
                        st.write(f"🏆 Marks: {s['marks']}")

                    st.divider()

            else:
                st.warning("❌ No submissions yet")

        elif menu == "📅 Weekly Report":
            import pandas as pd
            import matplotlib.pyplot as plt
            st.subheader("📊 Student Progress Graph")

            # Prepare data
            quiz = st.session_state.quiz_score
            weekly = sum(st.session_state.weekly_scores) if st.session_state.weekly_scores else 0

            assignment_marks = 0
            count = 0
            for s in st.session_state.assignments:
                if s["marks"] is not None:
                    assignment_marks += s["marks"]
                    count += 1

            assignment_avg = assignment_marks / count if count > 0 else 0

            # Data for graph
            data = {
                "Category": ["Quiz", "Weekly", "Assignment"],
                "Score": [quiz, weekly, assignment_avg]
            }

            df = pd.DataFrame(data)

            # Plot
            fig, ax = plt.subplots()
            ax.bar(df["Category"], df["Score"])

            st.pyplot(fig)
            avg = (quiz + weekly + assignment_avg) / 3
            st.metric("📈 Overall Performance", f"{avg:.2f}")
            st.subheader("➕ Add Student")

            name = st.text_input("Student Name")
            cls = st.text_input("Class")
            subject = st.selectbox("Subject", ["Maths","Science","Social","English","Japanese"])
            attendance = st.number_input("Attendance (%)", 0, 100)
            marks = st.number_input("Marks", 0, 100)

            if st.button("Add Student"):
                student = {
                    "name": name,
                    "class": cls,
                    "subject": subject,
                    "attendance": attendance,
                    "marks": marks
                }
                st.session_state.students.append(student)
                st.success("Student Added ✅")

            st.subheader("👥 All Students")

            if len(st.session_state.students) > 0:
                for s in st.session_state.students:
                    st.markdown(f"""
            👤 Name: {s['name']}  
            🏫 Class: {s['class']}  
            📚 Subject: {s['subject']}  
            📊 Marks: {s['marks']}  
            📅 Attendance: {s['attendance']}%  
            """)
            else:
                st.info("No students added yet")

        elif menu == "🚪 Logout":
            st.session_state.page = "role"
            st.session_state.role = None
            st.rerun()