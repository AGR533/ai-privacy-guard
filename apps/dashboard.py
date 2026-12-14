"""Demo dashboard. Run from the repo root:  streamlit run apps/dashboard.py"""
import os

import pandas as pd
import streamlit as st

from privacy_guard import audit, engine, gateway

st.set_page_config(page_title="AI Privacy Guard", layout="wide")
st.title("AI Privacy Guard: data gateway demo")
st.caption("Synthetic data only. Sensitive values are swapped for keyed tokens before the prompt "
           "leaves the company, and restored in the AI's answer.")
if not os.environ.get("ANTHROPIC_API_KEY"):
    st.info("Using a mock AI answer. Set ANTHROPIC_API_KEY to send the protected prompt to Claude.")

prompt = st.text_area(
    "1. What the employee types",
    "Write a short follow-up email to Maria Schmidt (maria@example.com, +49 151 23456789) "
    "about her appointment on 3 May 2027.",
    height=110,
)

if st.button("Send safely to AI", type="primary"):
    r = gateway.ask_ai(prompt)
    colour = {"ALLOW": "green", "TOKENIZE": "blue", "REDACT": "orange", "BLOCK": "red"}[r["decision"]]
    st.markdown(f"### Decision: :{colour}[{r['decision']}]")
    st.write("Found:", ", ".join(r["found"]) or "nothing sensitive",
             "  |  Rules:", "; ".join(r["reasons"]) or "none")

    if r["decision"] == "BLOCK":
        st.error("Blocked. Nothing was sent to the AI tool.")
    else:
        a, b, c = st.columns(3)
        a.markdown("**2. What the AI receives**")
        a.code(r["text_sent_to_ai"], language=None)
        b.markdown("**3. What the AI answers (tokens only)**")
        b.code(r["ai_raw_answer"], language=None)
        c.markdown("**4. What the employee sees (restored)**")
        c.code(r["answer_for_employee"], language=None)

st.divider()
st.subheader("Audit log")
rows = audit.read_all()
if rows:
    df = pd.DataFrame(rows)
    cols = st.columns(4)
    for col, d in zip(cols, ["ALLOW", "TOKENIZE", "REDACT", "BLOCK"]):
        col.metric(d.title(), int((df.decision == d).sum()))
    show = [c for c in ["time", "user", "decision", "found", "values_tokenized", "prompt_length"] if c in df]
    st.dataframe(df[show].iloc[::-1], use_container_width=True, hide_index=True)
else:
    st.caption("No requests yet.")

with st.expander("Company policy (policy.json)"):
    st.json(engine.load_policy())
