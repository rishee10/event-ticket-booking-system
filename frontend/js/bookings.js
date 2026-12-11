
const bookingsContainer = document.getElementById("bookingsContainer");
const bookingMessage = document.getElementById("message");


// Display messages safely
function showBookingMessage(message, type = "error") {
    bookingMessage.innerHTML = "";

    const paragraph = document.createElement("p");
    paragraph.className = `message ${type}-message`;
    paragraph.textContent = message;

    bookingMessage.appendChild(paragraph);
}


// Logout
document.getElementById("logoutLink").addEventListener("click", (event) => {
    event.preventDefault();

    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");

    window.location.href = "login.html";
});


// Load user's bookings
async function loadMyBookings() {
    if (!getAccessToken()) {
        window.location.href = "login.html";
        return;
    }

    bookingsContainer.innerHTML = "<p>Loading your bookings...</p>";

    try {
        const bookings = await apiRequest(API_ENDPOINTS.myBookings);

        displayBookings(bookings);

    } catch (error) {
        bookingsContainer.innerHTML = "";
        showBookingMessage(error.message);
    }
}


// Display bookings
function displayBookings(bookings) {
    bookingsContainer.innerHTML = "";

    if (!bookings.length) {
        bookingsContainer.innerHTML =
            '<p class="empty-message">You have not booked any events yet.</p>';
        return;
    }

    bookings.forEach((booking) => {
        const card = document.createElement("article");
        card.className = "booking-card";

        const heading = document.createElement("h3");
        heading.textContent = booking.event_name
            ? booking.event_name
            : `Event #${booking.event}`;

        const details = document.createElement("div");
        details.className = "booking-details";

        const bookingId = createDetail("Booking ID", booking.id);
        const tickets = createDetail("Tickets", booking.tickets);
        const total = createDetail("Total Price", `₹${booking.total_price}`);
        const date = createDetail(
            "Booked On",
            new Date(booking.booked_at).toLocaleString("en-IN")
        );

        details.append(bookingId, tickets, total, date);

        const status = document.createElement("span");
        status.className = `booking-status status-${booking.status}`;
        status.textContent = booking.status;

        card.append(heading, details, status);

        if (booking.status === "confirmed") {
            const cancelButton = document.createElement("button");

            cancelButton.className = "btn btn-danger";
            cancelButton.textContent = "Cancel Booking";

            cancelButton.addEventListener("click", () => {
                cancelBooking(booking.id, cancelButton);
            });

            card.appendChild(cancelButton);
        }

        bookingsContainer.appendChild(card);
    });
}


// Create a booking detail element
function createDetail(label, value) {
    const wrapper = document.createElement("div");
    wrapper.className = "booking-detail";

    const labelElement = document.createElement("span");
    labelElement.textContent = label;

    const valueElement = document.createElement("strong");
    valueElement.textContent = value;

    wrapper.append(labelElement, valueElement);

    return wrapper;
}


// Cancel booking
async function cancelBooking(bookingId, button) {
    const confirmed = window.confirm(
        "Are you sure you want to cancel this booking?"
    );

    if (!confirmed) return;

    button.disabled = true;

    try {
        await apiRequest(
            `${API_BASE_URL}/bookings/${bookingId}/cancel`,
            {
                method: "POST"
            }
        );

        showBookingMessage(
            "Booking cancelled successfully.",
            "success"
        );

        await loadMyBookings();

    } catch (error) {
        showBookingMessage(error.message);
        button.disabled = false;
    }
}


// Initialize
loadMyBookings();
