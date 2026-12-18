
const donationForm = document.getElementById("donation-enquiry-form");

if (donationForm) {
    donationForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const result = document.getElementById("donation-result");
        const button = document.getElementById("donation-submit");

        const formData = new FormData(donationForm);
        const amountValue = formData.get("amount");

        const payload = {
            name: formData.get("name").trim(),
            contact: formData.get("contact").trim(),
            amount: amountValue ? Number(amountValue) : null,
            purpose: formData.get("purpose")
        };

        button.disabled = true;
        button.textContent = "Sending...";
        result.textContent = "";

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/api/donation-enquiry",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(payload)
                }
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail || "Could not send enquiry."
                );
            }

            result.textContent =
                "Thank you! Your enquiry has been sent successfully.";

            donationForm.reset();

        } catch (error) {
            console.error("Donation enquiry error:", error);

            result.textContent =
                error.message || "Something went wrong. Please try again.";

        } finally {
            button.disabled = false;
            button.textContent = "Submit enquiry";
        }
    });
}
