import sqlite3
from pathlib import Path
from datetime import date
import streamlit as st

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "moneypilot.db"

st.set_page_config(page_title="MoneyPilot AI", page_icon="🧭", layout="wide")

IDEAS = [
    {"name": "Local business social media service", "budget": 0, "skills": "Writing, design, communication", "model": "Sell monthly content packages to local businesses.", "first_step": "Choose one niche and create three sample posts for a local business."},
    {"name": "CV and interview support", "budget": 0, "skills": "Writing, recruitment knowledge, communication", "model": "Offer CV formatting and interview practice; do not promise jobs.", "first_step": "Create two sample CV makeovers using fictional details."},
    {"name": "Digital templates shop", "budget": 0, "skills": "Organisation, design, writing", "model": "Create and sell useful planners, checklists or templates.", "first_step": "Research one audience and make a useful free sample."},
    {"name": "Small business admin support", "budget": 0, "skills": "Organisation, spreadsheets, communication", "model": "Provide appointment, inbox or spreadsheet support to small firms.", "first_step": "Define a clear two-hour starter service and its deliverables."},
    {"name": "Product description writing", "budget": 0, "skills": "Writing, research, attention to detail", "model": "Write accurate product listings for small online sellers.", "first_step": "Prepare five sample descriptions for imaginary products."},
    {"name": "Tutoring or skills coaching", "budget": 0, "skills": "A subject you can teach, communication", "model": "Provide lessons in a subject you are qualified and competent to teach.", "first_step": "Choose one specific learner group and outline a first lesson."},
    {"name": "Print-on-demand designs", "budget": 20, "skills": "Design, trend research, marketing", "model": "Create original designs and sell through a print-on-demand provider.", "first_step": "Validate demand and check platform fees before buying anything."},
    {"name": "Niche newsletter", "budget": 0, "skills": "Research, writing, consistency", "model": "Build a focused audience and later monetise through sponsorships or paid editions.", "first_step": "Choose a narrow topic and publish three useful issues."},
]

def db():
    con = sqlite3.connect(DB_PATH)
    con.execute("""CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tx_date TEXT NOT NULL,
        kind TEXT NOT NULL CHECK(kind IN ('Income','Expense')),
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        note TEXT
    )""")
    return con

def add_tx(tx_date, kind, category, amount, note):
    with db() as con:
        con.execute(
            "INSERT INTO transactions(tx_date,kind,category,amount,note) VALUES(?,?,?,?,?)",
            (tx_date.isoformat(), kind, category, amount, note)
        )

def get_txs():
    with db() as con:
        return con.execute(
            "SELECT tx_date,kind,category,amount,note FROM transactions ORDER BY tx_date DESC, id DESC"
        ).fetchall()

def make_plan(name, budget, skills, hours, customer, goal):
    return f"""# {name}: starter business plan

## 1. Offer
Help **{customer}** solve a specific problem using your strengths in **{skills}**.

## 2. Starting budget
Your stated maximum starting budget is **£{budget:.0f}**. Keep spending close to £0 until you have evidence that customers want the service.

## 3. Customer and outcome
Target customer: {customer}

Desired outcome: a clear, useful deliverable that the customer can understand and assess.

## 4. First 7 days
1. Interview or message 5 potential customers about the problem (do not spam).
2. Review competing offers and record their prices and deliverables.
3. Create one sample using fictional or permissioned information.
4. Ask 3 people in the target market for feedback.
5. Refine the offer and write a transparent price and scope.
6. Contact 5 suitable prospects with a personalised, honest message.
7. Review responses and decide whether to continue, adjust or stop.

## 5. Weekly time
You estimate **{hours} hours per week**. Protect this time and start with a small, manageable service.

## 6. Revenue target
Your target is **£{goal:.0f} per month** in gross revenue. This is a goal, not a forecast or guarantee. Calculate net profit after platform fees, tools, tax and other costs.

## 7. Risks and safeguards
- Do not guarantee earnings, jobs, investment returns or business results.
- Check permissions, licences, insurance and professional rules where relevant.
- Use original or licensed images and content.
- Obtain consent before using customer data; protect it and delete it when no longer needed.
- Check tax and record-keeping requirements with HMRC.
- Validate demand before paying for advertising, inventory or subscriptions.

## 8. Success measures
Track qualified enquiries, conversion rate, delivery time, customer feedback, repeat customers, revenue and net profit.
"""

def content_draft(kind, audience, offer, tone):
    if kind == "Social media post":
        return f"""Looking for a simpler way to {offer.lower()}?

I help {audience.lower()} with a practical, clearly scoped service designed around their needs.

Interested in learning more? Send me a message and I’ll explain what’s included, the price and the next steps.

{tone} • No guaranteed results or exaggerated claims."""
    if kind == "Outreach message":
        return f"""Hi,

I noticed your business serves {audience.lower()}. I’m introducing a service to help with {offer.lower()}.

Would it be useful if I sent over a short example of what I could provide? No pressure at all.

Kind regards"""
    return f"""# {offer}

**For:** {audience}

**What is included**
- An initial discussion about your needs
- A clearly agreed scope and delivery date
- The agreed work and one review round

**Next step:** Arrange a short conversation to confirm suitability, price and timescale.

Please adapt this draft to reflect what you can genuinely deliver."""

st.title("🧭 MoneyPilot AI")
st.caption("A practical workspace for finding, testing and managing legitimate income ideas.")
st.info("Version 1 is a local prototype. Its planning and writing tools use templates, not a live AI model. It does not promise income or verify third-party opportunities.")

tab_home, tab_ideas, tab_plan, tab_content, tab_tracker, tab_guide = st.tabs(
    ["Overview", "Income Finder", "Business Planner", "Content Studio", "Profit Tracker", "Launch Guide"]
)

with tab_home:
    st.subheader("Your business workspace")
    txs = get_txs()
    income = sum(x[3] for x in txs if x[1] == "Income")
    expenses = sum(x[3] for x in txs if x[1] == "Expense")
    c1, c2, c3 = st.columns(3)
    c1.metric("Recorded income", f"£{income:,.2f}")
    c2.metric("Recorded expenses", f"£{expenses:,.2f}")
    c3.metric("Recorded balance", f"£{income-expenses:,.2f}")
    st.markdown("### Recommended first move")
    st.write("Pick one low-cost service, speak to five potential customers, and test whether anyone is willing to pay before building more features.")
    st.markdown("### Product roadmap")
    st.write("1. Validate one income idea  ·  2. Create a sample offer  ·  3. Find first customers  ·  4. Add real AI  ·  5. Add accounts and subscriptions")

with tab_ideas:
    st.subheader("Find an income idea")
    budget = st.select_slider("Maximum starting budget", options=[0, 20, 50, 100, 250, 500], value=50, format_func=lambda x: f"£{x}")
    skill_filter = st.text_input("Your skills or interests (optional)", placeholder="e.g. writing, customer service, spreadsheets")
    matches = [i for i in IDEAS if i["budget"] <= budget]
    if skill_filter.strip():
        terms = skill_filter.lower().split(",")
        ranked = sorted(matches, key=lambda i: sum(t.strip() in (i["skills"]+" "+i["name"]).lower() for t in terms), reverse=True)
    else:
        ranked = matches
    for idea in ranked:
        with st.container(border=True):
            st.markdown(f"**{idea['name']}**  ·  Estimated setup budget: £{idea['budget']}")
            st.write(idea["model"])
            st.caption(f"Useful skills: {idea['skills']}")
            st.write("**First step:** " + idea["first_step"])
    st.caption("Ideas are starting points for research, not vetted opportunities or guaranteed income.")

with tab_plan:
    st.subheader("Create a starter business plan")
    with st.form("plan_form"):
        business = st.text_input("Business or service name", value="My first side business")
        max_budget = st.number_input("Maximum starting budget (£)", min_value=0.0, max_value=5000.0, value=50.0, step=10.0)
        skills = st.text_input("Your relevant skills", placeholder="e.g. writing, organisation, customer service")
        customer = st.text_input("Who would you help?", placeholder="e.g. independent local cafés")
        hours = st.number_input("Hours available per week", min_value=1, max_value=60, value=5)
        target = st.number_input("Monthly gross revenue goal (£)", min_value=100.0, max_value=50000.0, value=1000.0, step=100.0)
        submitted = st.form_submit_button("Generate my plan", type="primary")
    if submitted:
        st.session_state["generated_plan"] = make_plan(business, max_budget, skills or "your existing strengths", hours, customer or "a clearly defined customer group", target)
    if "generated_plan" in st.session_state:
        st.markdown(st.session_state["generated_plan"])
        st.download_button("Download plan (.md)", st.session_state["generated_plan"], file_name="moneypilot_business_plan.md")

with tab_content:
    st.subheader("Marketing content drafts")
    with st.form("content_form"):
        kind = st.selectbox("Draft type", ["Social media post", "Outreach message", "Service description"])
        audience = st.text_input("Target audience", placeholder="e.g. independent shops")
        offer = st.text_input("What are you offering?", placeholder="e.g. weekly social media content")
        tone = st.selectbox("Tone", ["Friendly and professional", "Confident and concise", "Warm and conversational"])
        go = st.form_submit_button("Create draft", type="primary")
    if go:
        st.session_state["content_draft"] = content_draft(kind, audience or "local businesses", offer or "improve their day-to-day workflow", tone)
    if "content_draft" in st.session_state:
        st.text_area("Edit and copy your draft", st.session_state["content_draft"], height=240)
        st.caption("Review every claim and make sure the service described is one you can actually deliver.")

with tab_tracker:
    st.subheader("Record income and expenses")
    with st.form("tx_form", clear_on_submit=True):
        d = st.date_input("Date", value=date.today())
        kind = st.selectbox("Type", ["Income", "Expense"])
        category = st.text_input("Category", placeholder="e.g. customer payment, software")
        amount = st.number_input("Amount (£)", min_value=0.01, value=10.0, step=1.0)
        note = st.text_input("Note (optional)")
        saved = st.form_submit_button("Save transaction", type="primary")
    if saved:
        add_tx(d, kind, category or "Uncategorised", amount, note)
        st.success("Transaction saved on this device.")
        st.rerun()
    txs = get_txs()
    if txs:
        st.dataframe([{"Date": x[0], "Type": x[1], "Category": x[2], "Amount (£)": x[3], "Note": x[4]} for x in txs], use_container_width=True, hide_index=True)
        st.download_button("Export transactions (CSV)", "Date,Type,Category,Amount,Note\n" + "\n".join(",".join('"' + str(v).replace('"','""') + '"' for v in x) for x in txs), file_name="moneypilot_transactions.csv")
    else:
        st.caption("No transactions yet. Add a test entry to see your tracker populate.")

with tab_guide:
    st.subheader("Launch safely and cheaply")
    st.markdown("""
**Before spending money**
1. Choose one customer group and one problem.
2. Speak to at least five potential customers.
3. Create a sample and ask for honest feedback.
4. Try to secure one paying pilot customer.
5. Only then decide which features deserve development.

**Legal and trust checklist (UK)**
- Keep accurate income and expense records and check HMRC obligations.
- Publish clear terms, privacy information and cancellation/refund terms before taking subscriptions.
- Follow UK GDPR and the Data Protection Act when handling personal data.
- Use licensed assets and respect intellectual property.
- Do not present financial, legal, medical or immigration information as regulated professional advice.
- Disclose affiliate relationships and sponsored placements.
- Never fabricate reviews, earnings screenshots or customer results.

**Important limitations**
- The income ideas are illustrative and are not verified vacancies, investments or guaranteed opportunities.
- Version 1 stores tracker entries in a local SQLite database on the machine running the app.
- There are no customer accounts, cloud sync, live AI calls or payments yet.
""")

st.divider()
st.caption("MoneyPilot AI • Prototype v1 • Built for testing, learning and validation")
