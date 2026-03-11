import streamlit as st
import pandas as pd
from datetime import date, timedelta
st.markdown("""
<style>

body {
    background-color: #f4f8fb;
}

.main {
    background: linear-gradient(135deg,#E3F2FD,#E8F5E9);
}

h1 {
    color: #1E88E5;
    text-align: center;
    font-family: 'Trebuchet MS', sans-serif;
}

h2, h3 {
    color: #2E7D32;
}

.stButton>button {
    background-color: #1E88E5;
    color: white;
    font-size:16px;
    border-radius:10px;
    padding:10px 20px;
}

.stButton>button:hover {
    background-color:#1565C0;
}

.stProgress > div > div {
    background-color:#43A047;
}

</style>
""", unsafe_allow_html=True)
st.markdown("<h1>📚 Smart AI Study Planner</h1>", unsafe_allow_html=True)
st.caption("An AI-powered planner that tracks learning progress and optimizes study time before exams.")

st.write("Track study phases and finish your syllabus before exams!")

# ---------- USER INPUT ----------

subjects_input = st.text_input("Enter subjects (comma separated)")
units_input = st.number_input("Units per subject", 1, 10, 5)
hours_input = st.slider("Study hours per day", 1, 12, 3)
exam_date_input = st.date_input("Select exam date")

# ---------- CREATE PLANNER ----------

if st.button("Create Study Planner"):

    subject_list = [s.strip() for s in subjects_input.split(",") if s.strip()]

    st.session_state["subjects"] = subject_list
    st.session_state["units"] = units_input
    st.session_state["exam_date"] = exam_date_input
    st.session_state["hours"] = hours_input

# ---------- RUN PLANNER ----------

subjects = st.session_state.get("subjects", [])
units = st.session_state.get("units", 0)
exam_date = st.session_state.get("exam_date", None)
hours_per_day = st.session_state.get("hours", 3)

if subjects:

    total_phases = len(subjects) * units * 2
    completed_phases = 0

    st.subheader("📖 Study Phases")

    subject_progress = {}

    for subject in subjects:

        st.write(f"### {subject}")

        subject_completed = 0

        for unit in range(units):

            st.write(f"Unit {unit+1}")

            key1 = f"{subject}_unit{unit}_phase1"
            key2 = f"{subject}_unit{unit}_phase2"

            phase1 = st.checkbox("Phase 1", key=key1)
            phase2 = st.checkbox("Phase 2", key=key2)

            if phase1:
                completed_phases += 1
                subject_completed += 1

            if phase2:
                completed_phases += 1
                subject_completed += 1

        percent = int((subject_completed / (units * 2)) * 100)
        subject_progress[subject] = percent

        st.write(f"{subject} Progress: **{percent}%**")
        st.progress(percent / 100)

    # ---------- OVERALL PROGRESS ----------

    overall_progress = completed_phases / total_phases if total_phases else 0
    st.markdown("---")
    st.subheader("📊 Overall Progress")

    st.progress(overall_progress)
    st.write(f"Overall Progress: **{int(overall_progress*100)}%**")

    # ---------- REMAINING TASKS ----------

    remaining = []

    for subject in subjects:
        for unit in range(units):

            if not st.session_state.get(f"{subject}_unit{unit}_phase1", False):
                remaining.append(f"{subject} Unit {unit+1} Phase 1")

            if not st.session_state.get(f"{subject}_unit{unit}_phase2", False):
                remaining.append(f"{subject} Unit {unit+1} Phase 2")

    # ---------- TIMETABLE ----------

    st.markdown("---")
    st.subheader("🗓 Study Timetable")

    today = date.today()

    if exam_date:

        days_left = (exam_date - today).days

        if days_left > 0:

            tasks_per_day = max(1, len(remaining) // days_left)

            timetable = []
            index = 0
            current_day = today

            for d in range(days_left):

                for t in range(tasks_per_day):

                    if index < len(remaining):

                        timetable.append({
                            "Date": current_day,
                            "Study Task": remaining[index],
                            "Hours": round(hours_per_day / tasks_per_day, 2)
                        })

                        index += 1

                current_day += timedelta(days=1)

            df = pd.DataFrame(timetable)

            st.table(df)

        else:
            st.warning("Exam date must be in the future")

    # ---------- MOTIVATION ----------

    st.markdown("---")
    st.subheader("💡 Motivation")

    percent = int(overall_progress * 100)

    if percent < 30:
        st.success("🌱 Start small but stay consistent!")
    elif percent < 60:
        st.success("🔥 You're making good progress!")
    elif percent < 90:
        st.success("🚀 Almost done, keep pushing!")
    else:
        st.success("🏆 Excellent! You're exam ready!")