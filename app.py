import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
from io import StringIO


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Student Portfolio Generator",
    page_icon="🎓",
    layout="wide"
)


# =====================================
# FILE PATHS
# =====================================

BASE_DIR = Path(__file__).parent

CSS_FILE = BASE_DIR / "assets" / "style.css"

DATA_DIR = BASE_DIR / "data"

MESSAGES_FILE = DATA_DIR / "messages.csv"

DATA_DIR.mkdir(exist_ok=True)


# =====================================
# LOAD CSS
# =====================================

def load_css():

    if CSS_FILE.exists():

        with open(CSS_FILE, "r", encoding="utf-8") as file:

            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )


load_css()


# =====================================
# SESSION STATE
# =====================================

defaults = {
    "name": "",
    "email": "",
    "bio": "",
    "education": [],
    "skills": [],
    "projects": []
}

for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("🎓 Student Portfolio")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "About Me",
        "Education",
        "Skills",
        "Projects",
        "Contact",
        "Download Portfolio"
    ]
)


# =====================================
# HOME PAGE
# =====================================

if page == "Home":

    st.title("🎓 Student Portfolio Generator")

    st.subheader(
        "Create Your Professional Student Portfolio"
    )

    st.write(
        """
        Welcome to Student Portfolio Generator!

        This application helps students create
        their personal portfolios easily.

        You can add your personal information,
        education, technical skills, projects
        and contact details.
        """
    )

    st.info(
        "Use the navigation menu on the left "
        "to start creating your portfolio."
    )

    st.markdown("---")

    st.subheader("What You Can Do")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("### 👤 About Me")

        st.write("Introduce yourself.")

    with col2:

        st.markdown("### 🎓 Education")

        st.write("Add your qualifications.")

    with col3:

        st.markdown("### 💻 Skills")

        st.write("Show your abilities.")


# =====================================
# ABOUT ME PAGE
# =====================================

elif page == "About Me":

    st.title("👤 About Me")

    st.write("Enter your personal information.")

    with st.form("about_form"):

        name = st.text_input(
            "Full Name",
            value=st.session_state.name
        )

        email = st.text_input(
            "Email Address",
            value=st.session_state.email
        )

        bio = st.text_area(
            "Short Introduction",
            value=st.session_state.bio,
            placeholder="Write something about yourself..."
        )

        submitted = st.form_submit_button(
            "Save Information"
        )

        if submitted:

            if not name.strip():

                st.error("Please enter your name.")

            elif not email.strip() or "@" not in email:

                st.error("Please enter a valid email.")

            else:

                st.session_state.name = name.strip()

                st.session_state.email = email.strip()

                st.session_state.bio = bio.strip()

                st.success(
                    "Personal information saved successfully!"
                )


# =====================================
# EDUCATION PAGE
# =====================================

elif page == "Education":

    st.title("🎓 Education")

    st.write("Add your educational qualifications.")

    with st.form("education_form"):

        degree = st.text_input(
            "Degree / Qualification"
        )

        institute = st.text_input(
            "School / College / University"
        )

        year = st.text_input(
            "Passing Year"
        )

        education_submit = st.form_submit_button(
            "Add Education"
        )

        if education_submit:

            if degree.strip() and institute.strip():

                st.session_state.education.append({

                    "degree": degree.strip(),

                    "institute": institute.strip(),

                    "year": year.strip()

                })

                st.success(
                    "Education added successfully!"
                )

            else:

                st.error(
                    "Please enter degree and institute."
                )

    st.markdown("---")

    st.subheader("Your Education")

    if st.session_state.education:

        for index, item in enumerate(
            st.session_state.education
        ):

            st.markdown(
                f"""
                **{item['degree']}**

                {item['institute']} | {item['year']}
                """
            )

            if st.button(
                "Remove",
                key=f"remove_education_{index}"
            ):

                st.session_state.education.pop(index)

                st.rerun()

            st.markdown("---")

    else:

        st.info("No education information added yet.")


# =====================================
# SKILLS PAGE
# =====================================

elif page == "Skills":

    st.title("💻 Skills")

    st.write("Add your technical and soft skills.")

    with st.form("skills_form"):

        skill = st.text_input(
            "Enter Skill",
            placeholder="Example: Python"
        )

        skill_submit = st.form_submit_button(
            "Add Skill"
        )

        if skill_submit:

            if skill.strip():

                if skill.strip() not in st.session_state.skills:

                    st.session_state.skills.append(
                        skill.strip()
                    )

                    st.success(
                        "Skill added successfully!"
                    )

                else:

                    st.warning(
                        "This skill already exists."
                    )

            else:

                st.error("Please enter a skill.")

    st.markdown("---")

    st.subheader("My Skills")

    if st.session_state.skills:

        for index, skill in enumerate(
            st.session_state.skills
        ):

            col1, col2 = st.columns([4, 1])

            with col1:

                st.write(f"✅ {skill}")

            with col2:

                if st.button(
                    "Remove",
                    key=f"remove_skill_{index}"
                ):

                    st.session_state.skills.pop(index)

                    st.rerun()

    else:

        st.info("No skills added yet.")


# =====================================
# PROJECTS PAGE
# =====================================

elif page == "Projects":

    st.title("🚀 Projects")

    st.write(
        "Showcase your academic and personal projects."
    )

    with st.form("projects_form"):

        project_name = st.text_input(
            "Project Name"
        )

        project_description = st.text_area(
            "Project Description"
        )

        technologies = st.text_input(
            "Technologies Used",
            placeholder="Python, Streamlit, HTML, CSS"
        )

        project_submit = st.form_submit_button(
            "Add Project"
        )

        if project_submit:

            if project_name.strip():

                st.session_state.projects.append({

                    "name": project_name.strip(),

                    "description": project_description.strip(),

                    "technologies": technologies.strip()

                })

                st.success(
                    "Project added successfully!"
                )

            else:

                st.error("Please enter a project name.")

    st.markdown("---")

    st.subheader("My Projects")

    if st.session_state.projects:

        for index, project in enumerate(
            st.session_state.projects
        ):

            with st.expander(project["name"]):

                st.write(project["description"])

                st.write(
                    "**Technologies:**",
                    project["technologies"]
                )

                if st.button(
                    "Remove Project",
                    key=f"remove_project_{index}"
                ):

                    st.session_state.projects.pop(index)

                    st.rerun()

    else:

        st.info("No projects added yet.")


# =====================================
# CONTACT PAGE
# =====================================

elif page == "Contact":

    st.title("📩 Contact Me")

    st.write(
        "Visitors can use this form to send a message."
    )

    with st.form("contact_form"):

        visitor_name = st.text_input(
            "Your Name"
        )

        visitor_email = st.text_input(
            "Your Email"
        )

        message = st.text_area(
            "Your Message"
        )

        contact_submit = st.form_submit_button(
            "Send Message"
        )

        if contact_submit:

            if not visitor_name.strip():

                st.error("Please enter your name.")

            elif (
                not visitor_email.strip()
                or "@" not in visitor_email
            ):

                st.error("Please enter a valid email.")

            elif not message.strip():

                st.error("Please enter your message.")

            else:

                new_message = pd.DataFrame([{

                    "Name": visitor_name,

                    "Email": visitor_email,

                    "Message": message,

                    "Date": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )

                }])

                if MESSAGES_FILE.exists():

                    new_message.to_csv(
                        MESSAGES_FILE,
                        mode="a",
                        header=False,
                        index=False
                    )

                else:

                    new_message.to_csv(
                        MESSAGES_FILE,
                        index=False
                    )

                st.success(
                    "Your message has been submitted!"
                )


# =====================================
# DOWNLOAD PORTFOLIO PAGE
# =====================================

elif page == "Download Portfolio":

    st.title("📥 Download Portfolio")

    st.write(
        "Preview your information and download your portfolio."
    )

    portfolio = StringIO()

    portfolio.write("=" * 45 + "\n")

    portfolio.write("         STUDENT PORTFOLIO\n")

    portfolio.write("=" * 45 + "\n\n")

    portfolio.write(
        f"Name: {st.session_state.name}\n"
    )

    portfolio.write(
        f"Email: {st.session_state.email}\n\n"
    )

    portfolio.write("ABOUT ME\n")

    portfolio.write("-" * 30 + "\n")

    portfolio.write(
        f"{st.session_state.bio}\n\n"
    )

    portfolio.write("EDUCATION\n")

    portfolio.write("-" * 30 + "\n")

    for item in st.session_state.education:

        portfolio.write(
            f"{item['degree']} - "
            f"{item['institute']} "
            f"({item['year']})\n"
        )

    portfolio.write("\nSKILLS\n")

    portfolio.write("-" * 30 + "\n")

    for skill in st.session_state.skills:

        portfolio.write(f"- {skill}\n")

    portfolio.write("\nPROJECTS\n")

    portfolio.write("-" * 30 + "\n")

    for project in st.session_state.projects:

        portfolio.write(
            f"\nProject: {project['name']}\n"
        )

        portfolio.write(
            f"Description: {project['description']}\n"
        )

        portfolio.write(
            f"Technologies: {project['technologies']}\n"
        )

    portfolio_content = portfolio.getvalue()

    st.text_area(
        "Portfolio Preview",
        portfolio_content,
        height=400
    )

    st.download_button(
        label="📥 Download My Portfolio",
        data=portfolio_content,
        file_name="student_portfolio.txt",
        mime="text/plain"
    )

    st.success(
        "Your portfolio is ready to download!"
    )


# =====================================
# FOOTER
# =====================================

st.sidebar.markdown("---")

st.sidebar.caption(
    "Student Portfolio Generator"
)

st.sidebar.caption(
    "Created using Python & Streamlit"
)