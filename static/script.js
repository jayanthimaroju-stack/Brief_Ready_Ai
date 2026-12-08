async function analyzeProject() {

    // 1. Get user input
    const projectInput = document.getElementById("projectInput");
    const projectDescription = projectInput.value.trim();

    // 2. Validate input
    if (projectDescription === "") {
        alert("Please enter your project idea!");
        return;
    }

    // 3. Get HTML elements
    const analyzeBtn = document.getElementById("analyzeBtn");
    const loading = document.getElementById("loading");
    const results = document.getElementById("results");

    // 4. Show loading status
    analyzeBtn.disabled = true;
    analyzeBtn.innerText = "Analyzing...";
    loading.style.display = "block";
    results.style.display = "none";

    try {

        // 5. Send request to Flask backend
        const response = await fetch("/api/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                project_description: projectDescription
            })

        });

        // 6. Receive response
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed");
        }

        // 7. Display AI results
        document.getElementById("confirmedRequirements").innerHTML =
            formatList(data.confirmed_requirements);

        document.getElementById("missingRequirements").innerHTML =
            formatList(data.missing_requirements);

        document.getElementById("clientQuestions").innerHTML =
            formatList(data.client_questions);

        document.getElementById("projectBrief").textContent =
            data.project_brief;

        // 8. Show results
        results.style.display = "block";

        results.scrollIntoView({
            behavior: "smooth"
        });

    }

    catch (error) {

        alert(error.message);

    }

    finally {

        // 9. Reset button
        analyzeBtn.disabled = false;
        analyzeBtn.innerText = "Analyze My Idea";
        loading.style.display = "none";

    }

}


// Function to format AI results safely
function formatList(items) {

    if (!Array.isArray(items) || items.length === 0) {
        return "<p>No information available.</p>";
    }

    const ul = document.createElement("ul");

    items.forEach(item => {

        const li = document.createElement("li");
        li.textContent = item;
        ul.appendChild(li);

    });

    return ul.outerHTML;
}