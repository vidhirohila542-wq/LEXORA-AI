from flask import Flask, render_template
app = Flask(__name__)

PAGES = {
    "/": ("index.html", "Home"),
    "/dashboard": ("dashboard.html", "Dashboard"),
    "/case-analysis": ("case_analysis.html", "Case Analysis"),
    "/judgments": ("judgments.html", "Judgment Library"),
    "/legal-research": ("legal_research.html", "Legal Research"),
    "/arguments": ("arguments.html", "Argument Studio"),
    "/timeline": ("timeline.html", "Case Timeline"),
    "/reports": ("reports.html", "Reports"),
    "/assistant": ("assistant.html", "AI Assistant"),
}

def render_page(path):
    template, title = PAGES[path]
    return render_template(template, page_title=title, active_path=path)

for path in PAGES:
    app.add_url_rule(path, endpoint="page_" + (path.strip("/").replace("/", "_") or "home"),
                     view_func=lambda path=path: render_page(path))

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
