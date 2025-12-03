html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Export Splitwise data</title>
    <meta name="description" content="Export Splitwise data">
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        :root {
            --foreground-rgb: 255, 255, 255;
            --background-start-rgb: 0, 0, 0;
            --background-end-rgb: 0, 0, 0;
        }
        body {
            color: rgb(var(--foreground-rgb));
            background: linear-gradient(
                to bottom,
                transparent,
                rgb(var(--background-end-rgb))
            )
            rgb(var(--background-start-rgb));
            font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
        }
    </style>
</head>
<body>
    <main class="flex min-h-screen flex-col items-center gap-8 p-4 lg:p-24 mt-10">
        <h1 class="text-2xl text-center">
            Export data from <span class="text-green-400">Splitwise</span>
        </h1>
        <div class="flex flex-col justify-center gap-8">
            <input
                id="apiKeyInput"
                type="text"
                placeholder="Splitwise API key"
                class="p-1 rounded-md bg-gray-700 px-2 text-white"
            />
            <button
                id="downloadBtn"
                class="bg-green-400 p-1 rounded-md text-black disabled:opacity-50 disabled:cursor-not-allowed"
            >
                Download Data
            </button>
            <p id="errorMessage" class="text-red-500 text-center hidden"></p>
        </div>

        <div class="flex flex-col gap-4 bg-slate-900 p-4 w-full lg:max-w-[500px] rounded-md">
            <div class="">How to get API key</div>
            <ol class="list-disc list-inside flex flex-col gap-4">
                <li>
                    Go to Apps link:
                    <a
                        href="https://secure.splitwise.com/apps/new"
                        target="_blank"
                        class="text-green-400 bg-green-900 bg-opacity-50 px-2 py-0.5 rounded"
                    >
                        secure.splitwise.com/apps/new
                    </a>
                </li>
                <li>
                    Enter <span class="text-green-400">Application name</span> as
                    "Export data"
                </li>
                <li>
                    Enter <span class="text-green-400">Description</span> as
                    "Export data from Splitwise"
                </li>
                <li>
                    Enter <span class="text-green-400">Homepage URL</span> as
                    "https://www.splitwise.com/"
                </li>
                <li>
                    Accept terms and click
                    <span class="text-green-400">Register and get API key</span>
                </li>
                <li>
                    Now under API keys section, click on
                    <span class="text-green-400">Create API key</span>
                </li>
                <li>
                    Copy the key and paste it in the input above and click download
                </li>
            </ol>
        </div>
        <div class="text-xl">
            We don't store your data or api keys. It's only used to export
            data from Splitwise. You can check the code on
            <a
                href="https://github.com/tashifkhan/export-splitwise"
                target="_blank"
                class="text-green-400"
            >
                GitHub
            </a>
        </div>
    </main>

    <script>
        const apiKeyInput = document.getElementById('apiKeyInput');
        const downloadBtn = document.getElementById('downloadBtn');
        const errorMessage = document.getElementById('errorMessage');

        async function downloadData() {
            const apiKey = apiKeyInput.value;
            
            if (!apiKey) {
                errorMessage.textContent = "API key is required.";
                errorMessage.classList.remove('hidden');
                return;
            }

            // Set loading state
            downloadBtn.disabled = true;
            downloadBtn.textContent = "Downloading...";
            errorMessage.classList.add('hidden');
            errorMessage.textContent = "";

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
                    errorMessage.textContent = "Failed to fetch data. Please try again.";
                    errorMessage.classList.remove('hidden');
                    console.log("Error fetching data");
                }
            } catch (error) {
                console.error("Error:", error);
                errorMessage.textContent = "An error occurred. Please try again.";
                errorMessage.classList.remove('hidden');
            } finally {
                // Reset loading state
                downloadBtn.disabled = false;
                downloadBtn.textContent = "Download Data";
            }
        }

        downloadBtn.addEventListener('click', downloadData);
    </script>
</body>
</html>
"""
