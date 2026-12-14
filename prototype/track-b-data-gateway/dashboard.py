"""Demo dashboard. Run:  streamlit run dashboard.py"""
import pandas as pd
import streamlit as st

import audit
import engine

st.set_page_config(page_title="AI Privacy Guard", layout="wide")
st.title("AI Privacy Guard: data gateway demo")
st.caption("Synthetic data only. Checks a prompt before it is sent to an external AI tool.")

left, right = st.columns([3, 2])

with left:
    prompt = st.text_area(
        "Prompt an employee wants to send to an AI tool",
        "Patient Maria Schmidt, born 3 May 1980, email maria@example.com, has high blood pressure. "
        "Write a friendly follow-up letter.",
        height=140,
    )
    if st.button("Check prompt", type="primary"):
        result = engine.check(prompt)
        audit.record(prompt, result)
        colour = {"ALLOW": "green", "REDACT": "orange", "BLOCK": "red"}[result["decision"]]
        st.markdown(f"### Decision: :{colour}[{result['decision']}]")
        st.write("Sensitive data found:", ", ".join(result["found"]) or "none")
        if result["reasons"]:
            st.write("Rules applied:", "; ".join(result["reasons"]))
        if result["text_sent_to_ai"] is None:
            st.error("Nothing is sent to the AI tool.")
        else:
            st.text_area("What the AI tool receives", result["text_sent_to_ai"], height=120)

with right:
    st.subheader("Audit log")
    rows = audit.read_all()
    if rows:
        df = pd.DataFrame(rows)
        c1, c2, c3 = st.columns(3)
        c1.metric("Allowed", int((df.decision == "ALLOW").sum()))
        c2.metric("Redacted", int((df.decision == "REDACT").sum()))
        c3.metric("Blocked", int((df.decision == "BLOCK").sum()))
        st.dataframe(df[["time", "user", "decision", "found", "prompt_length"]].iloc[::-1],
                     use_container_width=True, hide_index=True)
    else:
        st.info("No checks yet.")

with st.expander("Company policy (policy.json)"):
    st.json(engine.load_policy())
