async function upload() {
    const fileInput = document.getElementById("audioFile");
    const mode = document.getElementById("mode").value;

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);
    formData.append("mode", mode);

    const response = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `
        <p>Original: ${data.original_duration}s</p>
        <p>New: ${data.new_duration}s</p>
        <p>Reduction: ${data.reduction_percent}%</p>
        <a href="${data.download_url}" target="_blank">Download</a>
    `;
}
