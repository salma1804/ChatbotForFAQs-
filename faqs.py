# ============================================================
# faqs.py — The chatbot's knowledge base
#
# This is a list of dictionaries. Each entry has:
#   "question" → what a user might ask
#   "answer"   → what the bot replies
#   "tags"     → keywords that help matching (optional but useful)
#
# Topic: a tech company called "CodeAlpha"
# You can replace these with any topic you like!
# ============================================================

FAQS = [
    {
        "question": "What is CodeAlpha?",
        "answer": "CodeAlpha is a software company that provides internship programs and training for developers. We help students gain real-world experience through hands-on projects.",
        "tags": ["about", "company", "what", "codealpha"]
    },
    {
        "question": "How do I apply for an internship at CodeAlpha?",
        "answer": "You can apply for an internship by visiting our website and filling out the application form. Make sure to include your resume, a brief cover letter, and links to any projects you've worked on.",
        "tags": ["apply", "internship", "application", "join"]
    },
    {
        "question": "What programming languages should I know?",
        "answer": "We recommend knowing at least one of: Python, JavaScript, or Java. Knowledge of HTML/CSS is also a plus. Don't worry if you're still learning — we value enthusiasm and willingness to grow!",
        "tags": ["programming", "languages", "skills", "python", "javascript"]
    },
    {
        "question": "Is the internship paid?",
        "answer": "Yes, CodeAlpha internships are paid. The exact stipend depends on the role and duration. Details are shared during the offer stage.",
        "tags": ["paid", "salary", "stipend", "money", "payment"]
    },
    {
        "question": "How long does the internship last?",
        "answer": "Internships at CodeAlpha typically last between 1 to 3 months depending on the program. Some positions may be extended based on performance.",
        "tags": ["duration", "long", "months", "time", "period"]
    },
    {
        "question": "Can I work remotely?",
        "answer": "Yes! Most of our internship roles are fully remote. You'll collaborate with your team through Slack, GitHub, and video calls.",
        "tags": ["remote", "work from home", "online", "virtual"]
    },
    {
        "question": "What tasks will I work on during the internship?",
        "answer": "Interns work on real projects including web development, data science, machine learning, DevOps, and more. You'll be assigned tasks based on your skills and interests.",
        "tags": ["tasks", "projects", "work", "assignments", "do"]
    },
    {
        "question": "Will I get a certificate after completing the internship?",
        "answer": "Yes! Upon successful completion of your internship, you will receive an official CodeAlpha certificate that you can add to your resume and LinkedIn profile.",
        "tags": ["certificate", "completion", "proof", "document"]
    },
    {
        "question": "What is the selection process like?",
        "answer": "The selection process includes: reviewing your application, a short technical assessment, and an online interview. The whole process usually takes 1–2 weeks.",
        "tags": ["selection", "process", "interview", "hiring", "how"]
    },
    {
        "question": "How do I submit my internship tasks?",
        "answer": "Tasks are submitted via GitHub. You'll push your code to a repository, and your mentor will review it and give feedback through GitHub pull requests.",
        "tags": ["submit", "tasks", "github", "upload", "push"]
    },
    {
        "question": "Do I need prior experience to apply?",
        "answer": "Not necessarily! We welcome beginners and students. What matters most is your eagerness to learn. However, basic knowledge of programming concepts is helpful.",
        "tags": ["experience", "beginner", "prior", "fresher", "no experience"]
    },
    {
        "question": "How do I contact support?",
        "answer": "You can reach our support team at support@codealpha.tech. We usually respond within 24–48 hours on business days.",
        "tags": ["contact", "support", "email", "help", "reach"]
    },
    {
        "question": "What is the work schedule?",
        "answer": "Our internship is flexible. You're expected to dedicate around 4–6 hours per day. You manage your own schedule as long as you meet deadlines.",
        "tags": ["schedule", "hours", "work", "time", "flexible"]
    },
    {
        "question": "Will I have a mentor?",
        "answer": "Yes! Every intern is assigned a mentor who provides guidance, reviews your work, and helps you grow professionally throughout the program.",
        "tags": ["mentor", "guide", "help", "supervisor"]
    },
    {
        "question": "What happens if I fail to complete a task?",
        "answer": "If you're struggling with a task, reach out to your mentor early. We understand that learning takes time. Persistent failure to submit work without communication may affect your final evaluation.",
        "tags": ["fail", "incomplete", "miss", "deadline", "task"]
    },
    {
        "question": "Is there a final evaluation?",
        "answer": "Yes. At the end of the internship, your performance is evaluated based on the quality of your tasks, consistency, and communication. Top performers may receive a recommendation letter.",
        "tags": ["evaluation", "final", "assessment", "grade", "performance"]
    },
]