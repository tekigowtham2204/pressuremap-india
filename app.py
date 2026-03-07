"""
PressureMap India — Streamlit Application

A 10-minute conversational intake that maps pressure across three axes
unique to Indian student life: academic, family, and social comparison.
Not therapy. A structured mirror.
"""

import streamlit as st
import plotly.graph_objects as go
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.llm.base import BaseLLMClient, LLMResponse


# ============================================================
# Pressure Mapping Engine
# ============================================================
INTAKE_QUESTIONS = [
    {
        "id": "q1",
        "axis": "academic",
        "question": "What's the one academic outcome that, if it doesn't happen, would feel like you've failed? (e.g., specific CGPA, placement package, exam score)",
        "follow_up": "Who defined that number for you — you, or someone else?",
    },
    {
        "id": "q2",
        "axis": "academic",
        "question": "Right now, how far are you from that outcome? What's the gap between where you are and where you 'should' be?",
        "follow_up": "Is the gap actually as large as it feels? What evidence are you using?",
    },
    {
        "id": "q3",
        "axis": "family",
        "question": "If your parents could describe what 'success' looks like for you in one sentence, what would they say?",
        "follow_up": "Have you actually asked them that, or is this what you assume they'd say?",
    },
    {
        "id": "q4",
        "axis": "family",
        "question": "What's the financial sacrifice your family made for your education? And what does that sacrifice make you feel you OWE them?",
        "follow_up": "Is repaying them the same as becoming someone specific? Or could you repay them in ways they haven't imagined?",
    },
    {
        "id": "q5",
        "axis": "social",
        "question": "Who is the ONE person you compare yourself to most? (Friend, cousin, LinkedIn connection) What specifically about them makes you feel behind?",
        "follow_up": "Do you know what they struggle with? What they might compare YOU about?",
    },
    {
        "id": "q6",
        "axis": "social",
        "question": "When you scroll through LinkedIn or Instagram, what's the specific feeling that comes up? Name it precisely — not just 'bad' or 'jealous.'",
        "follow_up": "Is that feeling about THEIR success, or about YOUR timeline?",
    },
]


class DemoLLMClient(BaseLLMClient):
    """Demo client for pressure analysis."""

    def generate(self, prompt, system_prompt="", temperature=0.3):
        if "reframe" in prompt.lower() or "pressure map" in prompt.lower():
            analysis = {
                "pressure_scores": {
                    "academic": 7.5,
                    "family": 8.2,
                    "social_comparison": 6.0,
                },
                "reframes": {
                    "academic": {
                        "assumption": "You believe a specific CGPA/package number equals your worth as a person.",
                        "reframe": "Your CGPA measures your performance on a set of exams — not your capability to create value. The founders of Zoho, Freshworks, and Zerodha didn't top their class. They found a problem they cared about and were too stubborn to quit. Your number matters for the first job application. After that, nobody asks.",
                        "action": "Write down 3 skills you've built that no exam ever tested. That's the resume gap nobody measures."
                    },
                    "family": {
                        "assumption": "Your parents' sacrifice means you must become a specific version of successful (engineer at MNC, ₹X LPA).",
                        "reframe": "Your parents sacrificed so you'd have OPTIONS — not so you'd carry their anxiety as your identity. The most radical act of repayment isn't meeting their specific expectation — it's becoming someone they're proud of in ways they never imagined possible. Ask them: 'Would you rather I'm successful or happy?' Most parents choose happy. They just don't know how to say it.",
                        "action": "Have one honest 20-minute conversation with your parents about what their ACTUAL expectation is — not what you think it is."
                    },
                    "social_comparison": {
                        "assumption": "The people you're comparing yourself to are ahead of you in life.",
                        "reframe": "You're comparing your Chapter 3 to their Chapter 8 — and you're comparing your unedited draft to their published highlight reel. That cousin in Canada? They're dealing with loneliness, imposter syndrome, and ₹45L in education loans. That friend with the LinkedIn post? They wrote it at 2 AM trying to convince themselves it was the right choice. Comparison only works if you could see the FULL picture.",
                        "action": "Mute 3 LinkedIn/Instagram accounts that trigger comparison. Not unfollow — just mute. See if the feeling changes in 2 weeks."
                    },
                },
                "overall_insight": "Your pressure map shows family expectations as the strongest source of pressure (8.2/10). This is common — and it's structural, not personal. The academic pressure is partly downstream of family pressure: you're chasing a number because the number represents safety to people you love. The social comparison axis is lower but acts as an amplifier: every time you scroll, it validates the gap you already feel."
            }
            return LLMResponse(content=json.dumps(analysis, indent=2), model="demo", confidence=0.88)

        return LLMResponse(content="[Demo] Response generated.", model="demo")

    def is_available(self):
        return True


def create_pressure_radar(scores: dict) -> go.Figure:
    """Create a radar chart for pressure visualization."""
    categories = list(scores.keys())
    values = list(scores.values())

    # Close the polygon
    categories.append(categories[0])
    values.append(values[0])

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=[c.replace("_", " ").title() for c in categories],
        fill='toself',
        fillcolor='rgba(239, 68, 68, 0.2)',
        line=dict(color='rgb(239, 68, 68)', width=2),
        marker=dict(size=8, color='rgb(239, 68, 68)'),
        name='Pressure'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 10], tickfont=dict(size=10)),
            angularaxis=dict(tickfont=dict(size=13, color='#475569')),
            bgcolor='rgba(248, 250, 252, 0.8)',
        ),
        showlegend=False,
        title=dict(text="Your Pressure Map", font=dict(size=20, color='#1e293b')),
        height=450,
        margin=dict(l=60, r=60, t=80, b=60),
        paper_bgcolor='rgba(0,0,0,0)',
    )

    return fig


def main():
    st.set_page_config(page_title="PressureMap India", page_icon="🗺️", layout="wide")

    st.markdown("""
    <style>
        .main-header {
            font-size: 2.5rem; font-weight: 700;
            background: linear-gradient(135deg, #f97316 0%, #ec4899 100%);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        }
        .question-box {
            background: #f8fafc; border: 1px solid #e2e8f0;
            padding: 1.5rem; border-radius: 12px; margin: 1rem 0;
            border-left: 4px solid #8b5cf6;
        }
        .reframe-box {
            background: linear-gradient(135deg, #f0fdf4, #dcfce7);
            padding: 1.5rem; border-radius: 12px; margin: 1rem 0;
            border-left: 4px solid #22c55e;
        }
        .insight-box {
            background: #1e293b; color: #f1f5f9;
            padding: 1.5rem; border-radius: 12px; margin: 1rem 0;
        }
        .axis-badge-academic { background: #dbeafe; color: #1d4ed8; padding: 0.25rem 0.75rem; border-radius: 12px; font-size: 0.85rem; font-weight: 600; }
        .axis-badge-family { background: #fce7f3; color: #be185d; padding: 0.25rem 0.75rem; border-radius: 12px; font-size: 0.85rem; font-weight: 600; }
        .axis-badge-social { background: #fef3c7; color: #92400e; padding: 0.25rem 0.75rem; border-radius: 12px; font-size: 0.85rem; font-weight: 600; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<h1 class="main-header">🗺️ PressureMap India</h1>', unsafe_allow_html=True)
    st.markdown("**A 10-minute emotional audit for Indian college students.** Not therapy. A structured mirror.")

    with st.sidebar:
        st.markdown("### 🧠 The Three Axes")
        st.markdown("""
        **📚 Academic** — GPA, placements, competitive exams

        **👨‍👩‍👦 Family** — Parental expectations, financial sacrifice

        **📱 Social** — LinkedIn comparison, cousin benchmarks
        """)
        st.divider()
        st.markdown("### About")
        st.markdown("""
        **Built by [Gowtham Bhaskar Teki](https://github.com/tekigowtham2204)**

        _Built because the pressure is real and the tools are all Western._
        """)

    llm_client = DemoLLMClient()

    tab1, tab2 = st.tabs(["💬 Intake Session", "📊 Your Pressure Map"])

    with tab1:
        st.markdown("### Answer honestly. This takes 10 minutes.")
        st.markdown("_There are no right answers. Only honest ones._")

        responses = {}
        for i, q in enumerate(INTAKE_QUESTIONS):
            axis_badge = {"academic": "axis-badge-academic", "family": "axis-badge-family", "social": "axis-badge-social"}
            badge_label = {"academic": "📚 ACADEMIC", "family": "👨‍👩‍👦 FAMILY", "social": "📱 SOCIAL"}

            st.markdown(f'<div class="question-box">', unsafe_allow_html=True)
            st.markdown(f'<span class="{axis_badge.get(q["axis"], "")}">{badge_label.get(q["axis"], q["axis"].upper())}</span>', unsafe_allow_html=True)
            st.markdown(f"**Q{i+1}:** {q['question']}")
            response = st.text_area(
                f"Your answer",
                placeholder="Be honest, not impressive...",
                height=100,
                key=f"q_{q['id']}"
            )
            if response:
                st.caption(f"💡 _Follow-up to reflect on: {q['follow_up']}_")
                responses[q["id"]] = response
            st.markdown("</div>", unsafe_allow_html=True)

        if st.button("🗺️ Generate My Pressure Map", type="primary", disabled=len(responses) < 3):
            with st.spinner("Mapping your pressure..."):
                prompt = f"Generate a pressure map analysis with reframes. Responses: {json.dumps(responses)}"
                result = llm_client.generate(prompt=prompt, system_prompt="pressure map reframe analysis")

                try:
                    analysis = json.loads(result.content)
                    st.session_state["analysis"] = analysis
                except json.JSONDecodeError:
                    st.error("Analysis generation failed.")

            if "analysis" in st.session_state:
                st.success("✅ Your pressure map is ready! Go to the **📊 Your Pressure Map** tab.")

        if len(responses) < 3:
            st.info("📝 Answer at least 3 questions to generate your pressure map.")

    with tab2:
        if "analysis" not in st.session_state:
            st.info("Complete the intake session first to see your pressure map.")
        else:
            analysis = st.session_state["analysis"]
            scores = analysis.get("pressure_scores", {})
            reframes = analysis.get("reframes", {})

            # Radar chart
            fig = create_pressure_radar(scores)
            st.plotly_chart(fig, use_container_width=True)

            # Scores
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📚 Academic", f"{scores.get('academic', 0)}/10")
            with col2:
                st.metric("👨‍👩‍👦 Family", f"{scores.get('family', 0)}/10")
            with col3:
                st.metric("📱 Social", f"{scores.get('social_comparison', 0)}/10")

            # Overall insight
            st.markdown(f'<div class="insight-box"><strong>📋 Overall Insight:</strong><br>{analysis.get("overall_insight", "")}</div>', unsafe_allow_html=True)

            # Reframes
            st.markdown("### 🔄 One Reframe Per Axis")
            for axis, rf in reframes.items():
                st.markdown(f'<div class="reframe-box">', unsafe_allow_html=True)
                st.markdown(f"#### {axis.replace('_', ' ').title()}")
                st.markdown(f"**🔴 The Assumption:** {rf.get('assumption', '')}")
                st.markdown(f"**🟢 The Reframe:** {rf.get('reframe', '')}")
                st.markdown(f"**🎯 One Action:** {rf.get('action', '')}")
                st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("---")
            st.caption("_This is not therapy. If you're experiencing a crisis, please contact iCall (9152987821) or Vandrevala Foundation Helpline (9999 666 555)._")


if __name__ == "__main__":
    main()
