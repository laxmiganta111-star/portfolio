import streamlit as st

st.set_page_config(page_title="Lakshmi | CSM Portfolio", page_icon="🚀", layout="wide")

# Custom Styling for Cards & Badges
st.markdown("""
<style>
.card {
    background-color: #1e2130;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #4CAF50;
    margin-bottom: 15px;
}
.badge {
    display: inline-block;
    background-color: #2b3044;
    color: #4CAF50;
    padding: 5px 12px;
    border-radius: 20px;
    margin: 4px;
    font-size: 14px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
st.title("Hi, I'm Lakshmi 👋")
st.subheader("3rd Year B.Tech CSM Student | Python, Machine Learning & Java Full-Stack Learner")
st.write("Building practical Python & ML applications while mastering full-stack web development through Edunet Foundation.")

col1, col2, col3 = st.columns(3)
with col1:
    st.link_button("🔗 GitHub Profile", "https://github.com", use_container_width=True)
with col2:
    st.link_button("💼 LinkedIn Profile", "https://linkedin.com", use_container_width=True)
with col3:
    # Resume Download Button (Place 'resume.pdf' inside your python_portfolio folder)
    try:
        with open("resume.pdf", "rb") as pdf_file:
            st.download_button(
                label="📄 Download Resume",
                data=pdf_file,
                file_name="Lakshmi_Resume.pdf",
                mime="application/pdf",
                use_container_width=True
            )
    except FileNotFoundError:
        st.info("📌 Add 'resume.pdf' to folder to enable download")

st.divider()

# --- EDUCATION & TRAINING ---
st.header("🎓 Education & Training")
edu1, edu2 = st.columns(2)
with edu1:
    st.markdown("""
    <div class="card">
        <h4>B.Tech in Computer Science & Machine Learning (CSM)</h4>
        <p><b>3rd Year Undergraduate</b> | Core Focus: Python, DSA, Machine Learning & DBMS</p>
    </div>
    """, unsafe_allow_html=True)
with edu2:
    st.markdown("""
    <div class="card">
        <h4>Java Full-Stack Development Training</h4>
        <p><b>Edunet Foundation (EY 5.0)</b> | Hands-on HTML5, CSS3, JS & Backend Architecture</p>
    </div>
    """, unsafe_allow_html=True)

# --- SKILLS BADGES ---
st.header("🛠️ Technical Skills")
skills = ["Python", "Machine Learning", "Data Structures", "HTML5", "CSS3", "JavaScript", "Java (Learning)", "Streamlit", "Git & GitHub", "VS Code"]
st.markdown("".join([f'<span class="badge">{skill}</span>' for skill in skills]), unsafe_allow_html=True)

st.divider()

# --- PROJECTS ---
st.header("📂 Featured Projects")
p1, p2 = st.columns(2)
with p1:
    st.markdown("""
    <div class="card">
        <h4>1. Java Full-Stack Frontend Practice</h4>
        <p>Structured daily web development exercises, responsive layouts, and mini-projects built during Edunet Foundation training.</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("View Repository", "https://github.com")

with p2:
    st.markdown("""
    <div class="card">
        <h4>2. Interactive Python Portfolio</h4>
        <p>Personal portfolio web app built with Python & Streamlit featuring custom CSS cards, resume download, and an NLP demo.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# --- LIVE NLP MINI DEMO ---
st.header("🤖 Live CSM Mini-Demo: Quick Sentiment Analyzer")
user_text = st.text_input("Type a sentence to test sentiment analysis:", "I love building projects with Python and Streamlit!")
if st.button("Analyze Text"):
    pos_words = {"love", "great", "good", "awesome", "happy", "best", "amazing", "excited", "build"}
    neg_words = {"bad", "sad", "terrible", "hate", "worst", "boring", "difficult", "error"}
    words = set(user_text.lower().replace("!", "").replace(".", "").split())
    score = len(words & pos_words) - len(words & neg_words)
    if score > 0:
        st.success("Positive Sentiment 😊")
    elif score < 0:
        st.error("Negative Sentiment 😟")
    else:
        st.info("Neutral Sentiment 😐")

# --- CONTACT ---
st.divider()
st.header("📬 Contact Me")
with st.form("contact"):
    c_name = st.text_input("Name")
    c_email = st.text_input("Email")
    c_msg = st.text_area("Message")
    if st.form_submit_button("Send"):
        if c_name and c_email and c_msg:
            st.success(f"Thank you, {c_name}! Your message has been received.")
        else:
            st.warning("Please fill in all fields.")