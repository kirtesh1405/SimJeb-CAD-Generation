from dash import html as H
from viewer import model, steps, route_assets
from dash import Input, Output, no_update
import plotly.graph_objects as go
from layout import data, metrics, start

PARTS = {row["id"]: row for row in data["rows"]}
COLORS = {"V3":"#9249b2",
    "Original": "#3864cd", "V2": "#008779", "V1": "#d87b22",
    "arch": "#345bd0", "beam": "#008a80", "block": "#9156ab",
    "butterfly": "#df7235", "flat": "#198dbe", "other": "#a55466",
}
SYMBOL = {"V3":"cross","Original": "circle", "V2": "diamond", "V1": "square"}


def select_point(click):
    if not click or not click.get("points"):
        return no_update
    selected = click["points"][0].get("customdata")
    return selected if selected in PARTS else no_update


def details(selected, fit):
    r = PARTS[selected]
    url = f'/part/{selected}/'
    sketch = r['source'] in ('V2','V3')
    preview = url + ('sketch' if sketch else 'iso')
    links = [H.A('Download '+('OBJ' if r['source']=='Original' else 'STL'), href=url+'mesh')]
    if r['source']!='Original':
        links.append(H.A('STEP',href=url+'step'))
    if r['source']=='V3':
        links.append(H.A('Sketch parameters',href=url+'plan'))
    else:
        links.extend([H.A('Top image',href=url+'planview',target='_blank'),H.A('Isometric image',href=url+'iso',target='_blank')])
    pcs = [format(r[f'pc{i}_{fit}'],'.1f') for i in (1,2,3)]
    return (preview, r['title'], selected+' / '+r['category'].title(),
            f"{r['volume']/1000:.1f} cm³", *pcs,
            'Source sketch' if sketch else 'Reference image', preview, steps(r),links)

def draw_model(selected,view):
    row=PARTS[selected]
    return model(row,view,{'V3':'#387da0','V2':'#208a7d','Original':'#527fbd','V1':'#b77234'}[row['source']])

def scatter(sources, family, color_by, fit, selected):
    rows = [r for r in PARTS.values() if r["source"] in (sources or [])
            and family in ("all", r["category"])]
    variance = data["variance"][fit]
    fig = go.Figure()

    def points(group):
        return {axis: [r[f"pc{i}_{fit}"] for r in group]
                for i, axis in enumerate("xyz", 1)}

    for label, color in COLORS.items():
        group = [r for r in rows if r[color_by] == label]
        if not group:
            continue
        fig.add_scatter3d(
            **points(group), mode="markers", name=f"{label} ({len(group)})",
            customdata=[r["id"] for r in group],
            text=[f"{r['id']} · {r['title']}<br>{r['category']} · {r['source']}" for r in group],
            marker=dict(color=color, size=4, opacity=.8,
                        symbol=[SYMBOL[r["source"]] for r in group],
                        line=dict(width=.6, color=color)),
            hovertemplate="%{text}<br>PC1 %{x:.1f} · PC2 %{y:.1f} · PC3 %{z:.1f}<extra></extra>")
    visible = any(r["id"] == selected for r in rows)
    if visible:
        fig.add_scatter3d(**points([PARTS[selected]]), mode="markers",
                          customdata=[selected], name=selected, showlegend=False,
                          marker=dict(size=9, color="#10243e", line=dict(width=3, color="#ffc85c")),
                          hovertemplate="%{customdata}<extra></extra>")
    if not rows:
        fig.add_annotation(text="No matches. Change the filters.", showarrow=False,
                           xref="paper", yref="paper", x=.5, y=.6)
    axes = {axis+"axis": dict(title=f"PC{i} · {variance[i-1]:.1f}%",
            showbackground=True, backgroundcolor="#f5f8fc", gridcolor="#d9e3ed",
            zerolinecolor="#b7c6d6", tickfont=dict(size=10), nticks=5)
            for i, axis in enumerate("xyz", 1)}
    fig.update_layout(template="plotly_white", uirevision=fit,
        margin=dict(l=0, t=5, r=0, b=5), font=dict(family="Segoe UI", color="#294264"),
        scene=dict(**axes, aspectmode="cube", camera=dict(eye=dict(x=1.45, y=1.5, z=.97))),
        legend=dict(orientation="h", x=.5, xanchor="center", y=0,
                    itemclick=False, itemdoubleclick=False))
    return (fig, f"{len(rows)} visible  /  {sum(variance):.2f}% variance explained",
            "Selected in plot" if visible else "Selection outside filters")


def register_callbacks(app):
    route_assets(app.server,PARTS)
    app.callback(Output("part", "value"), Input("graph", "clickData"),
                 prevent_initial_call=True)(select_point)
    app.callback(Output("graph", "figure"), Output("count", "children"),
                 Output("status", "children"),
                 *[Input(key, "value") for key in ("sources", "cat", "key", "fit", "part")])(scatter)
    app.callback(Output('preview','src'),
                 *[Output(key,'children') for key in ('title','meta',*metrics,'sketchlabel')],
                 Output('enlarge','href'),Output('process','children'),Output('downloads','children'),
                 Input('part','value'),Input('fit','value'))(details)
    app.callback(Output('model','figure'),Input('part','value'),Input('view','value'))(draw_model)
