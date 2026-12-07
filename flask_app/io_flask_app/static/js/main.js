// https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API

async function getApiData() {
    const url = "http://127.0.0.1:8080/api/health-check";
    try {
        const response = await fetch(url, {method: "POST"});
        if (!response.ok) {
            throw new Error(`Response status: ${response.status}`);
        }

        const result = await response.json();
        console.log(result);
    } catch (error) {
        console.error(error.message);
    }
}
