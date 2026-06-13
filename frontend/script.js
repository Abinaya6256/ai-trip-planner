async function generateTrip() {

    const destination =
        document.getElementById("destination").value;

    const days =
        document.getElementById("days").value;

    const budget =
        document.getElementById("budget").value;

    const interests =
        document.getElementById("interests").value;

    document.getElementById("result").innerText =
        "Generating trip...";

    const response = await fetch(
        "http://127.0.0.1:8000/generate-trip",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                destination,
                days: Number(days),
                budget,
                interests
            })
        }
    );

    const data = await response.json();

    document.getElementById("result").innerText =
        data.itinerary;
}