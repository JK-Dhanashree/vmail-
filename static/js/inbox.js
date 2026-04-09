


document.addEventListener("DOMContentLoaded", function () {
    let emails = document.querySelectorAll(".email");

    emails.forEach((email, index) => {
        email.addEventListener("click", function () {
            let sender = email.querySelector("p:nth-child(1)").innerText;
            let subject = email.querySelector("p:nth-child(2)").innerText;
            let snippet = email.querySelector("p:nth-child(3)").innerText;

            // Read the email when clicked
            responsiveVoice.speak(
                `Email ${index + 1}. ${sender}. ${subject}. ${snippet}.`,
                "UK English Female",
                {
                    onend: function () {
                        // If last email, redirect to menu
                        if (index === emails.length - 1) {
                            responsiveVoice.speak("Returning to menu.", "UK English Female", {
                                onend: function () {
                                    window.location.href = "/menu/";
                                }
                            });
                        }
                    }
                }
            );
        });
    });
});
