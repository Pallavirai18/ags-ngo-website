const contactForm = document.querySelector("#contactForm");

if (contactForm) {
  contactForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const result = document.querySelector("#contactResult");
    const submitButton = contactForm.querySelector('button[type="submit"]');
    const originalText = submitButton.textContent;
    const payload = Object.fromEntries(new FormData(contactForm).entries());

    result.textContent = "Sending your message...";
    submitButton.disabled = true;
    submitButton.textContent = "Sending...";

    try {
      const response = await fetch(`${window.AGS_API_BASE || ""}/api/contact`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      const data = await response.json();

      if (!response.ok) {
        const detail = Array.isArray(data.detail)
          ? data.detail.map((item) => item.msg).join(", ")
          : data.detail || "Please check your details and try again.";
        throw new Error(detail);
      }

      result.textContent = "Thank you! Your message has been received.";
      contactForm.reset();
    } catch (error) {
      result.textContent = error.message.includes("Failed to fetch")
        ? "Unable to connect to the server. Please make sure the backend is running."
        : error.message;
    } finally {
      submitButton.disabled = false;
      submitButton.textContent = originalText;
    }
  });
}
