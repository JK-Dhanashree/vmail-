document.addEventListener("DOMContentLoaded", function () {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.continuous = false;
    recognition.lang = "en-US";
    recognition.onerror = (event) => console.error("❌ Speech recognition error:", event.error);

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
            console.log("🎤 Recognized:", speechResult);
            callback(speechResult);
        };
        recognition.start();
    }

    function fixEmail(email) {
        email = email.replace(/\s+/g, "").toLowerCase();
        email = email.replace(/atgmail\.com|at gmail\.com|atgamil\.com|at gamil\.com|atgmai\.com/, "@gmail.com");
        if (!email.includes("@gmail.com")) {
            email += "@gmail.com";
        }
        console.log("📩 Fixed email:", email);
        return email;
    }
    function sendEmail(recipient, subject, body) {
        let csrfToken = document.querySelector("[name=csrfmiddlewaretoken]")?.value; // Get CSRF token
        if (!csrfToken) {
            console.error("❌ CSRF Token not found!");
            return;
        }
        console.log(body,recipient,subject)
        fetch('/compose/', {
            method: 'POST',
            headers: { 
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken  // Include CSRF token
            },
            body: JSON.stringify({ recipient, subject, body })
        })
        .then(response => response.json())
        .then(data => {
            if (data.status === "success") {
                speak("Email sent successfully!");
                document.getElementById("status-message").textContent = "✅ Email sent successfully!";
            } else {
                speak("Failed to send email.");
                document.getElementById("status-message").textContent = "❌ Failed to send email.";
            }
        })
        .catch(error => {
            speak("Error sending email.");
            console.error("❌ Error:", error);
            document.getElementById("status-message").textContent = "⚠️ Error sending email.";
        });
    }
    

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
                                    startListening(function (confirmSpeech) {
                                        confirmSpeech = confirmSpeech.toLowerCase();
                                        if (confirmSpeech.includes("send")) {
                                            speak("Sending email now.");
                                            sendEmail(recipient, subject, body);
                                        } else {
                                            speak("Email not sent. You can modify it.");
                                        }
                                    });
                                });
                            });
                        });
                    });
                });
            });
        });

        
        // Call finishCompose() after composing an email
        
    }

    

    document.body.addEventListener("click", function () {
        if (!window.voiceStarted) {
            window.voiceStarted = true;
            composeEmail();
        }
    });
    

    alert("Click anywhere to start voice input");
});
