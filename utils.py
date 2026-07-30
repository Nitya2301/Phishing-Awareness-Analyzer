def generate_reason(score):

    if score >= 80:
        return "This email contains several phishing indicators. Avoid clicking links or sharing sensitive information."

    elif score >= 50:
        return "This email shows multiple suspicious characteristics. Verify the sender before taking any action."

    elif score >= 20:
        return "This email contains a few suspicious elements. Review it carefully."

    else:
        return "No major phishing indicators were detected."


import plotly.graph_objects as go

def create_gauge(score):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,

        title={"text": "Risk Score"},

        gauge={
            "axis": {"range": [0, 100]},

            "bar": {"color": "red"},

            "steps": [
                {"range": [0, 20], "color": "green"},
                {"range": [20, 50], "color": "yellow"},
                {"range": [50, 80], "color": "orange"},
                {"range": [80, 100], "color": "red"},
            ],

            "threshold": {
                "line": {"color": "black", "width": 4},
                "thickness": 0.75,
                "value": score,
            },
        },
    ))

    fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig