import dash, pandas as pd
from dash import html, dcc
import plotly.express as px
from dash.dependencies import Input, Output
import pathlib

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H2("NGFW Dashboard"),
    dcc.Interval(id='refresh', interval=3000),
    dcc.Graph(id='chart'),
    html.Pre(id="actions")
])

@app.callback(
    Output("chart","figure"),
    Input("refresh","n_intervals")
)
def chart(_):
    p = pathlib.Path("data/processed/features.csv")
    if not p.exists():
        return {}
    df = pd.read_csv(p)
    fig = px.scatter(df, x="pkt_mean_len", y="pkt_count", size="iat_mean")
    return fig

@app.callback(
    Output("actions","children"),
    Input("refresh","n_intervals")
)
def actions(_):
    p = pathlib.Path("logs/actions.log")
    if not p.exists():
        return "No actions yet"
    return p.read_text()

if __name__ == "__main__":
    app.run(host="0.0.0.0")
