
async function runBusinessAnalysis() {

    const query = document.getElementById("businessQuery").value.trim();
    const button = document.getElementById("runButton");
    const status = document.getElementById("status");
    const results = document.getElementById("results-content");

    if (!query) {
        status.textContent = "Please enter a business idea.";
        status.style.color = "#dc2626";
        return;
    }

    button.disabled = true;
    button.textContent = "Analysing...";
    status.textContent = "AI agents are analysing your business idea. Please wait...";
    status.style.color = "#3157d5";

    results.innerHTML = `
        <div class="empty-state">
            <div class="empty-icon">✧</div>
            <h3>Business analysis in progress</h3>
            <p>Our AI agents are working together to generate your reports.</p>
        </div>
    `;

    try {

        const response = await fetch(
            "https://ai-business-automation-d35e.onrender.com/api/run-business-analysis",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    query: query
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Business analysis failed.");
        }

        status.textContent = "✓ Business analysis completed successfully!";
        status.style.color = "#16a34a";

        const agentResults = [
            ["Final Business Report", data.final_report],
            ["Research Agent", data.result],
            ["Business Analyst Agent", data.analysis],
            ["Marketing Strategist Agent", data.marketing_strategy],
            ["Finance Analyst Agent", data.financial_report],
            ["Operations Manager Agent", data.operations_plan],
            ["Sales Strategy Agent", data.sales_strategy],
            ["Customer Support Agent", data.customer_support_plan]
        ];

        results.innerHTML = "";

        agentResults.forEach(([title, content], index) => {

            const card = document.createElement("details");
            card.className = "result-card";

            if (index === 0) {
                card.open = true;
            }

            const heading = document.createElement("summary");
            heading.textContent = title;

            const paragraph = document.createElement("p");
            paragraph.innerHTML = DOMPurify.sanitize(
                marked.parse(content || "No result available.")
            );

            card.appendChild(heading);
            card.appendChild(paragraph);

            results.appendChild(card);
        });

    } catch (error) {

        status.textContent = "Error: " + error.message;
        status.style.color = "#dc2626";

        results.innerHTML = `
            <div class="empty-state">
                <div class="empty-icon">!</div>
                <h3>Analysis could not be completed</h3>
                <p>Please check your backend server and try again.</p>
            </div>
        `;

    } finally {

        button.disabled = false;
        button.textContent = "Run Business Analysis →";

    }
}

// Sidebar Navigation Active State

const navigationItems = document.querySelectorAll(".nav-item");

navigationItems.forEach(item => {

    item.addEventListener("click", function () {

        // Remove active style from all menu items
        navigationItems.forEach(nav => {
            nav.classList.remove("active");
        });

        // Add active style to selected menu item
        this.classList.add("active");

    });

});
