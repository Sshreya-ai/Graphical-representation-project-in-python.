mport dash
from dash import dcc, html
import plotly.graph_objs as go

# Initialize app
app = dash.Dash(__name__)

# Data
x = [1, 2, 3]
bar_y = [4, 1, 2]
line_y = [2, 4, 5]

# Bar chart
bar_chart = go.Bar(
    x=x,
    y=bar_y,
    name="Bar Chart"
)

# Line chart
line_chart = go.Scatter(
    x=x,
    y=line_y,
    mode="lines+markers",
    name="Line Chart"
)

# Layout
app.layout = html.Div([
    html.H1("My Dashboard", style={'textAlign': 'center'}),

    dcc.Graph(
        id='graph',
        figure={
            'data': [bar_chart, line_chart],
            'layout': go.Layout(
                title='Graph Title',
                xaxis={'title': 'X-axis'},
                yaxis={'title': 'Y-axis'}
            )
        }
    )
])

# Run server
if __name__ == "__main__":
    app.run(debug=True)
