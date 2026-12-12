const input = document.getElementById("englishInput");
const output = document.getElementById("translation");
const count = document.getElementById("count");
const status = document.getElementById("status");

const correction = document.getElementById("correction");
const correctVersion = document.getElementById("correctVersion");

input.addEventListener("input", () => {
    count.textContent = input.value.length;
});

async function askAI(mode) {
    const text = input.value.trim();

    if (!text) {
        status.textContent = "Avval inglizcha matn kiriting!";
        return;
    }

    status.textContent = "🧠 Ulug‘bek.ai matnni tahlil qilmoqda...";

    try {
        const response = await fetch("/api/translate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                mode: mode
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Server xatosi");
        }

        if (mode === "translate") {
            output.textContent = data.translation;
            correction.textContent = data.explanation;
            correctVersion.textContent =
                "To‘g‘ri variant: " + data.corrected;
        } else {
            correction.textContent = data.explanation;
            correctVersion.textContent =
                "To‘g‘ri variant: " + data.corrected;
        }

        status.textContent = "✓ Tayyor!";

    } catch (error) {
        status.textContent =
            "Xatolik: " + error.message;
    }
}

document.getElementById("translateBtn")
    .addEventListener("click", () => askAI("translate"));

document.getElementById("explainBtn")
    .addEventListener("click", () => askAI("check"));

document.getElementById("clearBtn")
    .addEventListener("click", () => {
        input.value = "";
        output.textContent = "Tarjima shu yerda paydo bo‘ladi...";
        correction.textContent = "Matn yozing va AI tekshirish tugmasini bosing.";
        correctVersion.textContent = "";
        count.textContent = "0";
        status.textContent = "";
    });

// Inglizcha talaffuz
function speak(text, lang) {
    if (!text.trim()) {
        status.textContent = "Avval matn kiriting!";
        return;
    }

    speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = lang;
    utterance.rate = 0.8;

    speechSynthesis.speak(utterance);
}

document.getElementById("speakInput")
    .addEventListener("click", () => {
        speak(input.value, "en-US");
    });

document.getElementById("speakOutput")
    .addEventListener("click", () => {
        speak(output.textContent, "uz-UZ");
    });

// Ovoz orqali yozish
document.getElementById("micBtn")
    .addEventListener("click", () => {

        const SpeechRecognition =
            window.SpeechRecognition ||
            window.webkitSpeechRecognition;

        if (!SpeechRecognition) {
            status.textContent =
                "Brauzeringiz ovozli kiritishni qo‘llab-quvvatlamaydi.";
            return;
        }

        const recognition = new SpeechRecognition();
        recognition.lang = "en-US";
        recognition.interimResults = false;

        recognition.onresult = (event) => {
            input.value = event.results[0][0].transcript;
            count.textContent = input.value.length;
        };

        recognition.onerror = () => {
            status.textContent = "Mikrofon ishlamadi.";
        };

        recognition.start();
    });

// Tayyor jumlalar
document.querySelectorAll(".suggestion").forEach(button => {
    button.addEventListener("click", () => {
        input.value = button.textContent;
        count.textContent = input.value.length;
    });
});

// Nusxa olish
document.getElementById("copyBtn")
    .addEventListener("click", async () => {
        try {
            await navigator.clipboard.writeText(output.textContent);
            status.textContent = "✓ Tarjima nusxalandi!";
        } catch {
            status.textContent = "Nusxa olish uchun saytga ruxsat bering.";
        }
    });

// Rang rejimi
document.getElementById("themeBtn")
    .addEventListener("click", () => {
        document.body.classList.toggle("light-mode");
    });