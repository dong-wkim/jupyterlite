import ipywidgets as widgets
from IPython.display import display

picos = {
    "population/participation",
    "intervention",
    "comparator(s)",
    "outcome(s)",
    "study design"
}

W = []
def protocol():
    for x in picos:
        w = widgets.Text(description = f"{x}")
        W.append(w)
    