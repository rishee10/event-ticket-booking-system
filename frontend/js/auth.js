
function showMessage(message, type = "error") {
    const messageDiv = document.getElementById("message");

    messageDiv.innerHTML = "";

    const paragraph = document.createElement("p");
    paragraph.className = `message ${type}-message`;
    paragraph.textContent = message;

    messageDiv.appendChild(paragraph);
}


const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const username = document.getElementById("username").value;
        const password = document.getElementById("password").value;

        try {
            const response = await apiRequest(API_ENDPOINTS.login, {
                method: "POST",
                body: JSON.stringify({ username, password })
            });

            localStorage.setItem("access_token", response.access);
            localStorage.setItem("refresh_token", response.refresh);

            showMessage("Login successful!", "success");

            setTimeout(() => {
                window.location.href = "index.html";
            }, 700);

        } catch (error) {
            showMessage(error.message);
        }
    });
}


const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const username = document.getElementById("username").value;
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const confirm_password =
            document.getElementById("confirmPassword").value;

        if (password !== confirm_password) {
            showMessage("Passwords do not match.");
            return;
        }

        try {
            await apiRequest(API_ENDPOINTS.register, {
                method: "POST",
                body: JSON.stringify({
                    username,
                    email,
                    password,
                    confirm_password
                })
            });

            showMessage(
                "Registration successful! Please login.",
                "success"
            );

            registerForm.reset();

            setTimeout(() => {
                window.location.href = "login.html";
            }, 1200);

        } catch (error) {
            showMessage(error.message);
        }
    });
}
