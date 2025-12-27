from flask import Flask, render_template, request, jsonify
from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort

# ✅ DEFINE APP FIRST
app = Flask(__name__)

# HOME ROUTE
@app.route("/")
def index():
    return render_template("index.html")

# SORT ROUTE
@app.route("/sort", methods=["POST"])
def sort():
    data = request.get_json()
    arr = data["array"]
    algo = data["algorithm"]

    if algo == "bubble":
        steps, swaps, comparisons = bubble_sort(arr)
    elif algo == "selection":
        steps, swaps, comparisons = selection_sort(arr)
    elif algo == "insertion":
        steps, swaps, comparisons = insertion_sort(arr)
    else:
        steps, swaps, comparisons = [], 0, 0

    return jsonify({
        "steps": steps,
        "swaps": swaps,
        "comparisons": comparisons
    })

# RUN APP
if __name__ == "__main__":
    app.run(debug=True)
