const eventForm = document.getElementById("eventForm");
const eventsContainer = document.getElementById("adminEventsContainer");
const messageElement = document.getElementById("message");

function showAdminMessage(message, type = "success") {
    messageElement.textContent = message;
    messageElement.className = `message ${type}`;
}

function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[character]);
}

function formatLocalDateTime(value) {
    const date = new Date(value);
    const offset = date.getTimezoneOffset() * 60000;

    return new Date(date.getTime() - offset)
        .toISOString()
        .slice(0, 16);
}

function resetEventForm() {
    eventForm.reset();
    document.getElementById("eventId").value = "";
    document.getElementById("formTitle").textContent = "Create Event";
    document.getElementById("saveEventButton").textContent = "Create Event";
}

async function verifyAdmin() {
    if (!getAccessToken()) {
        window.location.href = "login.html";
        return false;
    }

    try {
        const user = await apiRequest(API_ENDPOINTS.currentUser);

        if (!user.is_staff) {
            document.body.innerHTML = `
                <main class="dashboard">
                    <h1>Access Denied</h1>
                    <p>You do not have permission to access the admin dashboard.</p>
                    <a href="index.html">Return to Events</a>
                </main>
            `;
            return false;
        }

        return true;
    } catch (error) {
        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");
        window.location.href = "login.html";
        return false;
    }
}

async function loadAdminEvents() {
    eventsContainer.innerHTML = "<p>Loading events...</p>";

    try {
        const events = await apiRequest(API_ENDPOINTS.events);
        displayAdminEvents(events);
    } catch (error) {
        eventsContainer.innerHTML = "";
        showAdminMessage(error.message, "error");
    }
}

function displayAdminEvents(events) {
    if (!events.length) {
        eventsContainer.innerHTML = "<p>No events found.</p>";
        return;
    }

    eventsContainer.innerHTML = events.map(event => `
        <article class="admin-event-card">
            <h3>${escapeHTML(event.name)}</h3>

            <div class="admin-event-info">
                <div><strong>Code:</strong> ${escapeHTML(event.event_code)}</div>
                <div><strong>Category:</strong> ${escapeHTML(event.category)}</div>
                <div><strong>Venue:</strong> ${escapeHTML(event.venue)}</div>
                <div><strong>Date:</strong> ${escapeHTML(new Date(event.date_time).toLocaleString())}</div>
                <div><strong>Ticket Price:</strong> ₹${escapeHTML(event.ticket_price)}</div>
                <div><strong>Available Seats:</strong> ${escapeHTML(event.seats_available)}</div>
            </div>

            <div class="admin-event-actions">
                <button class="btn edit-event" data-id="${event.id}">Edit</button>
                <button class="btn btn-secondary add-seats" data-id="${event.id}">Add Seats</button>
                <button class="btn btn-danger delete-event" data-id="${event.id}">Delete</button>
            </div>
        </article>
    `).join("");
}

eventForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const eventId = document.getElementById("eventId").value;

    const payload = {
        event_code: document.getElementById("eventCode").value.trim(),
        name: document.getElementById("eventName").value.trim(),
        venue: document.getElementById("venue").value.trim(),
        category: document.getElementById("category").value,
        date_time: new Date(document.getElementById("dateTime").value).toISOString(),
        ticket_price: document.getElementById("ticketPrice").value,
        seats_available: Number(document.getElementById("seatsAvailable").value)
    };

    try {
        const url = eventId
            ? `${API_ENDPOINTS.events}/${eventId}`
            : API_ENDPOINTS.events;

        await apiRequest(url, {
            method: eventId ? "PUT" : "POST",
            body: JSON.stringify(payload)
        });

        showAdminMessage(
            eventId ? "Event updated successfully." : "Event created successfully."
        );

        resetEventForm();
        await loadAdminEvents();
    } catch (error) {
        showAdminMessage(error.message, "error");
    }
});

eventsContainer.addEventListener("click", async function (event) {
    const button = event.target.closest("button");

    if (!button) return;

    const eventId = button.dataset.id;

    if (button.classList.contains("edit-event")) {
        await editEvent(eventId);
    } else if (button.classList.contains("delete-event")) {
        await deleteEvent(eventId);
    } else if (button.classList.contains("add-seats")) {
        await addSeats(eventId);
    }
});

async function editEvent(eventId) {
    try {
        const event = await apiRequest(`${API_ENDPOINTS.events}/${eventId}`);

        document.getElementById("eventId").value = event.id;
        document.getElementById("eventCode").value = event.event_code;
        document.getElementById("eventName").value = event.name;
        document.getElementById("venue").value = event.venue;
        document.getElementById("category").value = event.category;
        document.getElementById("dateTime").value = formatLocalDateTime(event.date_time);
        document.getElementById("ticketPrice").value = event.ticket_price;
        document.getElementById("seatsAvailable").value = event.seats_available;

        document.getElementById("formTitle").textContent = "Edit Event";
        document.getElementById("saveEventButton").textContent = "Update Event";

        window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (error) {
        showAdminMessage(error.message, "error");
    }
}

async function deleteEvent(eventId) {
    if (!window.confirm("Are you sure you want to delete this event?")) {
        return;
    }

    try {
        await apiRequest(`${API_ENDPOINTS.events}/${eventId}`, {
            method: "DELETE"
        });

        showAdminMessage("Event deleted successfully.");
        await loadAdminEvents();
    } catch (error) {
        showAdminMessage(error.message, "error");
    }
}

async function addSeats(eventId) {
    const seats = window.prompt("Enter the number of seats to add:");

    if (seats === null) return;

    const seatCount = Number(seats);

    if (!Number.isInteger(seatCount) || seatCount <= 0) {
        showAdminMessage("Please enter a positive whole number of seats.", "error");
        return;
    }

    try {
        await apiRequest(`${API_ENDPOINTS.events}/${eventId}/add-seats`, {
            method: "POST",
            body: JSON.stringify({ seats: seatCount })
        });

        showAdminMessage("Seats added successfully.");
        await loadAdminEvents();
    } catch (error) {
        showAdminMessage(error.message, "error");
    }
}

document.getElementById("resetFormButton").addEventListener("click", resetEventForm);

document.getElementById("refreshButton").addEventListener("click", loadAdminEvents);

document.getElementById("logoutButton").addEventListener("click", function () {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    window.location.href = "login.html";
});

async function initializeAdminDashboard() {
    const isAdmin = await verifyAdmin();

    if (isAdmin) {
        await loadAdminEvents();
    }
}

initializeAdminDashboard();