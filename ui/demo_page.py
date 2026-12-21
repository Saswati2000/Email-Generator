"""Return the browser-based demonstration interface for the Email Agent."""


from fastapi.responses import HTMLResponse  # Return rendered HTML from FastAPI.




# Complete self-contained HTML, CSS, and JavaScript demo page.
DEMO_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Email Agent Demo</title>
    <style>
        :root {
            --ink: #172033;
            --muted: #667085;
            --line: #dfe4ec;
            --surface: #ffffff;
            --page: #f4f7fb;
            --primary: #3157d5;
            --primary-dark: #2444ad;
            --success: #14804a;
            --danger: #b42318;
            --warning: #b54708;
        }


        * { box-sizing: border-box; }


        body {
            margin: 0;
            min-height: 100vh;
            font-family: Inter, Segoe UI, Arial, sans-serif;
            color: var(--ink);
            background:
                radial-gradient(circle at top left, #dde7ff 0, transparent 28rem),
                var(--page);
        }


        .shell {
            max-width: 1180px;
            margin: 0 auto;
            padding: 28px 20px 44px;
        }


        .topbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
            margin-bottom: 22px;
        }


        .brand {
            display: flex;
            align-items: center;
            gap: 12px;
        }


        .brand-mark {
            width: 44px;
            height: 44px;
            display: grid;
            place-items: center;
            border-radius: 12px;
            color: white;
            font-weight: 800;
            background: linear-gradient(135deg, #3157d5, #7756d9);
        }


        h1 { margin: 0; font-size: 22px; }


        .subtitle { margin: 3px 0 0; color: var(--muted); font-size: 13px; }


        .docs-link {
            color: var(--primary);
            text-decoration: none;
            font-weight: 700;
            border: 1px solid #c9d4f7;
            border-radius: 10px;
            padding: 10px 13px;
            background: white;
        }


        .layout {
            display: grid;
            grid-template-columns: 390px minmax(0, 1fr);
            gap: 18px;
        }


        .card {
            border: 1px solid var(--line);
            border-radius: 16px;
            background: var(--surface);
            box-shadow: 0 10px 30px rgba(27, 39, 80, 0.07);
        }


        .panel { padding: 20px; }


        .panel + .panel { margin-top: 14px; }


        .panel-title {
            margin: 0 0 14px;
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }


        label {
            display: block;
            margin: 12px 0 7px;
            font-size: 13px;
            font-weight: 700;
        }


        textarea {
            width: 100%;
            resize: vertical;
            border: 1px solid var(--line);
            border-radius: 10px;
            padding: 12px;
            font: inherit;
            color: var(--ink);
            outline: none;
        }


        textarea:focus { border-color: #8399df; box-shadow: 0 0 0 3px #edf1ff; }


        #request { min-height: 150px; }
        #feedback { min-height: 100px; }


        .actions {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 12px;
        }


        button {
            border: 0;
            border-radius: 9px;
            padding: 11px 14px;
            cursor: pointer;
            font-weight: 800;
            transition: 0.15s ease;
        }


        button:disabled { cursor: wait; opacity: 0.65; }


        .primary { background: var(--primary); color: white; }
        .primary:hover { background: var(--primary-dark); }


        .secondary {
            background: #edf1ff;
            color: var(--primary-dark);
        }


        .danger { background: #fff0ed; color: var(--danger); }


        .status-row {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 14px;
        }


        .badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            border-radius: 999px;
            padding: 7px 10px;
            font-size: 12px;
            font-weight: 800;
            background: #eef2f6;
            color: var(--muted);
        }


        .badge.pass { background: #eaf8ef; color: var(--success); }
        .badge.fail { background: #fff0ed; color: var(--danger); }


        .retry { color: var(--muted); font-size: 13px; }


        .email-output {
            min-height: 440px;
            border: 1px solid var(--line);
            border-radius: 12px;
            padding: 18px;
            background: #fbfcfe;
            white-space: pre-wrap;
            line-height: 1.65;
            overflow-wrap: anywhere;
        }


        .placeholder {
            display: grid;
            place-items: center;
            min-height: 400px;
            color: #98a2b3;
            text-align: center;
        }


        .recommendations {
            margin: 14px 0 0;
            border-top: 1px solid var(--line);
            padding-top: 12px;
        }


        .recommendations h3 { margin: 0 0 8px; font-size: 14px; }


        .recommendations ul { margin: 0; padding-left: 20px; color: var(--muted); }


        .recommendations li { margin: 5px 0; }


        #error-box {
            display: none;
            margin-top: 12px;
            border-radius: 9px;
            padding: 10px;
            background: #fff0ed;
            color: var(--danger);
            font-size: 13px;
        }


        @media (max-width: 850px) {
            .layout { grid-template-columns: 1fr; }
            .email-output { min-height: 280px; }
        }
    </style>
</head>
<body>
    <main class="shell">
        <header class="topbar">
            <div class="brand">
                <div class="brand-mark">EA</div>
                <div>
                    <h1>Email Agent</h1>
                    <p class="subtitle">Generate, validate, and regenerate professional emails</p>
                </div>
            </div>
            <a class="docs-link" href="/docs" target="_blank">Open API Docs</a>
        </header>


        <section class="layout">
            <div>
                <article class="card panel">
                    <h2 class="panel-title">1. Request</h2>
                    <label for="request">Describe the email you need</label>
                    <textarea id="request" placeholder="Example: Write a professional email to a client explaining that a project delivery has moved by five days."></textarea>


                    <div class="actions">
                        <button id="generate-btn" class="primary" type="button">Generate Email</button>
                        <button id="validate-btn" class="secondary" type="button" disabled>Validate Email</button>
                        <button id="clear-btn" class="danger" type="button">Clear</button>
                    </div>
                    <div id="error-box" role="alert"></div>
                </article>


                <article class="card panel">
                    <h2 class="panel-title">2. Feedback</h2>
                    <label for="feedback">Optional changes or instructions</label>
                    <textarea id="feedback" placeholder="Example: Make it shorter and use a warmer tone."></textarea>


                    <div class="actions">
                        <button id="regenerate-btn" class="primary" type="button" disabled>Regenerate Email</button>
                    </div>
                </article>
            </div>


            <article class="card panel">
                <h2 class="panel-title">Generated Email</h2>


                <div class="status-row">
                    <span id="status" class="badge">Not validated</span>
                    <span id="retry-count" class="retry">Retries: 0</span>
                </div>


                <div id="email-output" class="email-output">
                    <div class="placeholder">Enter a request and generate an email to begin.</div>
                </div>


                <section id="recommendations" class="recommendations" hidden>
                    <h3>Recommended actions</h3>
                    <ul id="recommendation-list"></ul>
                </section>
            </article>
        </section>
    </main>


    <script>
        // Store the latest workflow response in browser memory.
        let latestResult = null;


        // Locate interactive controls and output elements once at page load.
        const requestInput = document.getElementById("request");
        const feedbackInput = document.getElementById("feedback");
        const generateButton = document.getElementById("generate-btn");
        const validateButton = document.getElementById("validate-btn");
        const regenerateButton = document.getElementById("regenerate-btn");
        const clearButton = document.getElementById("clear-btn");
        const emailOutput = document.getElementById("email-output");
        const statusBadge = document.getElementById("status");
        const retryCount = document.getElementById("retry-count");
        const recommendationSection = document.getElementById("recommendations");
        const recommendationList = document.getElementById("recommendation-list");
        const errorBox = document.getElementById("error-box");


        // Switch all request buttons off while a network operation is running.
        function setBusy(isBusy) {
            generateButton.disabled = isBusy;
            validateButton.disabled = isBusy || !latestResult;
            regenerateButton.disabled = isBusy || !latestResult;
        }


        // Show a concise API error inside the demo interface.
        function showError(message) {
            errorBox.textContent = message;
            errorBox.style.display = "block";
        }


        // Clear a previously displayed API error.
        function clearError() {
            errorBox.textContent = "";
            errorBox.style.display = "none";
        }


        // Send JSON to an API endpoint and return parsed JSON or throw an error.
        async function postJson(url, payload) {
            const response = await fetch(url, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });


            const data = await response.json();
            if (!response.ok) {
                throw new Error(data.detail || "The API request failed.");
            }
            return data;
        }


        // Update status, retries, and generated email after an API response.
        function renderResult(result) {
            latestResult = result;
            emailOutput.textContent = result.generated_email;
            retryCount.textContent = `Retries: ${result.regeneration_count}`;


            const status = result.validation_status || "Not validated";
            statusBadge.textContent = status;
            statusBadge.className = "badge";


            if (status === "PASS") statusBadge.classList.add("pass");
            if (status === "FAIL") statusBadge.classList.add("fail");


            renderRecommendations(result.recommended_actions || []);
            setBusy(false);
        }


        // Render validator recommendations as a safe text-only list.
        function renderRecommendations(actions) {
            recommendationList.replaceChildren();
            recommendationSection.hidden = actions.length === 0;


            actions.forEach((action) => {
                const item = document.createElement("li");
                item.textContent = action;
                recommendationList.appendChild(item);
            });
        }


        // Generate a fresh email through the complete LangGraph workflow.
        generateButton.addEventListener("click", async () => {
            clearError();


            if (!requestInput.value.trim()) {
                showError("Enter an email request first.");
                return;
            }


            setBusy(true);


            try {
                const result = await postJson("/api/generate-email", {
                    user_request: requestInput.value.trim()
                });
                renderResult(result);
            } catch (error) {
                setBusy(false);
                showError(error.message);
            }
        });


        // Validate the currently generated email independently of regeneration.
        validateButton.addEventListener("click", async () => {
            clearError();


            if (!latestResult) {
                showError("Generate an email before validating it.");
                return;
            }


            setBusy(true);


            try {
                const result = await postJson("/api/validate-email", {
                    user_request: requestInput.value.trim(),
                    generated_email: latestResult.generated_email
                });


                latestResult.validation_status = result.validation_status;
                latestResult.recommended_actions = result.recommended_actions;
                renderResult(latestResult);
            } catch (error) {
                setBusy(false);
                showError(error.message);
            }
        });


        // Regenerate the current email using optional feedback and saved recommendations.
        regenerateButton.addEventListener("click", async () => {
            clearError();


            if (!latestResult) {
                showError("Generate an email before regenerating it.");
                return;
            }


            setBusy(true);


            try {
                const result = await postJson("/api/regenerate-email", {
                    user_request: requestInput.value.trim(),
                    generated_email: latestResult.generated_email,
                    user_feedback: feedbackInput.value.trim()
                });
                renderResult(result);
            } catch (error) {
                setBusy(false);
                showError(error.message);
            }
        });


        // Reset every input, result, status, and recommendation in the demo.
        clearButton.addEventListener("click", () => {
            latestResult = null;
            requestInput.value = "";
            feedbackInput.value = "";
            emailOutput.innerHTML = '<div class="placeholder">Enter a request and generate an email to begin.</div>';
            statusBadge.textContent = "Not validated";
            statusBadge.className = "badge";
            retryCount.textContent = "Retries: 0";
            recommendationList.replaceChildren();
            recommendationSection.hidden = true;
            clearError();
            validateButton.disabled = true;
            regenerateButton.disabled = true;
        });
    </script>
</body>
</html>
"""




def get_demo_page() -> HTMLResponse:
    """Create an HTML response containing the complete browser demo."""


    # Return the page with FastAPI's HTML media type.
    return HTMLResponse(content=DEMO_HTML)






