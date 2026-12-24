
async function waitForBackend(status) {

    const healthURL =
        "https://ai-business-automation-d35e.onrender.com/health";

    const maxWaitTime = 90000; // 90 seconds
    const startTime = Date.now();

    status.textContent = "Checking AI services...";

    while (Date.now() - startTime < maxWaitTime) {

        const controller = new AbortController();
        const timeout = setTimeout(() => controller.abort(), 10000);

        try {

            const response = await fetch(healthURL, {
                method: "GET",
                cache: "no-store",
                signal: controller.signal
            });

            if (response.ok) {
                status.textContent = "✓ AI services are ready. Starting analysis...";
                return;
            }

        } catch (error) {
            // Backend may still be starting.
        } finally {
            clearTimeout(timeout);
        }

        const elapsed = Math.floor((Date.now() - startTime) / 1000);
        const remaining = Math.max(0, 90 - elapsed);

        status.textContent =
            `Initializing AI Services... Please wait. (${remaining}s remaining)`;

        await new Promise(resolve => setTimeout(resolve, 3000));
    }

    throw new Error(
        "Our AI services are taking longer than expected to start. Please try again shortly."
    );
}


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
    button.textContent = "Connecting to AI Services...";
    status.style.color = "#3157d5";

    results.innerHTML = `
        <div class="empty-state">
            <div class="empty-icon">✧</div>
            <h3>Initializing AI Services</h3>
            <p>
                Our AI analysis system is starting up after a period
                of inactivity. This may take approximately 50–90 seconds.
                Please keep this page open.
            </p>
        </div>
    `;

    try {

        // Step 1: Check whether Render backend is ready
        await waitForBackend(status);

        button.textContent = "Analysing...";

        status.textContent =
            "AI agents are analysing your business idea. Please wait...";

        results.innerHTML = `
            <div class="empty-state">
                <div class="empty-icon">✧</div>
                <h3>Business analysis in progress</h3>
                <p>
                    Our AI agents are working together to generate your reports.
                </p>
            </div>
        `;

        // Step 2: Submit business analysis only once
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

        status.textContent =
            "✓ Business analysis completed successfully!";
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
                <h3>Unable to complete business analysis</h3>
                <p>${error.message}</p>
                <p>Please try again shortly.</p>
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
