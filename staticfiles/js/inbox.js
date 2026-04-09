document.addEventListener("DOMContentLoaded", function () {
    document.addEventListener("click", function () {
        readEmails();
    });
});

function readEmails() {
    let emails = document.querySelectorAll(".email");
    let delay = 0; // Start with no delay

    emails.forEach((email, index) => {
        let sender = email.querySelector("p:nth-child(1)").innerText;
        let subject = email.querySelector("p:nth-child(2)").innerText;
        let snippet = email.querySelector("p:nth-child(3)").innerText;

        setTimeout(() => {
            responsiveVoice.speak(`Email ${index + 1}. ${sender}. ${subject}. ${snippet}.`, "UK English Female");
        }, delay);

        delay += 9000; // Adjust delay to prevent overlapping speech
    });
}
