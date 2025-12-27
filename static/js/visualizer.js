async function startSort() {
    const input = document.getElementById("arrayInput").value;
    const algorithm = document.getElementById("algorithm").value;

    const array = input.split(",").map(Number);

    const response = await fetch("/sort", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ array, algorithm })
    });

    const data = await response.json();

    document.getElementById("swaps").innerText = data.swaps;
    document.getElementById("comparisons").innerText = data.comparisons;

    const steps = data.steps;
    for (let i = 0; i < steps.length; i++) {
        setTimeout(() => renderBars(steps[i]), i * 500);
    }
}
