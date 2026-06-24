class EmailTool {
    async sendEmail(templateType, templateParams) {
        try {
            const serviceId = process.env.EMAILJS_SERVICE_ID;
            
            let templateId;
            if (templateType === "attendance") {
                templateId = process.env.EMAILJS_TEMPLATE_ATTENDANCE;
            } else if (templateType === "task") {
                templateId = process.env.EMAILJS_TEMPLATE_TASK;
            } else {
                throw new Error("Invalid template type. Use 'attendance' or 'task'.");
            }

            const publicKey = process.env.EMAILJS_PUBLIC_KEY;
            const privateKey = process.env.EMAILJS_PRIVATE_KEY;

            const response = await fetch("https://api.emailjs.com/api/v1.0/email/send", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    service_id: serviceId,
                    template_id: templateId,
                    user_id: publicKey,
                    accessToken: privateKey,
                    template_params: templateParams
                })
            });

            if (!response.ok) {
                const errorText = await response.text();
                throw new Error(`EmailJS Error: ${errorText}`);
            }

            return { success: true, message: "Email sent successfully" };
        } catch (error) {
            console.log("Failed to send email:", error.message);
            return {
                success: false,
                message: "Failed to send email",
                error: error.message
            };
        }
    }
}

module.exports = new EmailTool();
