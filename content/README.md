---
jupytext:
  formats: md:myst
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.19.1
kernelspec:
  name: python3
  display_name: Python 3 (ipykernel)
  language: python
---

---
kernelspec:
  name: python3
  display_name: 'Python 3'
---

+++

<a id="App"></a>

<h1 align="center" style="font-family:Times New Roman; font-variant:small-caps;">Interactive Web Application Development</h1>

+++

Move this to JupyterLite, so deployment works.

```{code-cell} ipython3
import os
os.makedirs("./voila", exist_ok = True) # front-end folder
os.makedirs("./src", exist_ok = True) # back-end folder
```

Apps:

1. complete the project task
2. revise the project-specific scripts used to complete the task
3. extend use to other projects by creating template-friendly scripts 
4. write the code for the web app
5. publication ready (functional and user-friendly)

- [1] protocol
- [5] search strategy DONE
- [3] search
- [3] deduplication
- [4] title abstract screening DONE
- [4] full-text screening

- [1] database # creation of tables and columns 
- [3] forms # creation of template forms
- [ ] extraction # input of data into forms
- [ ] transformation # sheets for analysis

+++

Templates  
  AppLayout
  Layout  
  - grid
  - vbox
  - hbox
Widgets  
  Common arguments
  Specific arguments
Display

+++

```mermaid
graph TD

widgets["widgets"] <--> dataset["dataset"]


A["CSV"] 
B["df"] 
C["df['id']"]
D["def update(change)"]
E["observe(update)"]
F["def save(button)"]
G["on_click(save)"]

A --> B --> C --> D --> E --> F --> G --> A
```

+++

<h1 align="center" style="font-family:Times New Roman; font-variant:small-caps;">Automating forms creation</h1>

```{code-cell} ipython3
import ipywidgets as widgets
import requests
import re

# inputs are number of rows and columns to automatically generate scripts that output a spreadsheet-like layout of components
import string

def automatic_forms():
    int_rows = int(input("Number of rows: "))
    rows = range(1, int_rows + 1)
    
    Columns = int(input("Number of columns: "))
    Letters = string.ascii_uppercase[:Columns]
    columns = list(Letters)
    
    def auto_widgets(): # generates the script for the widgets
        for y in columns:
            for x in rows:
                cell = f"{y}{x}"
                xy = widgets.HTML()
                w_script = f"{cell} = widgets.HTML()" # script for widgets
                print(w_script)
    
    def auto_display(): # generates the script for each row of widgets
        for x in rows:
            cols = []
            for y in columns:
                cell = f"{y}{x}"
                cols.append(cell)
                if len(cols) == 3:
                    items = ", ".join(cols)
                    d_script = f"""R{x} = widgets.HBox(children = [{items.replace("'","")}], layout = {{"width":"100%"}})""" # script for horizontal boxes
                    print(d_script)
    
    def auto_output(): # generates the script for the column of rows 
        R = []
        for x in rows:
            r = f"R{x}"
            R.append(r)
            items = ", ".join(R)
        print(f"""vbox = widgets.VBox(children = [{items.replace("'","")}], layout = {{"width":"100%", "height":"100%"}})\n""")
        print(f"display(vbox)")

    output1 = auto_widgets()
    output2 = auto_display()
    output3 = auto_output()
    
    return auto_widgets(), auto_display(), auto_output()
```

```{code-cell} ipython3
automatic_forms()
```

```{code-cell} ipython3
import ipywidgets as widgets
from ipywidgets import AppLayout

app_layout = AppLayout(
    header = "",
    center = "",
    lef
```

# requirements = {
    "ipywidgets",
    "ipyvuetify",
    "ipyevents",
    "pythreejs",
    "bqplot",
    "ipympl",
    "ipyvolume",
    "K3D-jupyter",
    "perspective",
    "ipydatagrid",
    "ipyparaview",
    "jupyter-scatter",
    "ipycanvas",
    "ipygany",
    "ipycytoscape",
    "ipysigma",
    "solara",
    "plotly",
    "altair",
    "bokeh",
    "voila",
    "nbdev",
    "nbdev_app_template",
    "voici",
    "Binder",
    "jupyterlab-sidecar",
    "jupyterlab-ide"
    "piyautoui",
    "cookiecutter",
    "widget-ts-cookiecutter",
    "anywidget",
    "jp_proxy_widget"
}

for x in requirements:
    print(f"import {x}")
    !pip install {x}

requirements = "\n".join(requirements)
print(requirements)

with open("./requirements.txt", "w") as f:
    f.write(requirements)

%%hide output;

+++

**References**
- https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05#section-5-4-1
- https://github.com/nicole-brewer/awesome-jupyter-widgets

- https://annas-archive.gd/slow_download/7cc4d57f65e5cf744e1d9749f8ce3f42/0/4
- https://momot.rs/d3/y/1778997007/289/g4/libgenrs_nonfiction/libgenrs_nonfiction/2552000/825aaf1ed9a6cd9a254bcba69f23fe5c~/bM3082F9X1ktrlIrdIzyDQ/Bioinformatics%20with%20Python%20Cookbook%20%3A%20Learn%20How%20to%20Use%20--%20Tiago%20Antao%20--%20Second%20edition%2C%20Birmingham%2C%202018%20--%20Packt%20Publishing%20Limited%20--%20isbn13%209781789344691%20--%20825aaf1ed9a6cd9a254bcba69f23fe5c%20--%20Anna%E2%80%99s%20Archive.pdf
http://93.123.118.12:6060/d3/y/1778997035/53/g6/zlib3_files/20260210/annas_archive_data__aacid__zlib3_files__20260210T050159Z--20260210T050200Z/aacid__zlib3_files__20260210T050159Z__124039819__n2jqs2oM5VjytLGwFE8jRJ~/naexbjY5Sqozx016OJFzyw/Jupyter%20Cookbook%20--%20Dan%20Toomey%20--%202018%20--%20Packt%20--%206dc5243617b8c2868db162150f8855e3%20--%20Anna%E2%80%99s%20Archive.epub
