import streamlit as st

# Page config
st.set_page_config(
    page_title="AI Content Automation",
    page_icon="🤖",
    layout="centered"
)

# Title and description
st.title("AI Content Automation & Distribution System")
st.subheader("FLAGSHIP PROJECT")

st.markdown("""
An end-to-end AI system that automatically generates, schedules, and distributes content across platforms.

**Features:**
- Prompt-engineered content generation
- Scheduling & manual trigger support
- Telegram bot interface
- Logging & error handling
- Modular architecture
""")

st.markdown("**Tech Stack:** Python | OpenAI API | Telegram Bot API | Cron / Async tasks | Linux (Ubuntu)")

# Optional: Manual trigger button (if you want)
if st.button("Trigger Content Generation"):
    st.write("⚡ Triggering content generation... (simulated)")
    # Here you can integrate your function if you want real trigger
    # from your ai_content_engine import run_content_generation
    # run_content_generation()
    st.success("✅ Content generation triggered!")
