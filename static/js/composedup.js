// document.addEventListener("DOMContentLoaded", function () {
//     const startButton = document.getElementById("start-recording");
//     const recipientInput = document.getElementById("recipient");
//     const subjectInput = document.getElementById("subject");
//     const bodyInput = document.getElementById("body");
//     const statusMessage = document.getElementById("status-message");
//     recognition.onresult = function (event) {
//         const transcript = event.results[0][0].transcript.trim().toLowerCase();
//         statusMessage.textContent = `Recognized: ${transcript}`;
    
//         // Check if the transcript contains keywords
//         if (transcript.includes("recipient") || transcript.includes("email")) {
//             const email = transcript.replace(/recipient|email/g, "").trim();
//             if (!validateEmail(email)) {
//                 statusMessage.textContent = "Invalid email address. Please try again.";
//                 recognition.start(); // Retry
//                 return;
//             }
//             recipientInput.value = email;
//             currentField = "subject";
//             statusMessage.textContent = "Listening for subject...";
//             recognition.start(); // Start listening for subject
//         } else if (transcript.includes("subject")) {
//             const subject = transcript.replace("subject", "").trim();
//             subjectInput.value = subject;
//             currentField = "body";
//             statusMessage.textContent = "Listening for body...";
//             recognition.start(); // Start listening for body
//         } else if (transcript.includes("body")) {
//             const body = transcript.replace("body", "").trim();
//             bodyInput.value = body;
//             statusMessage.textContent = "Voice input complete.";
//         } else {
//             statusMessage.textContent = "Could not recognize field. Please try again.";
//             recognition.start(); // Retry
//         }
//     };
//     // const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
//     recognition.continuous = false;
//     recognition.interimResults = false;
//     recognition.lang = "en-US";

//     let currentField = null; // Track which field is being populated

//     // Email validation function
//     function validateEmail(email) {
//         const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
//         return regex.test(email);
//     }

//     startButton.addEventListener("click", function () {
//         currentField = "recipient"; // Start with recipient
//         statusMessage.textContent = "Listening for recipient...";
//         recognition.start();
//     });

//     recognition.onresult = function (event) {
//         const transcript = event.results[0][0].transcript.trim().toLowerCase();
//         statusMessage.textContent = `Recognized: ${transcript}`;

//         switch (currentField) {
//             case "recipient":
//                 // Validate the email address
//                 if (!validateEmail(transcript)) {
//                     statusMessage.textContent = "Invalid email address. Please try again.";
//                     recognition.start(); // Retry
//                     return;
//                 }
//                 recipientInput.value = transcript;
//                 currentField = "subject";
//                 statusMessage.textContent = "Listening for subject...";
//                 recognition.start(); // Start listening for subject
//                 break;

//             case "subject":
//                 subjectInput.value = transcript;
//                 currentField = "body";
//                 statusMessage.textContent = "Listening for body...";
//                 recognition.start(); // Start listening for body
//                 break;

//             case "body":
//                 bodyInput.value = transcript;
//                 statusMessage.textContent = "Voice input complete.";
//                 break;

//             default:
//                 statusMessage.textContent = "Error: Invalid field.";
//                 break;
//         }
//     };

//     recognition.onerror = function (event) {
//         statusMessage.textContent = `Error: ${event.error}`;
//     };

//     recognition.onend = function () {
//         if (currentField !== "body") {
//             statusMessage.textContent = "Voice input interrupted. Please try again.";
//         }
//     };
// });



// document.addEventListener("DOMContentLoaded", function () {
//     const recipientInput = document.getElementById("recipient");
//     const subjectInput = document.getElementById("subject");
//     const bodyInput = document.getElementById("body");
//     const sendButton = document.getElementById("send-email");
//     const statusMessage = document.getElementById("status-message");

//     // Speech Recognition setup
//     let SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
//     let recognition = new SpeechRecognition();
//     recognition.continuous = false;
//     recognition.interimResults = false;
//     recognition.lang = "en-US";

//     let step = 0;
//     let recipient = "", subject = "", body = "";

//     // Speech Synthesis (Voice Output)
//     function speak(text, callback) {
//         let utterance = new SpeechSynthesisUtterance(text);
//         utterance.onend = function () {
//             if (callback) callback();
//         };
//         window.speechSynthesis.speak(utterance);
//     }

//     // Start Listening
//     function startListening() {
//         recognition.start();
//     }

//     recognition.onresult = function (event) {
//         let transcript = event.results[0][0].transcript.trim();
//         statusMessage.textContent = `You said: ${transcript}`;

//         if (step === 1) {
//             recipient = transcript.replace(/\s+/g, "").toLowerCase();
//             recipientInput.value = recipient;
//             speak("Now say the subject of your email.", startListening);
//             step = 2;
//         } else if (step === 2) {
//             subject = transcript;
//             subjectInput.value = subject;
//             speak("Now say the body of your email.", startListening);
//             step = 3;
//         } else if (step === 3) {
//             body = transcript;
//             bodyInput.value = body;
//             speak(`You said: Recipient: ${recipient}. Subject: ${subject}. Body: ${body}. Do you want to send? Say Yes or No.`, startListening);
//             step = 4;
//         } else if (step === 4) {
//             if (transcript.toLowerCase() === "yes") {
//                 speak("Sending email now.");
//                 sendButton.click();
//             } else {
//                 speak("Email not sent.");
//             }
//         }
//     };

//     recognition.onerror = function (event) {
//         statusMessage.textContent = `Error: ${event.error}`;
//         speak("I couldn't hear you. Please try again.");
//     };

//     // Button to Start Voice Input (Required for speechSynthesis to Work)
//     const startButton = document.createElement("button");
//     startButton.textContent = "Start Voice Input";
//     startButton.style.display = "block";
//     startButton.style.margin = "20px auto";
//     document.body.prepend(startButton);

//     startButton.addEventListener("click", function () {
//         speak("Compose your email. Say the recipient's email address.", function () {
//             step = 1;
//             startListening();
//         });
//     });
// });


// document.addEventListener("DOMContentLoaded", function () {
//     const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
//     recognition.continuous = false;
//     recognition.lang = "en-US";

//     function speak(text, callback) {
//         const utterance = new SpeechSynthesisUtterance(text);
//         utterance.onend = function () {
//             if (callback) callback();
//         };
//         setTimeout(() => {
//             window.speechSynthesis.speak(utterance);
//         }, 500);  // Small delay to ensure speech works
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
//         email = email.replace(/atgamil\.com|at gamil\.com|atgmail\.com/, "@gmail.com");
//         if (!email.includes("@gmail.com")) {
//             email += "@gmail.com";
//         }
//         return email;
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
//                                 speak(`You said. Recipient: ${recipient}. Subject: ${subject}. Body: ${body}. Say Yes to send, No to cancel.`, function () {
//                                     startListening(function (confirmation) {
//                                         if (confirmation.toLowerCase() === "yes") {
//                                             document.getElementById("emailForm").submit();
//                                         } else {
//                                             speak("Email not sent.");
//                                         }
//                                     });
//                                 });
//                             });
//                         });
//                     });
//                 });
//             });
//         });
//     }

//     // ✅ Wait for user interaction before starting voice (Fix for Chrome)
//     document.body.addEventListener("click", function () {
//         if (!window.voiceStarted) {
//             window.voiceStarted = true;
//             composeEmail();
//         }
//     });

//     // Show an instruction message
//     alert("Click anywhere to start voice input");
// });



// document.addEventListener("DOMContentLoaded", function () {
//     const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
//     recognition.continuous = false;
//     recognition.lang = "en-US";

//     function speak(text, callback) {
//         const utterance = new SpeechSynthesisUtterance(text);
//         utterance.onend = function () {
//             if (callback) callback();
//         };
//         setTimeout(() => {
//             window.speechSynthesis.speak(utterance);
//         }, 500);  // Small delay to ensure speech works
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
//         email = email.replace(/atgamil\.com|at gamil\.com|atgmail\.com/, "@gmail.com");
//         if (!email.includes("@gmail.com")) {
//             email += "@gmail.com";
//         }
//         return email;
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
//                                 speak(`You said. Recipient: ${recipient}. Subject: ${subject}. Body: ${body}. Say Yes to send, No to cancel.`, function () {
//                                     startListening(function (confirmation) {
//                                         confirmation = confirmation.toLowerCase().trim();
//                                         if (confirmation == "yes") {
//                                             speak("Sending email now.", function () {
//                                                 document.getElementById("sendButton").click(); // ✅ Click button instead of form submit
//                                             });
//                                         } else {
//                                             speak("Email not sent.");
//                                         }
//                                     });
//                                 });
//                             });
//                         });
//                     });
//                 });
//             });
//         });
//     }

//     // ✅ Start listening after user clicks
//     document.body.addEventListener("click", function () {
//         if (!window.voiceStarted) {
//             window.voiceStarted = true;
//             composeEmail();
//         }
//     });

//     alert("Click anywhere to start voice input");
// });

document.addEventListener("DOMContentLoaded", function () {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.continuous = false;
    recognition.lang = "en-US";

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
        email = email.replace(/atgamil\.com|at gamil\.com|atgmail\.com/, "@gmail.com");
        if (!email.includes("@gmail.com")) {
            email += "@gmail.com";
        }
        return email;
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
                                speak("Press Enter to send email.", function () {
                                    document.addEventListener("keydown", function (event) {
                                        if (event.key === "Enter") {
                                            speak("Sending email now.", function () {
                                                document.getElementById("sendButton").click(); // ✅ Click button to send email
                                            });
                                        }
                                    });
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
