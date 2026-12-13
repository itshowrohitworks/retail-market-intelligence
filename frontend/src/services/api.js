
const API_BASE_URL = "http://127.0.0.1:8000";

async function request(endpoint) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`);

  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`);
  }

  return response.json();
}

export const getSummary = () =>
  request("/api/retail/summary");

export const getSales = () =>
  request("/api/retail/sales");

export const getForecast = (months = 6) =>
  request(`/api/retail/forecast?months=${months}`);
