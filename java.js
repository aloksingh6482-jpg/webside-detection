document.querySelector(".analyze").addEventListener("click", () => {
    const domain = document.querySelector("input").value;
    if (domain === "") {
        alert("Please enter a domain name");
    } else {
        alert("Scanning started for: " + domain);
    }
});