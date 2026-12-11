
const eventsContainer = document.getElementById("eventsContainer");
const messageDiv = document.getElementById("message");
const eventCount = document.getElementById("eventCount");

const searchInput = document.getElementById("searchInput");
const categoryFilter = document.getElementById("categoryFilter");
const minPrice = document.getElementById("minPrice");
const maxPrice = document.getElementById("maxPrice");
const startDate = document.getElementById("startDate");
const endDate = document.getElementById("endDate");


// Navigation based on login status
function updateNavigation() {
    const loggedIn = Boolean(getAccessToken());

    document.getElementById("loginLink").hidden = loggedIn;
    document.getElementById("registerLink").hidden = loggedIn;
    document.getElementById("bookingsLink").hidden = !loggedIn;
    document.getElementById("logoutLink").hidden = !loggedIn;
}

document.getElementById("logoutLink").addEventListener("click", (event) => {
    event.preventDefault();

    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");

    window.location.reload();
});


// Display a message
function showDashboardMessage(message, type = "error") {
    messageDiv.innerHTML = "";

    const paragraph = document.createElement("p");
    paragraph.className = `message ${type}-message`;
    paragraph.textContent = message;

    messageDiv.appendChild(paragraph);
}


// Format date and time
function formatDate(dateValue) {
    return new Date(dateValue).toLocaleString("en-IN", {
        dateStyle: "medium",
        timeStyle: "short"
    });
}


// Load events
async function loadEvents() {
    eventsContainer.innerHTML = "<p>Loading events...</p>";
    messageDiv.innerHTML = "";

    const params = new URLSearchParams();

    const search = searchInput.value.trim();
    const category = categoryFilter.value;
    const min = minPrice.value.trim();
    const max = maxPrice.value.trim();
    const from = startDate.value;
    const to = endDate.value;

    if (search) {
        params.append("name", search);
        // params.append("venue", search);
    }

    if (category) params.append("category", category);
    if (min) params.append("min_price", min);
    if (max) params.append("max_price", max);
    if (from) params.append("start_date", from);
    if (to) params.append("end_date", to);

    const hasFilters = params.toString().length > 0;

    const url = hasFilters
        ? `${API_ENDPOINTS.eventSearch}?${params.toString()}`
        : API_ENDPOINTS.events;

    try {
        const events = await apiRequest(url);

        displayEvents(events);

    } catch (error) {
        eventsContainer.innerHTML = "";
        eventCount.textContent = "";
        showDashboardMessage(error.message);
    }
}


// Display event cards
function displayEvents(events) {
    eventsContainer.innerHTML = "";
    eventCount.textContent = `${events.length} event(s)`;

    if (!events.length) {
        eventsContainer.innerHTML =
            '<p class="empty-message">No events found.</p>';
        return;
    }

    events.forEach((event) => {
        const card = document.createElement("article");
        card.className = "event-card";

        const category = document.createElement("span");
        category.className = "event-category";
        category.textContent = event.category;

        const title = document.createElement("h3");
        title.textContent = event.name;

        const venue = document.createElement("p");
        venue.textContent = `Venue: ${event.venue}`;

        const date = document.createElement("p");
        date.textContent = `Date: ${formatDate(event.date_time)}`;

        const price = document.createElement("div");
        price.className = "event-price";
        price.textContent = `₹${event.ticket_price}`;

        const seats = document.createElement("p");
        seats.className = "event-seats";
        seats.textContent = `${event.seats_available} seats available`;

        const ticketLabel = document.createElement("label");
        ticketLabel.textContent = "Tickets";
        ticketLabel.htmlFor = `tickets-${event.id}`;

        const ticketInput = document.createElement("input");
        ticketInput.type = "number";
        ticketInput.id = `tickets-${event.id}`;
        ticketInput.min = "1";
        ticketInput.max = event.seats_available;
        ticketInput.value = "1";
        ticketInput.className = "ticket-input";
        ticketInput.disabled = event.seats_available < 1;

        const bookButton = document.createElement("button");
        bookButton.className = "btn btn-block";
        bookButton.textContent = "Book Tickets";
        bookButton.disabled = event.seats_available < 1;

        if (event.seats_available < 1) {
            bookButton.textContent = "Sold Out";
        }

        bookButton.addEventListener("click", () => {
            bookTickets(event.id, ticketInput.value, bookButton);
        });

        card.append(
            category,
            title,
            venue,
            date,
            price,
            seats,
            ticketLabel,
            ticketInput,
            bookButton
        );

        eventsContainer.appendChild(card);
    });
}


// Book tickets
async function bookTickets(eventId, ticketValue, button) {
    if (!getAccessToken()) {
        window.location.href = "login.html";
        return;
    }

    const tickets = Number(ticketValue);

    if (!Number.isInteger(tickets) || tickets < 1) {
        showDashboardMessage("Please enter a valid ticket quantity.");
        return;
    }

    button.disabled = true;

    try {
        const booking = await apiRequest(
            `${API_BASE_URL}/events/${eventId}/book`,
            {
                method: "POST",
                body: JSON.stringify({ tickets })
            }
        );

        showDashboardMessage(
            `Booking confirmed! Booking ID: ${booking.id}. Total: ₹${booking.total_price}`,
            "success"
        );

        await loadEvents();

    } catch (error) {
        showDashboardMessage(error.message);
        button.disabled = false;
    }
}


// Search and reset
document.getElementById("searchButton").addEventListener(
    "click",
    loadEvents
);

document.getElementById("resetButton").addEventListener("click", () => {
    searchInput.value = "";
    categoryFilter.value = "";
    minPrice.value = "";
    maxPrice.value = "";
    startDate.value = "";
    endDate.value = "";

    loadEvents();
});


// Initialize dashboard
updateNavigation();
loadEvents();
