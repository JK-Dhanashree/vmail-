document.addEventListener("DOMContentLoaded", function () {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.continuous = false;
    recognition.lang = "en-US";
    recognition.onerror = (event) => console.error("Speech recognition error:", event.error);

    function speak(text, callback) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.onend = function () {
            if (callback) callback();
        };
        setTimeout(() => {
            window.speechSynthesis.speak(utterance);
        }, 500);
    }

    function startListening(callback) {
        recognition.onresult = function (event) {
            const speechResult = event.results[0][0].transcript.trim();
            callback(speechResult);
        };
        recognition.start();
    }

    function fixEmail(email) {
        email = email.replace(/\s+/g, "").toLowerCase();
        email = email.replace(/atgmail\.com|at gmail\.com|atgamil\.com|at gamil\.com/, "@gmail.com");
        if (!email.includes("@gmail.com")) {
            email += "@gmail.com";
        }
        return email;
    }

    // function sendEmail(recipient, subject, body) {
    //     fetch('compose/', {
    //         method: 'POST',
    //         headers: { 'Content-Type': 'application/json' },
    //         body: JSON.stringify({ recipient, subject, body })
    //     })
    //     .then(response => response.json())
    //     .then(data => {
    //         const message = data.success ? "Email sent successfully!" : "Failed to send email.";
    //         speak(message);
    //         document.getElementById("status-message").textContent = message;
    //     })
    //     .catch(error => {
    //         speak("Error sending email.");
    //         console.error("Error:", error);
    //         document.getElementById("status-message").textContent = "Error sending email.";
    //     });
    // }

    document.getElementById("sendButton").addEventListener("click", function (event) {
    event.preventDefault(); // Prevent default form submission

    let recipient = document.getElementById("recipient").value;
    let subject = document.getElementById("subject").value;
    let body = document.getElementById("body").value;
    let csrfToken = document.querySelector("[name=csrfmiddlewaretoken]").value;  // CSRF token

    fetch("/compose/", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded",
            "X-CSRFToken": csrfToken
        },
        body: new URLSearchParams({
            recipient: recipient,
            subject: subject,
            body: body
        })
    })
    .then(response => response.json())  // Ensure we parse JSON
    .then(data => {
        document.getElementById("status-message").innerText = data.message;
    })
    .catch(error => console.error("Fetch Error:", error));
});

    function composeEmail() {
        speak("Compose your email. Tell recipient address", function () {
            startListening(function (recipient) {
                recipient = fixEmail(recipient);
                document.getElementById("recipient").value = recipient;
                speak("Tell subject of email", function () {
                    startListening(function (subject) {
                        document.getElementById("subject").value = subject;
                        speak("Tell body of email", function () {
                            startListening(function (body) {
                                document.getElementById("body").value = body;
                                speak(`You said. Recipient: ${recipient}. Subject: ${subject}. Body: ${body}. Say 'Send' to confirm.`, function () {
                                    recognition.onresult = function (event) {
                                        const confirmSpeech = event.results[0][0].transcript.trim().toLowerCase();
                                        if (confirmSpeech === "send") {
                                            speak("Sending email now.");
                                            sendEmail(recipient, subject, body);
                                        } else {
                                            speak("Email not sent. You can modify it.");
                                        }
                                    };
                                    recognition.start();
                                });
                            });
                        });
                    });
                });
            });
        });
    }

    document.body.addEventListener("click", function () {
        if (!window.voiceStarted) {
            window.voiceStarted = true;
            composeEmail();
        }
    });

    alert("Click anywhere to start voice input");
});



// document.addEventListener("DOMContentLoaded", function () {
//     const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
//     recognition.continuous = false;
//     recognition.lang = "en-US";
//     recognition.onerror = (event) => console.error("Speech recognition error:", event.error);

//     function speak(text, callback) {
//         const utterance = new SpeechSynthesisUtterance(text);
//         utterance.onend = function () {
//             if (callback) callback();
//         };
//         setTimeout(() => {
//             window.speechSynthesis.speak(utterance);
//         }, 500);
//     }

//     function startListening(callback) {
//         recognition.onresult = function (event) {
//             const speechResult = event.results[0][0].transcript.trim();
//             callback(speechResult);
//         };
//         recognition.start();
//     }

//     function fixEmail(email) {
//         email = email.replace(/\s+/g, "").toLowerCase();
//         email = email.replace(/atgmail\.com|at gmail\.com|atgamil\.com|at gamil\.com/, "@gmail.com");
//         if (!email.includes("@gmail.com")) {
//             email += "@gmail.com";
//         }
//         return email;
//     }

//     function sendEmail(recipient, subject, body) {
//         fetch('/compose/', {
//             method: 'POST',
//             headers: { 'Content-Type': 'application/json' },
//             body: JSON.stringify({ recipient, subject, body })
//         })
//         .then(response => response.json())
//         .then(data => {
//             const message = data.status === "success" ? "Email sent successfully!" : `Failed to send email: ${data.message}`;
//             speak(message);
//             const statusMessageElement = document.getElementById("status-message");
//             if (statusMessageElement) {
//                 statusMessageElement.textContent = message; // Ensure the element exists
//             }
//         })
//         .catch(error => {
//             speak("Error sending email.");
//             console.error("Error:", error);
//             const statusMessageElement = document.getElementById("status-message");
//             if (statusMessageElement) {
//                 statusMessageElement.textContent = "Error sending email."; // Ensure the element exists
//             }
//         });
//     }
//     function composeEmail() {
//         speak("Compose your email. Tell recipient address", function () {
//             startListening(function (recipient) {
//                 recipient = fixEmail(recipient);
//                 document.getElementById("recipient").value = recipient;
//                 speak("Tell subject of email", function () {
//                     startListening(function (subject) {
//                         document.getElementById("subject").value = subject;
//                         speak("Tell body of email", function () {
//                             startListening(function (body) {
//                                 document.getElementById("body").value = body;
//                                 speak(`You said. Recipient: ${recipient}. Subject: ${subject}. Body: ${body}. Say 'Send' to confirm.`, function () {
//                                     recognition.onresult = function (event) {
//                                         const confirmSpeech = event.results[0][0].transcript.trim().toLowerCase();
//                                         if (confirmSpeech === "send") {
//                                             speak("Sending email now.");
//                                             sendEmail(recipient, subject, body);
//                                         } else {
//                                             speak("Email not sent. You can modify it.");
//                                         }
//                                     };
//                                     recognition.start();
//                                 });
//                             });
//                         });
//                     });
//                 });
//             });
//         });
//     }

//     document.body.addEventListener("click", function () {
//         if (!window.voiceStarted) {
//             window.voiceStarted = true;
//             composeEmail();
//         }
//     });

//     alert("Click anywhere to start voice input");
// });