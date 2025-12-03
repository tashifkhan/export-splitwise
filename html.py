html_content = """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Export Splitwise Data</title>
    <meta name="description" content="Export your Splitwise data easily">
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        border: "var(--border)",
                        input: "var(--input)",
                        ring: "var(--ring)",
                        background: "var(--background)",
                        foreground: "var(--foreground)",
                        primary: {
                            DEFAULT: "var(--primary)",
                            foreground: "var(--primary-foreground)",
                        },
                        secondary: {
                            DEFAULT: "var(--secondary)",
                            foreground: "var(--secondary-foreground)",
                        },
                        destructive: {
                            DEFAULT: "var(--destructive)",
                            foreground: "var(--destructive-foreground)",
                        },
                        muted: {
                            DEFAULT: "var(--muted)",
                            foreground: "var(--muted-foreground)",
                        },
                        accent: {
                            DEFAULT: "var(--accent)",
                            foreground: "var(--accent-foreground)",
                        },
                        popover: {
                            DEFAULT: "var(--popover)",
                            foreground: "var(--popover-foreground)",
                        },
                        card: {
                            DEFAULT: "var(--card)",
                            foreground: "var(--card-foreground)",
                        },
                    },
                    borderRadius: {
                        lg: "var(--radius)",
                        md: "calc(var(--radius) - 2px)",
                        sm: "calc(var(--radius) - 4px)",
                    },
                },
            },
        }
    </script>
    <style>
        @layer base {
            :root {
                --background: #f8f7fa;
                --foreground: #3d3c4f;
                --card: #ffffff;
                --card-foreground: #3d3c4f;
                --popover: #ffffff;
                --popover-foreground: #3d3c4f;
                --primary: #8a79ab;
                --primary-foreground: #f8f7fa;
                --secondary: #dfd9ec;
                --secondary-foreground: #3d3c4f;
                --muted: #dcd9e3;
                --muted-foreground: #6b6880;
                --accent: #e6a5b8;
                --accent-foreground: #4b2e36;
                --destructive: #d95c5c;
                --destructive-foreground: #f8f7fa;
                --border: #cec9d9;
                --input: #eae7f0;
                --ring: #8a79ab;
                --radius: 0.5rem;
            }

            .dark {
                --background: #1a1823;
                --foreground: #e0ddef;
                --card: #232030;
                --card-foreground: #e0ddef;
                --popover: #232030;
                --popover-foreground: #e0ddef;
                --primary: #a995c9;
                --primary-foreground: #1a1823;
                --secondary: #5a5370;
                --secondary-foreground: #e0ddef;
                --muted: #242031;
                --muted-foreground: #a09aad;
                --accent: #372e3f;
                --accent-foreground: #f2b8c6;
                --destructive: #e57373;
                --destructive-foreground: #1a1823;
                --border: #302c40;
                --input: #2a273a;
                --ring: #a995c9;
            }
        }
        
        body {
            font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;
        }
    </style>
</head>
<body class="min-h-screen bg-background text-foreground flex flex-col items-center justify-center p-4 selection:bg-primary selection:text-primary-foreground">
    <main class="w-full max-w-lg space-y-8 my-10">
        <div class="text-center space-y-2">
            <h1 class="text-4xl font-bold tracking-tight text-primary">
                Splitwise Export
            </h1>
            <p class="text-muted-foreground">
                Securely download your transaction data
            </p>
        </div>

        <div class="bg-card text-card-foreground rounded-xl border border-border shadow-sm p-6 space-y-6">
            <div class="space-y-2">
                <label for="apiKeyInput" class="text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70">
                    API Key
                </label>
                <input
                    id="apiKeyInput"
                    type="text"
                    placeholder="Enter your Splitwise API key"
                    class="flex h-10 w-full rounded-md border border-input bg-input px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 transition-all"
                />
            </div>
            
            <button
                id="downloadBtn"
                class="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 bg-primary text-primary-foreground hover:bg-primary/90 h-10 px-4 py-2 w-full shadow-sm"
            >
                Download Data
            </button>
            
            <p id="errorMessage" class="text-destructive text-sm text-center hidden font-medium flex items-center justify-center gap-2">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-alert-circle"><circle cx="12" cy="12" r="10"/><line x1="12" x2="12" y1="8" y2="12"/><line x1="12" x2="12.01" y1="16" y2="16"/></svg>
                <span>Error message placeholder</span>
            </p>
        </div>

        <div class="bg-card text-card-foreground rounded-xl border border-border shadow-sm p-6 space-y-4">
            <h3 class="font-semibold leading-none tracking-tight">How to get your API key</h3>
            <ol class="space-y-4 text-sm text-muted-foreground list-decimal list-inside">
                <li class="pl-2">
                    Go to the apps registration page:
                    <a
                        href="https://secure.splitwise.com/apps/new"
                        target="_blank"
                        class="text-primary hover:underline underline-offset-4 font-medium block mt-1 ml-4"
                    >
                        secure.splitwise.com/apps/new
                    </a>
                </li>
                <li class="pl-2">
                    Enter <span class="text-foreground font-medium">"Export data"</span> as the Application name.
                </li>
                <li class="pl-2">
                    Enter <span class="text-foreground font-medium">"Export data from Splitwise"</span> as the Description.
                </li>
                <li class="pl-2">
                    Enter <span class="text-foreground font-medium">"https://www.splitwise.com/"</span> as the Homepage URL.
                </li>
                <li class="pl-2">
                    Accept the terms and click <span class="text-foreground font-medium">"Register and get API key"</span>.
                </li>
                <li class="pl-2">
                    Copy the generated API key and paste it above.
                </li>
            </ol>
        </div>

        <div class="text-center text-sm text-muted-foreground max-w-xs mx-auto">
            <p>
                We don't store your data or API keys. 
                <a
                    href="https://github.com/tashifkhan/export-splitwise"
                    target="_blank"
                    class="text-primary hover:underline underline-offset-4"
                >
                    View source on GitHub
                </a>
            </p>
        </div>
    </main>

    <script>
        const apiKeyInput = document.getElementById('apiKeyInput');
        const downloadBtn = document.getElementById('downloadBtn');
        const errorMessage = document.getElementById('errorMessage');
        const errorText = errorMessage.querySelector('span');

        async function downloadData() {
            const apiKey = apiKeyInput.value;
            
            if (!apiKey) {
                errorText.textContent = "API key is required.";
                errorMessage.classList.remove('hidden');
                apiKeyInput.classList.add('border-destructive', 'focus-visible:ring-destructive');
                return;
            }

            // Reset error state
            errorMessage.classList.add('hidden');
            apiKeyInput.classList.remove('border-destructive', 'focus-visible:ring-destructive');

            // Set loading state
            downloadBtn.disabled = true;
            downloadBtn.innerHTML = `
                <svg class="animate-spin -ml-1 mr-3 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Downloading...
            `;

            try {
                const response = await fetch('/api/download', {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                    },
                    body: JSON.stringify({ apiKey }),
                });

                if (response.ok) {
                    const data = await response.json();

                    // Generate current date and time
                    const today = new Date();
                    const year = today.getFullYear();
                    const month = String(today.getMonth() + 1).padStart(2, '0');
                    const day = String(today.getDate()).padStart(2, '0');
                    const hours = String(today.getHours()).padStart(2, '0');
                    const minutes = String(today.getMinutes()).padStart(2, '0');
                    const seconds = String(today.getSeconds()).padStart(2, '0');
                    const formattedDateTime = `${year}-${month}-${day}_${hours}-${minutes}-${seconds}`;

                    // Create filename
                    const filename = `splitwise_data_${formattedDateTime}.json`;

                    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(data));
                    const downloadAnchorNode = document.createElement("a");
                    downloadAnchorNode.setAttribute("href", dataStr);
                    downloadAnchorNode.setAttribute("download", filename);
                    document.body.appendChild(downloadAnchorNode);
                    downloadAnchorNode.click();
                    downloadAnchorNode.remove();
                } else {
                    errorText.textContent = "Failed to fetch data. Please check your API key.";
                    errorMessage.classList.remove('hidden');
                }
            } catch (error) {
                console.error("Error:", error);
                errorText.textContent = "An error occurred. Please try again.";
                errorMessage.classList.remove('hidden');
            } finally {
                // Reset loading state
                downloadBtn.disabled = false;
                downloadBtn.textContent = "Download Data";
            }
        }

        downloadBtn.addEventListener('click', downloadData);
        
        // Clear error on input
        apiKeyInput.addEventListener('input', () => {
            if (!errorMessage.classList.contains('hidden')) {
                errorMessage.classList.add('hidden');
                apiKeyInput.classList.remove('border-destructive', 'focus-visible:ring-destructive');
            }
        });
    </script>
</body>
</html>
"""
