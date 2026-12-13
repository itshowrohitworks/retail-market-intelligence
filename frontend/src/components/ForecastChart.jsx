
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
} from "recharts";

export default function ForecastChart({ historical, forecast }) {
  const combined = [
    ...historical.map((item) => ({
      time: item.time,
      historical: item.sales,
      forecast: null,
    })),
    ...forecast.map((item) => ({
      time: item.time,
      historical: null,
      forecast: item.forecast_sales,
    })),
  ];

  const formatted = combined.map((item) => ({
    ...item,
    month: new Date(item.time).toLocaleDateString(
      "en-US",
      { month: "short", year: "2-digit", timeZone: "UTC" }
    ),
  }));

  return (
    <div className="bg-white border border-gray-200 rounded-2xl p-5 shadow-sm">
      <div className="mb-6">
        <h3 className="font-semibold text-gray-900">
          Retail Sales Forecast
        </h3>
        <p className="text-sm text-gray-500 mt-1">
          Historical sales versus six-month prediction
        </p>
      </div>

      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={formatted}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />

            <XAxis
              dataKey="month"
              tick={{ fontSize: 11 }}
              minTickGap={25}
            />

            <YAxis
              tick={{ fontSize: 11 }}
              tickFormatter={(value) =>
                `${(value / 1000).toFixed(0)}K`
              }
            />

            <Tooltip
              formatter={(value) =>
                value == null
                  ? "-"
                  : Number(value).toLocaleString("en-US", {
                      maximumFractionDigits: 2,
                    })
              }
            />

            <Legend />

            <Line
              name="Historical sales"
              type="monotone"
              dataKey="historical"
              stroke="#2563eb"
              strokeWidth={2}
              dot={false}
              connectNulls={false}
            />

            <Line
              name="Forecast"
              type="monotone"
              dataKey="forecast"
              stroke="#ea580c"
              strokeWidth={2.5}
              strokeDasharray="6 4"
              dot={{ r: 4 }}
              connectNulls={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
