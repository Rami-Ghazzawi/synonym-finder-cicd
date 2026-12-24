const searchBtn = document.getElementById("searchBtn");
const wordInput = document.getElementById("word");
const result = document.getElementById("result");

searchBtn.addEventListener("click", async function () {

    const word = wordInput.value.trim();

    if (word === "") {
        result.textContent = "Please enter a word.";
        return;
    }

    result.textContent = "Searching...";

    try {
        const response = await fetch(
            "/synonym?word=" + encodeURIComponent(word)
        );

        const data = await response.json();

        if (response.ok) {
            result.textContent = data.synonyms.join(", ");
        } else {
            result.textContent =
                data.message || data.error || "Search failed.";
        }

    } catch (error) {
        result.textContent = "Cannot connect to the server.";
    }

});