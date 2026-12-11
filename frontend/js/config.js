
const API_BASE_URL = "http://127.0.0.1:8000/api";

const API_ENDPOINTS = {
    register: `${API_BASE_URL}/auth/register`,
    login: `${API_BASE_URL}/auth/login`,
    events: `${API_BASE_URL}/events`,
    eventSearch: `${API_BASE_URL}/events/search`,
    myBookings: `${API_BASE_URL}/bookings/me`,
    currentUser: `${API_BASE_URL}/auth/me`,
};

function getAccessToken() {
    return localStorage.getItem("access_token");
}

async function apiRequest(url, options = {}) {
    const token = getAccessToken();

    const headers = {
        "Content-Type": "application/json",
        ...(options.headers || {})
    };

    if (token) {
        headers.Authorization = `Bearer ${token}`;
    }

    const response = await fetch(url, {
        ...options,
        headers
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(
            data.detail || JSON.stringify(data) || "Something went wrong"
        );
    }

    return data;
}
